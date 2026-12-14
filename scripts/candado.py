"""Candado de destinatarios: el agente solo puede enviar a los destinos permitidos.

Este es el candado a nivel de script. En agentes con puente de WhatsApp propio
(Hermes u OpenClaw) también hay que aplicarlo en el puente (ver candado/LEEME.md),
porque el agente podría enviar por otra vía.
"""
class Bloqueado(Exception):
    pass


class Candado:
    def __init__(self, permitidos):
        self.permitidos = {str(p).strip() for p in permitidos if str(p).strip()}
        if not self.permitidos:
            raise ValueError("El candado necesita al menos un destino (el dueño).")

    def permite(self, destino):
        return str(destino).strip() in self.permitidos

    def enviar(self, enviar, destino, texto):
        if not self.permite(destino):
            raise Bloqueado(f"Destino no permitido: {destino}")
        try:
            return bool(enviar(destino, texto))
        except Exception:
            return False

# Candado de destinatario

Objetivo: el agente **solo** puede enviar mensajes a su dueño (y a los grupos de `grupos_permitidos`).

## Dos capas
1. **Script** (`scripts/candado.py`): la entrega diaria pasa por el candado. Incluido y probado.
2. **Puente de WhatsApp** (solo agentes propios tipo Hermes/OpenClaw): el puente debe rechazar cualquier envío a un destino que no esté en la lista. Cada puente es distinto; esta capa se aplica a mano siguiendo el manual de tu agente. Pendiente: guía por agente.

## Después de actualizar tu agente
Una actualización puede borrar el candado del puente. Vuelve a aplicarlo y confirma en el log que dice algo como: `candado activo: 1 privado(s)`.

## Prueba
Intenta enviar a un destino inventado: debe quedar bloqueado y no salir nada.

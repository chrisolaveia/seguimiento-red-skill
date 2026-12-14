"""Entrega la Lista de hoy SOLO al dueño, a un minuto sorteado dentro de la ventana.

Uso (cron cada minuto dentro de la ventana):  python3 entregar.py --tick
El primer tick del día sortea el minuto (sin repetir los de los últimos N días)
y lo guarda en estado.json; solo el tick de ese minuto envía.
"""
from __future__ import annotations
import argparse, datetime as dt, json, random
from pathlib import Path
import red
from candado import Candado
from alertas import avisar

ESTADO = Path(__file__).with_name("estado.json")


def _min(hhmm):
    h, m = hhmm.split(":"); return int(h) * 60 + int(m)


def sortear_minuto(inicio, fin, usados, rng=random):
    opciones = [m for m in range(_min(inicio), _min(fin) + 1) if m not in usados]
    return rng.choice(opciones or list(range(_min(inicio), _min(fin) + 1)))


def cargar_estado(p=ESTADO):
    return json.loads(p.read_text()) if p.exists() else {"dias": {}}


def tick(cfg, almacen, enviar, ahora=None, estado_path=ESTADO, rng=random):
    """enviar(destino, texto) -> bool. Devuelve el resultado del día o None si no toca."""
    ahora = ahora or dt.datetime.now()
    e = cargar_estado(estado_path)
    hoy_s = ahora.date().isoformat()
    dia = e["dias"].setdefault(hoy_s, {})
    if "resultado" in dia:
        return None
    if "minuto" not in dia:
        n = cfg["entrega"].get("no_repetir_minuto_dias", 7)
        recientes = sorted(e["dias"])[-(n + 1):-1]
        usados = {e["dias"][d]["minuto"] for d in recientes if "minuto" in e["dias"][d]}
        dia["minuto"] = sortear_minuto(cfg["entrega"]["ventana_inicio"], cfg["entrega"]["ventana_fin"], usados, rng)
        estado_path.write_text(json.dumps(e, indent=1))
    if ahora.hour * 60 + ahora.minute != dia["minuto"]:
        return None
    try:
        filas = almacen.leer(red.LISTA)
    except Exception:
        dia["resultado"] = "hoja ilegible"; estado_path.write_text(json.dumps(e, indent=1))
        avisar(cfg, "No pude leer tu hoja de seguimiento. La lista de hoy no salió.")
        return dia["resultado"]
    hoy_filas = [f for f in filas[1:] if f and f[0] == hoy_s]
    if not hoy_filas:
        dia["resultado"] = "sin lista preparada"
        avisar(cfg, "La lista de hoy no quedó preparada.")
    else:
        texto = red.texto_lista([filas[0]] + hoy_filas)
        destino = cfg["duenio"]["destino"]
        candado = Candado([destino] + list(cfg.get("grupos_permitidos") or []))
        ok = candado.enviar(enviar, destino, texto)
        hora = ahora.strftime("%H:%M")
        dia["resultado"] = f"enviada {hora}" if ok else "pendiente: canal no disponible"
        for f in filas[1:]:
            if f and f[0] == hoy_s:
                f[6] = dia["resultado"]
        almacen.escribir(red.LISTA, filas)
        if not ok:
            avisar(cfg, "WhatsApp no estaba disponible: tu lista de hoy quedó pendiente en la hoja.")
    estado_path.write_text(json.dumps(e, indent=1))
    return dia["resultado"]


if __name__ == "__main__":
    import yaml  # pip install pyyaml
    ap = argparse.ArgumentParser(); ap.add_argument("--tick", action="store_true"); a = ap.parse_args()
    cfg = yaml.safe_load(Path(__file__).with_name("config.yaml").read_text(encoding="utf-8"))
    alm = red.AlmacenSheets(cfg["hoja_id"], cfg["credencial_google"])
    from canal import enviar  # adaptador de cada agente: enviar(destino, texto) -> bool
    print(tick(cfg, alm, enviar))

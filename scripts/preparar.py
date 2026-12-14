"""Tarea de las 08:50: arma la Lista de hoy en la hoja. No envía nada."""
from pathlib import Path
import yaml, red
from alertas import avisar

cfg = yaml.safe_load(Path(__file__).with_name("config.yaml").read_text(encoding="utf-8"))
try:
    alm = red.AlmacenSheets(cfg["hoja_id"], cfg["credencial_google"])
    filas = red.armar_lista(alm, cfg.get("directos_primeros_dias", 7))
    print(f"Lista preparada: {len(filas)-1} personas")
except Exception as e:
    avisar(cfg, "No pude preparar la lista de hoy (no pude leer la hoja).")
    raise

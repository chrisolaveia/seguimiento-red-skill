"""Avisos al dueño por un canal secundario (Telegram por defecto). Un aviso, sin reintentos."""
import json, os, urllib.request

def avisar(cfg, texto):
    av = (cfg or {}).get("avisos") or {}
    if av.get("canal") != "telegram" or not av.get("destino"):
        print("[aviso]", texto); return False
    token = os.environ.get("TELEGRAM_TOKEN")  # nunca en el repositorio
    if not token:
        print("[aviso sin token]", texto); return False
    data = json.dumps({"chat_id": av["destino"], "text": texto}).encode()
    req = urllib.request.Request(f"https://api.telegram.org/bot{token}/sendMessage", data=data,
                                 headers={"Content-Type": "application/json"})
    try:
        urllib.request.urlopen(req, timeout=15); return True
    except Exception:
        return False

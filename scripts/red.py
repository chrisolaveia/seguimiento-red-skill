"""Lógica de seguimiento: hoja, etapas, cadencia y armado de la lista del día.

Sin datos personales: todo lo propio del socio viene de config.yaml.
La hoja se lee y escribe a través de un "almacén" (Google Sheets en uso real,
CSV en pruebas), para poder probar sin internet.
"""
from __future__ import annotations
import csv, datetime as dt, re, urllib.parse
from pathlib import Path

PERSONAS = "Personas"
LISTA = "Lista de hoy"
COL_PERSONAS = ["Nombre", "Tipo", "Origen", "Etapa", "En qué va", "Último contacto",
                "Próximo paso", "Fecha próximo paso", "Intentos sin respuesta",
                "De quién es", "Teléfono"]
COL_LISTA = ["Fecha", "Sección", "Nombre", "Último conversado", "Motivo",
             "Mensaje sugerido", "Estado", "Enlace"]
ETAPAS = ["Contacto nuevo", "Invitado", "Vio presentación", "En decisión",
          "Inscrito", "En arranque", "No por ahora"]
TIPOS = ["Prospecto", "Directo"]
# Datos que no se guardan en textos libres
_PROHIBIDO = re.compile(r"(https?://|www\.|@|\+?\d[\d \-]{7,}\d)", re.I)


# ---------- almacenes ----------
class AlmacenCSV:
    """Una carpeta con personas.csv y lista-de-hoy.csv (pruebas y modo local)."""
    ARCH = {PERSONAS: "personas.csv", LISTA: "lista-de-hoy.csv"}
    def __init__(self, carpeta):
        self.c = Path(carpeta)
    def leer(self, pestana):
        p = self.c / self.ARCH[pestana]
        if not p.exists():
            return [COL_PERSONAS if pestana == PERSONAS else COL_LISTA]
        with p.open(encoding="utf-8", newline="") as f:
            return [r for r in csv.reader(f)]
    def escribir(self, pestana, filas):
        p = self.c / self.ARCH[pestana]
        with p.open("w", encoding="utf-8", newline="") as f:
            csv.writer(f).writerows(filas)


class AlmacenSheets:
    """Google Sheets con una cuenta de servicio (pip install gspread)."""
    def __init__(self, hoja_id, credencial):
        import gspread  # noqa
        self.libro = gspread.service_account(filename=credencial).open_by_key(hoja_id)
    def leer(self, pestana):
        return self.libro.worksheet(pestana).get_all_values()
    def escribir(self, pestana, filas):
        ws = self.libro.worksheet(pestana)
        ws.clear(); ws.update("A1", filas, value_input_option="RAW")


# ---------- utilidades ----------
def hoy(cfg=None):
    return dt.date.today()

def fecha(s):
    try:
        return dt.date.fromisoformat((s or "").strip()[:10])
    except ValueError:
        return None

def limpiar(texto, maximo=200):
    """Quita enlaces, correos y números largos de un texto libre."""
    t = _PROHIBIDO.sub("", texto or "").strip()
    return t[:maximo]

def tel_valido(t):
    return bool(re.fullmatch(r"\d{8,15}", (t or "").strip()))

def enlace(telefono, mensaje):
    if not tel_valido(telefono):
        return ""
    return f"https://wa.me/{telefono.strip()}?text={urllib.parse.quote(mensaje)}"

def _filas_como_dict(filas, columnas):
    out = []
    for i, f in enumerate(filas[1:], start=2):
        f = list(f) + [""] * (len(columnas) - len(f))
        d = dict(zip(columnas, f)); d["_fila"] = i
        out.append(d)
    return out


# ---------- captura ----------
def anotar(almacen, nombre, tipo="Prospecto", etapa="Contacto nuevo", origen="",
           en_que_va="", proximo_paso="", fecha_proximo="", de_quien="Mío", hoy_=None):
    """Crea o actualiza una persona. Devuelve (ok, mensaje)."""
    hoy_ = hoy_ or hoy()
    if tipo not in TIPOS:
        return False, f"Tipo debe ser uno de: {', '.join(TIPOS)}"
    if etapa not in ETAPAS:
        return False, f"Etapa debe ser una de: {', '.join(ETAPAS)}"
    if not fecha(fecha_proximo):
        return False, "Falta la fecha del próximo paso (AAAA-MM-DD). Pregúntala."
    filas = almacen.leer(PERSONAS)
    nueva = [limpiar(nombre, 80), tipo, limpiar(origen, 60), etapa, limpiar(en_que_va),
             f"{hoy_.isoformat()} · anotado", limpiar(proximo_paso), fecha_proximo, "0",
             limpiar(de_quien, 40), ""]
    for f in filas[1:]:
        if f and f[0].strip().lower() == nombre.strip().lower():
            tel = f[10] if len(f) > 10 else ""
            f[:] = nueva[:10] + [tel]  # el teléfono nunca lo toca el agente
            almacen.escribir(PERSONAS, filas)
            return True, f"Actualicé a {nombre}: {proximo_paso} el {fecha_proximo}."
    filas.append(nueva)
    almacen.escribir(PERSONAS, filas)
    return True, f"Anoté a {nombre}: {proximo_paso} el {fecha_proximo}."


def registrar(almacen, nombre, resultado, frase="", cadencia=(2, 5, 14), reactivar=30, hoy_=None):
    """resultado: 'escribi' | 'respondio' | 'no_respondio'."""
    hoy_ = hoy_ or hoy()
    filas = almacen.leer(PERSONAS)
    for f in filas[1:]:
        if f and f[0].strip().lower() == nombre.strip().lower():
            f += [""] * (11 - len(f))
            intentos = int(f[8] or 0)
            if resultado == "respondio":
                intentos = 0
                f[5] = f"{hoy_.isoformat()} · {limpiar(frase, 80) or 'respondió'}"
            elif resultado == "escribi":
                f[5] = f"{hoy_.isoformat()} · {limpiar(frase, 80) or 'le escribí'}"
            elif resultado == "no_respondio":
                intentos += 1
                if intentos <= len(cadencia):
                    f[7] = (hoy_ + dt.timedelta(days=cadencia[intentos - 1])).isoformat()
                    f[6] = "Volver a escribir"
                else:
                    f[3] = "No por ahora"
                    f[7] = (hoy_ + dt.timedelta(days=reactivar)).isoformat()
                    f[6] = "Reactivar"
            else:
                return False, "resultado no válido"
            f[8] = str(intentos)
            almacen.escribir(PERSONAS, filas)
            return True, f"{nombre}: próximo paso {f[6] or '-'} el {f[7]}."
    return False, f"No encontré a {nombre} en la hoja."


# ---------- lista del día ----------
def mensaje_sugerido(p):
    """Plantilla simple; el agente puede reescribirlo (2 a 4 frases, una pregunta, sin promesas)."""
    nombre = p["Nombre"].split(" ")[0] or "Hola"
    paso = p["Próximo paso"] or "retomar nuestra conversación"
    return f"Hola {nombre}, ¿cómo estás? Te escribo para {paso.lower()}. ¿Te parece si lo vemos esta semana?"


def armar_lista(almacen, primeros_dias=7, hoy_=None):
    """Escribe la Lista de hoy (Estado 'preparada') y la devuelve."""
    hoy_ = hoy_ or hoy()
    personas = _filas_como_dict(almacen.leer(PERSONAS), COL_PERSONAS)
    items = []
    for p in personas:
        if not p["Nombre"].strip():
            continue
        f = fecha(p["Fecha próximo paso"])
        vence = f is not None and f <= hoy_
        if p["Tipo"] == "Directo":
            inicio = fecha(p["Último contacto"])
            nuevo = p["Etapa"] == "En arranque" and inicio and (hoy_ - inicio).days <= primeros_dias
            if vence or nuevo:
                items.append(("Tu equipo", p, "Primeros días" if nuevo and not vence else "Toca seguimiento"))
        elif vence:
            motivo = "Reactivar" if p["Etapa"] == "No por ahora" else "Toca seguimiento"
            items.append(("Prospectos", p, motivo))
    filas = [COL_LISTA]
    for seccion, p, motivo in items:
        msj = mensaje_sugerido(p)
        filas.append([hoy_.isoformat(), seccion, p["Nombre"], p["Último contacto"], motivo,
                      msj, "preparada", enlace(p["Teléfono"], msj)])
    almacen.escribir(LISTA, filas)
    return filas


def texto_lista(filas):
    """Texto para enviar al dueño."""
    if len(filas) <= 1:
        return ""
    lineas, seccion = [f"Seguimiento de hoy ({len(filas)-1})"], None
    for f in filas[1:]:
        if f[1] != seccion:
            seccion = f[1]; lineas.append(f"\n*{seccion}*")
        lineas.append(f"• {f[2]} — {f[4]}\n  {f[5]}" + (f"\n  Abrir chat: {f[7]}" if f[7] else ""))
    return "\n".join(lineas)

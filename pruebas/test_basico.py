"""Pruebas con personas ficticias y hoja en CSV. Ejecutar: python3 pruebas/test_basico.py"""
import datetime as dt, json, random, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import red, entregar
from candado import Candado, Bloqueado

HOY = dt.date(2026, 12, 15)
tmp = Path(tempfile.mkdtemp()); alm = red.AlmacenCSV(tmp)

ok, m = red.anotar(alm, "Camila Prueba", fecha_proximo="", hoy_=HOY); assert not ok and "fecha" in m
ok, _ = red.anotar(alm, "Camila Prueba", etapa="Invitado", proximo_paso="Confirmar presentación",
                   fecha_proximo="2026-12-15", en_que_va="Le interesa, mail x@y.com", hoy_=HOY); assert ok
assert "@" not in alm.leer(red.PERSONAS)[1][4], "debe limpiar correos"
p = alm.leer(red.PERSONAS); p[1][10] = "56900000001"; alm.escribir(red.PERSONAS, p)
red.anotar(alm, "Pedro Ficticio", tipo="Directo", etapa="En arranque", proximo_paso="Primera misión",
           fecha_proximo="2026-12-20", hoy_=HOY)
red.anotar(alm, "Luis Ficticio", proximo_paso="Saludar", fecha_proximo="2026-12-30", hoy_=HOY)

filas = red.armar_lista(alm, hoy_=HOY)
nombres = [f[2] for f in filas[1:]]
assert nombres == ["Camila Prueba", "Pedro Ficticio"], nombres
assert filas[1][7].startswith("https://wa.me/56900000001?text=")
assert filas[2][7] == "" and filas[2][1] == "Tu equipo"

for i, esperado in enumerate(["2026-12-17", "2026-12-20", "2026-12-29"]):
    red.registrar(alm, "Luis Ficticio", "no_respondio", hoy_=HOY)
    assert alm.leer(red.PERSONAS)[3][7] == esperado
red.registrar(alm, "Luis Ficticio", "no_respondio", hoy_=HOY)
assert alm.leer(red.PERSONAS)[3][3] == "No por ahora"
red.registrar(alm, "Luis Ficticio", "respondio", hoy_=HOY); assert alm.leer(red.PERSONAS)[3][8] == "0"

c = Candado(["DUENIO"])
try:
    c.enviar(lambda d, t: True, "OTRA_PERSONA", "x"); assert False
except Bloqueado:
    pass

usados = set(range(entregar._min("09:15"), entregar._min("09:44")))
assert entregar.sortear_minuto("09:15", "09:44", usados, random.Random(1)) == entregar._min("09:44")

cfg = {"entrega": {"ventana_inicio": "09:15", "ventana_fin": "09:44", "no_repetir_minuto_dias": 7},
       "duenio": {"destino": "DUENIO"}, "grupos_permitidos": [], "avisos": {}}
est = tmp / "estado.json"; enviados = []
env = lambda d, t: enviados.append((d, t)) or True
assert entregar.tick(cfg, alm, env, dt.datetime(2026, 12, 15, 9, 0), est) is None
minuto = json.loads(est.read_text())["dias"]["2026-12-15"]["minuto"]
r = entregar.tick(cfg, alm, env, dt.datetime(2026, 12, 15, minuto // 60, minuto % 60), est)
assert r.startswith("enviada") and enviados and enviados[0][0] == "DUENIO"
assert entregar.tick(cfg, alm, env, dt.datetime(2026, 12, 15, minuto // 60, minuto % 60), est) is None
assert alm.leer(red.LISTA)[1][6].startswith("enviada")
print("OK: todas las pruebas pasaron")

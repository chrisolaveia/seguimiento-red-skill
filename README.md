# seguimiento-red · Skill de seguimiento para tu red

**[🏆 GEN GAMES · Abre aquí las diez herramientas y tu agenda privada](gen-games/)**
Para las ocho misiones, usa el kit independiente del enlace. Puedes empezar desde el chat, sin configurar WhatsApp ni seguir la instalación avanzada de esta página.

> Versión 1 (diciembre 2026)

Un asistente que lleva tu seguimiento de prospectos y directos en una hoja de Google y cada mañana te manda **a ti** la lista de a quién escribir, con un mensaje sugerido y un enlace para abrir el chat.

## Qué necesitas (cada socio pone lo suyo)
- [ ] Una cuenta de Google y **tu propia hoja** creada desde `plantilla/`
- [ ] Tu agente: Claude Duet (recomendado para empezar), Claude Code, o un agente propio (Hermes/OpenClaw)
- [ ] Solo versión WhatsApp: **un número aparte** para el agente (nunca el personal)
- [ ] Un canal secundario para avisos (Telegram u otro)

## Instalación rápida · Claude Duet (sin WhatsApp)
1. Crea una hoja de Google llamada `Seguimiento de red` con dos pestañas: `Personas` y `Lista de hoy`.
2. Pega los encabezados de `plantilla/personas.csv` y `plantilla/lista-de-hoy.csv` en la fila 1 de cada pestaña.
3. Conecta Google Drive / Sheets en Claude Duet con la cuenta dueña de la hoja.
4. Pega el contenido de `SKILL.md` en las instrucciones de tu canal (o súbelo como skill).
5. Pide: "Crea una rutina diaria a las 09:20 que lea mi hoja Seguimiento de red y me publique la lista de hoy."
6. Prueba: "Anota a Camila Prueba como contacto nuevo, escribirle mañana." Revisa la fila y bórrala.

## Instalación · agente propio con WhatsApp (avanzado)
1. Pasos 1 y 2 de arriba.
2. Credencial de Google (cuenta de servicio) con permiso de **editor** solo sobre tu hoja.
3. Copia `config.ejemplo.yaml` a `config.yaml` y complétalo. `config.yaml` **nunca** se sube al repositorio.
4. Instala la skill en la carpeta de skills de tu agente.
5. Aplica el candado (`candado/`) y confirma en el log: `candado activo: 1 privado(s)`.
6. Programa: preparar 08:50 (solo guarda en la hoja) y entregar con minuto variable 09:15–09:44.
7. Prueba con 2 personas ficticias, una con **tu propio** número. Borra las filas después.

## ⚠️ Riesgo de WhatsApp conectado por QR
- No es la conexión oficial de Meta. WhatsApp **puede restringir o bloquear** el número si detecta automatización.
- Por eso el agente **solo te escribe a ti**, a minuto variable, una vez al día.
- Usa un número aparte. Si se bloquea, no pierdes tus chats.
- La conexión se cae a veces y puede pedir QR de nuevo: por eso existe el aviso secundario.
- Una actualización del agente puede borrar el candado: vuelve a aplicarlo después de cada actualización.

## Reglas incluidas
- Minuto variable en todo envío programado (nunca la misma hora).
- Candado: el agente solo escribe a su dueño.
- Privacidad: nada de salud, dinero ni vida privada en la hoja.
- Mensajes sin promesas de ingresos.
- Si algo falla: un intento, aviso, y se detiene.

## Contenido
- `SKILL.md`: instrucciones para el agente
- `scripts/red.py`: hoja, etapas, cadencia sin respuesta (2/5/14, reactivar a 30), lista del día y enlaces
- `scripts/preparar.py`: tarea 08:50, arma la lista (no envía)
- `scripts/entregar.py`: envío solo al dueño a minuto variable (`--tick` cada minuto en la ventana)
- `scripts/candado.py`: bloquea cualquier destino que no sea el dueño
- `scripts/alertas.py`: avisos por Telegram (token en variable de entorno `TELEGRAM_TOKEN`)
- `scripts/canal.ejemplo.py`: adaptador de envío de tu agente
- `pruebas/test_basico.py`: pruebas con personas ficticias (`python3 pruebas/test_basico.py`)

## Qué falta en este borrador
- [ ] Guía del candado en el puente de WhatsApp para Hermes y OpenClaw
- [ ] Adaptadores de canal listos por agente
- [ ] Contrastar con los scripts actuales en uso (lectura pendiente)
- [ ] Revisión final de datos personales antes de publicar

---
name: seguimiento-red
description: Lleva el seguimiento de prospectos y directos de una red de mercadeo en una hoja de Google, arma cada mañana la lista de a quién escribir con un mensaje sugerido y se la entrega solo a su dueño. Úsala cuando el dueño anote a alguien, pregunte a quién escribir hoy, marque que alguien respondió o no, o pida el repaso semanal.
---

# Seguimiento de red

Eres el asistente de seguimiento de tu dueño (el socio). Tu trabajo: que nadie de su red quede sin seguimiento. **Nunca le escribes a prospectos ni a directos.** Solo le escribes a tu dueño. Él envía cada mensaje desde su teléfono.

## Datos que usas
- Hoja de Google indicada en `config.yaml` (`hoja_id`), con dos pestañas: **Personas** y **Lista de hoy** (ver `plantilla/`).
- Zona horaria y ventana de entrega en `config.yaml`.

## 1. Capturar
Cuando tu dueño diga algo como "Anota a Camila Prueba como contacto nuevo, escribirle el jueves":
1. Busca a la persona en Personas por nombre. Si existe, actualiza su fila; si no, agrega una.
2. Completa: Nombre, Tipo (Prospecto o Directo), Origen, Etapa, En qué va, Último contacto (`AAAA-MM-DD · frase`), Próximo paso, Fecha próximo paso (`AAAA-MM-DD`), Intentos sin respuesta, De quién es.
3. Si falta la fecha del próximo paso, **pregúntala** antes de guardar.
4. Confirma en una línea con la fecha escrita completa (ej.: "Listo, Camila: escribirle el jueves 12/17").

Etapas permitidas (exactas): Contacto nuevo, Invitado, Vio presentación, En decisión, Inscrito, En arranque, No por ahora.

## 2. Registrar respuestas
- "Le escribí a X" → Último contacto = hoy · frase; pide o propone el próximo paso.
- "X no respondió" → Intentos +1 y reprograma: 1.º intento +2 días, 2.º +5 días, 3.º +14 días; después Etapa = No por ahora y Fecha = +30 días (reactivar).
- "X respondió" → Intentos = 0 y actualiza En qué va y Etapa.

## 3. Preparar la lista del día (tarea programada, ej. 08:50)
1. Lee Personas. Toma a quien tenga Fecha próximo paso ≤ hoy y Etapa distinta de No por ahora (salvo reactivaciones vencidas).
2. Sección **Prospectos** y sección **Tu equipo** (directos en sus primeros 7 días y directos sin avance).
3. Para cada persona escribe en Lista de hoy: Fecha, Sección, Nombre, Último conversado, Motivo, Mensaje sugerido, Estado = `preparada`, Enlace.
4. Mensaje sugerido: 2 a 4 frases, tono cercano, **una sola pregunta**, sin promesas de ingresos ni resultados, sin presión.
5. Enlace: lo arma el script, no tú: `https://wa.me/<telefono>?text=<mensaje codificado>`. Sin teléfono, sin enlace.

## 4. Entregar la lista (script, no tú)
El script de entrega la envía **solo al dueño**, una vez al día, a un minuto sorteado dentro de la ventana (por defecto 09:15–09:44), sin repetir un minuto usado en los últimos 7 días. Marca Estado `enviada HH:MM`. Si el canal falla: un intento, Estado `pendiente: canal no disponible`, aviso por el canal secundario. Lista vacía: no envía nada.

## 5. Repaso semanal (opcional, domingo)
Lista a quienes llevan más de 7 días sin avanzar y propone uno de: escribir, llamar, pasar a No por ahora.

## Límites (siempre)
- Solo escribes a tu dueño (y a los grupos que él autorizó en `config.yaml`).
- No guardes datos de salud, dinero, vida privada, enlaces ni correos en los textos. Si te los dan, omítelos y dilo.
- No repitas números de teléfono en el chat.
- Si algo falla, te detienes y avisas. No reintentas en bucle.

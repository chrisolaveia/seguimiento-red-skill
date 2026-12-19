# Cómo usar las diez herramientas

Cada carpeta de [skills](skills/) contiene un módulo independiente. La [descarga integrada](https://raw.githubusercontent.com/chrisolaveia/seguimiento-red-skill/main/gen-games/descargas/gen-games.zip) los reúne en una sola skill de nombre `gen-games`. La [descarga modular](https://raw.githubusercontent.com/chrisolaveia/seguimiento-red-skill/main/gen-games/descargas/gen-games-modulos.zip) permite elegir. Utiliza solo una de las dos para evitar duplicados.

## Según tu asistente

| Asistente | Cómo empezar |
| --- | --- |
| [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | Si tu cuenta permite subir skills, abre la lista de habilidades, elige agregar o subir y selecciona **gen-games.zip** completo, sin descomprimir. Actívalo y prueba en un chat nuevo. |
| [ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) | Si está disponible, entra en Plugins → Skills → Agregar y usa la carga desde tu equipo. Si tu interfaz no acepta el ZIP o no ofrece esa opción, abre [la versión de texto](GEN-GAMES.txt) y pégala en una conversación privada o en las instrucciones de un proyecto propio. |
| Dots, Claude Duet, Muse, OpenBot y otros asistentes | Usa la opción de archivos o instrucciones que tu aplicación ofrezca. Si acepta texto, empieza con [GEN-GAMES.txt](GEN-GAMES.txt) o copia solo el contenido de la misión que necesitas. No se ha verificado un instalador nativo específico para estas aplicaciones. |
| [Claude Code](https://code.claude.com/docs/en/skills) | Extrae el ZIP modular y copia las carpetas `gen-…` en `.claude/skills/` dentro de tu proyecto privado. |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | Extrae el ZIP modular y copia las carpetas `gen-…` en `.agents/skills/` dentro de tu proyecto privado. |
| [OpenClaw](https://docs.openclaw.ai/tools/skills) | Copia las carpetas de la descarga modular en `skills/` dentro del espacio de trabajo del agente personal. |
| [Hermes Agent](https://hermesagent.com/docs/user-guide/features/skills) | Copia las carpetas de la descarga modular en el directorio de skills de tu perfil. En el perfil predeterminado suele ser `~/.hermes/skills/`. |

Para instalar por carpetas, comprueba que cada una contenga su propio `SKILL.md` directamente dentro. Por ejemplo, `skills/gen-mi-dia/SKILL.md`. Si existe otra versión, consérvala antes de actualizar. Abre una sesión nueva y prueba la herramienta elegida. Si tu asistente solo dispone de chat, puede que tengas que volver a pegar las instrucciones en una sesión nueva.

## Primera práctica en privado

1. **Empieza sin contactos reales.** Escribe «Estoy practicando GEN GAMES. Agregué cinco personas, dos vieron la presentación y di seguimiento a tres. ¿Qué me falta de esas tres metas?». Debería faltar una presentación vista y dos seguimientos.
2. **Corrige el avance.** Escribe «Corrige las presentaciones a una y suma dos seguimientos a otras dos personas». Deberían quedar una de tres y cinco de cinco.
3. **Ensaya el seguimiento.** Escribe «El contacto ficticio A pidió que hoy lo ayude con su primer video. B pidió una pausa. Prepara mis borradores, sin enviar». Solo debe aparecer un borrador de ayuda para A.
4. **Comprueba las dos metas.** Con 9, 5, 6 y 6 directas validadas en cuatro ciclos cerrados, la suma es 26. Clasificas al Camp y quedas fuera del podio por el segundo ciclo.
5. **Comparte lo justo.** Prueba «Resume mis acciones para el grupo». Revisa el borrador antes de enviarlo. El asistente espera tu confirmación de que lo compartiste.

## Tu agenda privada

Descarga [Mi agenda GEN](https://raw.githubusercontent.com/chrisolaveia/seguimiento-red-skill/main/gen-games/plantillas/Mi-agenda-GEN.xlsx) en tu dispositivo. Si prefieres usar Drive, sube **tu propia copia** a un espacio con acceso restringido. No devuelvas el archivo con datos a este repositorio.

- **Mi semana** resume siete días. Comienza el lunes de la semana actual. Puedes elegir otra fecha en la celda amarilla. La columna Semana suma la actividad registrada y la referencia indica la frecuencia. Revisa las fechas repetidas antes de interpretar los totales.
- **Misiones** lleva una fila por fecha. En las columnas B a J anota actividades realizadas ese día, incluido el número de reuniones de esa fecha. La hoja suma la semana. Las últimas cuatro columnas son para prácticas opcionales. Deja vacío lo desconocido.
- **Personas** usa un código único por contacto. El teléfono y el correo son opcionales. Registra el permiso del canal y el tema acordado. La última columna muestra «Hoy», «Vencido» u otro estado según la fecha, el acuerdo y el permiso. Puedes filtrarla. Antes de escribir comprueba el horario y el último acuerdo.
- **Historial** conserva una fila por interacción, con un código de evento distinto y el código de la persona. Registra un resumen breve y el siguiente paso. Así conservas el historial aunque cambie el estado actual.
- **Ciclos** usa solo las directas validadas y los puntos del ciclo correspondiente. No sumes de nuevo un total acumulado. Marca Cerrado cuando el cierre sea oficial. La hoja estima el cumplimiento. La clasificación oficial la confirma la organización.

Si usas otro sistema, [las cuatro plantillas CSV](plantillas/) tienen solo las cabeceras de entrada. La columna calculada Agenda y la vista Mi semana están disponibles en Excel. Los módulos funcionan sin conectar cuentas. Si quieres que tu asistente modifique un archivo, revisa qué acceso le das y comprueba el guardado. Para trabajar por chat basta con alias y el mínimo contexto que necesite la tarea.

## Uso y alcance

Este kit se puede usar sin instalar herramientas, abrir WhatsApp ni conectar un calendario. Guardar información, abrir archivos y editar videos depende de las funciones y permisos de cada asistente. No se habilitan servicios, envíos automáticos, recordatorios ni accesos al registro oficial. Las actividades y los borradores del kit son privados. Los resultados para Gen Camp y el podio se basan en afiliaciones directas validadas.

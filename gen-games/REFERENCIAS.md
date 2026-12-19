# Cómo se adaptó el kit

## Lo que se conserva

- Del [seguimiento de red original](../SKILL.md) tomamos la ficha por persona, el último acuerdo, la próxima fecha y los borradores privados. En GEN GAMES separamos historial y ficha actual, distinguimos las bajas de una pausa y entregamos el texto a su dueño para revisión. Este kit se usa por separado de los scripts y canales de mensajería de la raíz.
- De las [herramientas de video de Chris Olave](https://github.com/chrisolaveia/claude-code-video-skills) conservamos el trabajo por escenas, el ritmo, las portadas y la revisión del resultado. El módulo de video también entrega una lista de cortes para quien edite a mano.

## Referencias revisadas

| Referencia | Aplicación en GEN GAMES |
| --- | --- |
| [Agent Skills](https://agentskills.io/specification) | Cada habilidad tiene nombre, descripción, instrucciones legibles y recursos relativos. El paquete integrado carga el módulo que responde a la petición. |
| [Flujos de ventas de Anthropic](https://github.com/anthropics/knowledge-work-plugins/blob/main/sales/README.md) | Separamos el resumen de una conversación, el borrador de seguimiento y el cambio propuesto en la agenda. Se puede trabajar con información mínima aun sin una conexión. |
| [Conversación de la comunidad de Claude en Reddit](https://www.reddit.com/r/ClaudeAI/comments/1rnnyyu/i_built_a_local_crm_with_a_builtin_mcp_server_so/) y [CRM CLI en GitHub](https://github.com/jdanielnd/crm-cli) | Un ejemplo de usuario orientó la separación entre ficha, interacción y tarea pendiente. Conservamos el próximo paso con su fecha en la propia agenda. La conversación es una experiencia individual. |
| [Herramientas de video de Remotion](https://www.remotion.dev/docs/agents/skills) | Distinguimos entre guion, edición y subtítulos. Para informar una exportación se comprueba el resultado. |

El material se redactó para estas ocho misiones. No incluye copias de código externo, instalaciones automáticas, conexiones activas ni cuentas del equipo. La [guía](LEEME.md) enlaza las instrucciones de cada plataforma donde se pudo verificar el formato. La compatibilidad depende de la versión, la cuenta y los permisos disponibles.

## Comprobaciones reproducibles

- Con una agenda vacía, la semana no atribuye actividad. Con dos días de 5 y 4 contactos, 2 y 3 vistas, 5 y 3 seguimientos y un home meeting cada uno, el resumen da 9 contactos, 5 vistas, 8 seguimientos y 2 reuniones.
- Una pausa y una baja se conservan aunque la fecha ya pasó. Un contacto sin acuerdo no entra en los borradores de la jornada.
- Un ciclo abierto con cinco directas deja la opción de competir pendiente. Si ese ciclo cierra con cinco, impide competir por los tres primeros lugares. Cuatro ciclos cerrados con seis en cada uno permiten competir sin asignar un puesto.
- Dos fichas con el mismo nombre se distinguen por su ID. Los mensajes preparados y las reuniones solo agendadas no cuentan como acciones realizadas.

# Retro 2026-12-03 — actualización del flujo a v0.10.1

**Estado:** aprobada y aplicada la parte de `gw-opt-tokens`; R1, R2 y R3 aprobadas por la persona (2026-12-03) como peticiones al flujo, recogidas bajo «Para Galivelop-workflow».

Aplicadas ya con la aprobación de `gw-opt-tokens` (2026-12-03): lectura de solo lectura de `/gw-update` a un
`gw-worker`, y solo la sección `### ES` del CHANGELOG; constan en `.claude/gw/gw-opt-tokens.md` y
`.claude/gw/gw-update.md`.

## Qué pasó

`/gw-update` de 0.10.0 a 0.10.1 en la rama `claude/gw-update-0.10.1`: 115 archivos del flujo, `settings.json` con el
gancho de rama protegida ampliado, `AGENTS.md` fusionado a mano con la tabla de un subagente. Revisión de código sin
hallazgos; doctor sin FAIL; CI verde. Sin desviaciones del guarda de alcance.

## Candidatos

### R1 — Tabla de `AGENTS.md` sin la plantilla vieja (general: al flujo)

El subagente no pudo leer `git show v0.10.0:templates/es/AGENTS.md` (denegado por el clasificador: otro repo), así que
comparó proyecto y plantilla nueva y marcó sus decisiones de «merge» como pendientes de contrastar. `apply.py` ya imprime
el diff plantilla vieja → nueva de `REVIEW.md` y `GLOSSARY.md`, pero no el de un archivo que propone como `.gw-new`.

Propuesta: que `apply.py` imprima también ese diff (o lo escriba junto al `.gw-new`) para `AGENTS.md` y `CLAUDE.md`.
Riesgo: ninguno (solo informa).

### R2 — CHANGELOG entero en dos idiomas (general: al flujo)

El paso 2 de `gw-update` pide resumir las entradas «`### ES` o `### EN` según el idioma», pero el rango de `sed` que
usé imprimió ambas (2,9 k, ~81 k arrastrados). Propuesta: que la skill dé la orden que imprime solo la sección del
idioma. Riesgo: ninguno.

### R3 — Elección de agente para lecturas (general: al flujo)

`gw-update` dice «subagente ligero» sin nombrar el tipo; elegí `general-purpose` con `haiku` y arrancó con ~76 k contra
~31 k de `gw-worker`/`gw-reviewer`. Propuesta: que la skill nombre `gw-worker` para esas lecturas. Riesgo: tiene Edit y
Write; el encargo de solo lectura lo cubre.

## Barrido de leves

No se cierra bloque ni versión, así que no se propone barrido: ningún script tiene dos o más leves abiertos en `pending.md`.

## Para Galivelop-workflow

- R1: diff plantilla vieja → nueva de `AGENTS.md`/`CLAUDE.md` en la salida de `apply.py`.
- R2: orden de `gw-update` que imprime solo la sección del idioma del CHANGELOG.
- R3: `gw-update` nombra `gw-worker` para las lecturas repartidas.

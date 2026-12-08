# Retro 2026-12-08 — actualización del flujo a v0.10.2

**Estado:** aprobada por la persona (2026-12-08): T1 aplicada en `.claude/gw/gw-update.md` y `gw-opt-tokens.md`; R1-R3 recogidas bajo «Para Galivelop-workflow».

## Qué pasó

`/gw-update` de 0.10.1 a 0.10.2 en `claude/siguiente-ftxnzk`: 111 archivos del flujo, `AGENTS.md` fusionado (línea de
`branchCheck`), marcas a v0.10.2, entrada duplicada del gancho `review-before-main.sh` quitada de `settings.json`. Revisión
de código trivial (8 líneas de código), sin hallazgos; doctor sin FAIL; CI verde.

## Gasto (`gw-opt-tokens`)

Sesión corta: 31 llamadas, contexto medio 117 k, sin compactar; el arranque fijo es el 67 % de la entrada, así que no hay
curva que proponer. Lo único evitable: el `sed` del CHANGELOG imprimió la entrada 0.10.2 en los dos idiomas (~2 k, 55 k
arrastrados).

### T1 — Rango del CHANGELOG con `changelog.py` (proyecto)

0.10.2 trae `changelog.py` (E138), que da el rango por idioma. Propuesta: anotarlo en `.claude/gw/gw-update.md` (y en
«Costes conocidos» de `gw-opt-tokens.md`) en lugar del `sed`. Riesgo: ninguno.

## Candidatos

### R1 — `apply.py` dice «más ancho» de un matcher más estrecho (al flujo)

El aviso de `apply.py` mantiene el matcher antiguo `^mcp__github__(…)$|^Bash$` «por ser más ancho que el de la plantilla»,
pero es más estrecho que `^mcp__.*github.*__|^Bash$`, y `doctor.py` da FAIL por el duplicado diciendo que `--update` lo
quita (no lo quitó). Hubo que borrarlo a mano, y el clasificador del modo automático denegó la edición tres veces hasta que
la persona dio permiso. Propuesta: que `apply.py --update` sustituya el matcher antiguo conocido por el nuevo, o que el aviso
y `doctor.py` digan lo mismo y den la orden exacta. Riesgo: ninguno.

### R2 — Versión citada en el texto de `AGENTS.md` (al flujo)

La plantilla repite la versión en el texto («El flujo es Galivelop-workflow vX»), además de en la marca de la línea 1; subí
la marca y olvidé el texto hasta releerlo. Propuesta: que `doctor.py` avise si el texto y la marca de `AGENTS.md` difieren.
Riesgo: ninguno.

### R3 — `gw-update` y la bitácora (al flujo)

El paso 5.3 dice «update the log» sin nombrar `handoff.py done`; edité «Hecho» a mano y el `commit-msg` avisó (numeración,
tope de 5). Propuesta: que la skill nombre `handoff.py done "<texto>"`. Riesgo: ninguno.

## Barrido de leves

No se cierra bloque ni versión: ningún script tiene dos o más leves abiertos.

## Para Galivelop-workflow

- R1: `apply.py --update` sustituye el matcher antiguo de `review-before-main.sh`; aviso y `doctor.py` coherentes.
- R2: `doctor.py` avisa si la versión del texto de `AGENTS.md` y su marca difieren.
- R3: `gw-update` nombra `handoff.py done`.

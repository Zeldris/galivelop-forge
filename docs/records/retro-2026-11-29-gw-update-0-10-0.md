# Retro 2026-11-29 — actualización del flujo a v0.10.0

**Estado:** aprobada y aplicada (P1, P2, P3, P4); P2 y P3 quedan como notas para el flujo (`## For Galivelop-workflow`).

Sesión: `/gw-update` de v0.9.1 a v0.10.0 (110 archivos del flujo, 4 marcadores, un punto añadido a `CLAUDE.md`), un
merge con otra sesión que había subido la bitácora, CI verde y fase 1 trivial sin hallazgos.

## Propuestas

**P1 — Proyecto: nota de coste en `gw-opt-tokens.md`.** Hecha ya (aprobada en `gw-opt-tokens`): comparar plantillas con
`git diff -w --word-diff` y repartir lo de más de ~200 líneas. Salida: este repo.

**P2 — Flujo: `apply.py` no propone `AGENTS.md.gw-new` cuando solo cambia el reajuste de líneas.** La plantilla de
`AGENTS.md` cambió 173 líneas y casi todas eran reflujo; leerlo costó ~5 k tokens arrastrados en 20 llamadas y no había
nada que fusionar. Propuesta: comparar ignorando espacios y saltos de línea, y si no queda diferencia de texto, decir
«solo cambia el marcador» en lugar de escribir el `.gw-new`. Salida: `## For Galivelop-workflow`.

**P3 — Flujo: `gw-update` paso 1 y clones poco profundos.** El clon en la nube es superficial: sin el tag v0.9.1 el
`--dry-run` no pudo leer las plantillas viejas y mostró el aviso. Propuesta: que el paso 1 de la skill traiga también el
tag `v<X>` del proyecto (`git fetch --depth=1 origin tag v<X>`) junto al del destino. Salida: `## For Galivelop-workflow`.

**P4 — Proyecto: la celda «Siguiente paso» de la bitácora pasa del límite (800 caracteres; hoy ~1,3 k).** El aviso salió
en el commit. Propuesta: mover lo hecho con `handoff.py done` y dejar la celda en el siguiente paso. Salida: este repo,
en el siguiente commit de trabajo.

## For Galivelop-workflow

- P2 y P3 de arriba.
- `doctor` avisa de que `AGENTS.md` tiene 154 líneas (límite de aviso 150): la plantilla renderizada ya queda en el borde;
  valorar recortarla o subir el límite de aviso por defecto.

## Barrido de leves

Dos leves abiertos en `docs/records/pending.md` (W5 y registrar `docs/roadmap.md` en `plan`); tocan cosas distintas
(runner del CI y `gw.json`), así que ningún script reúne dos o más: no se propone barrido.

## Revisión de skills

`gw-update` guio bien el orden (rama protegida primero, dry run, confirmación). `gw-opt-tokens` y `retro` sin cambios.
Falló una vez la regla del paso 3 de `gw-update`: se leyó un diff largo en la sesión principal en vez de repartirlo (P1).

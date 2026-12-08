<!-- galivelop-workflow v0.10.2 -->
# Bitácora (traspaso)

> Léela entera al empezar cualquier sesión. Lo que no está subido no existe: commit + push en cada punto estable,
> con esta bitácora actualizada en el mismo commit. El flujo nunca la sobrescribe una vez creada.

## Estado actual

| Campo | Valor |
|---|---|
| **Rama** | `claude/siguiente-ftxnzk` (2026-12-03; trae `main` por merge, 8563c03) |
| **Fase / tarea** | Versión 0.1.0 (F1, datos). Hechas 0.1.0-1, -4, -5, -6, -7, -9 y -12 (en `main`, 505926b; detalle en «Hecho»). 0.1.0-2/3 bloqueadas por gart (revisado 2026-11-29 en 7d26869: hay código, pero sin versión ni etiqueta, sin `LICENSE`, sin kit `gart vendor` ni registro de espacios; `records/aviso-gart.md` al día). **Adelantadas sin copiar nada** (la persona, 2026-11-29: «1. a, 2. ok, 3. ok»): `tests/vendorcheck.py` (huella `gart.vendor/0`, campos supuestos), `gforge/schemas/gforge.dataset.0.json`; gart pasa la sintaxis 3.8 con `ast` (sin 3.8 real). Presupuesto de compactaciones: 1. |
| **Último punto estable** | 0.1.0-12 en `main` = 505926b (subida directa, confirmada por la persona 2026-11-28 en Q-11; CI verde, marca de revisión c0aabac, retro `retro-2026-11-28-0-1-0-12.md` aprobada y aplicada). `v0.1.0-pre.1` publicada sobre 74c2004. |
| **Siguiente paso** | Flujo v0.10.2 aplicado en la rama (pendiente: commit, tres fases y PR). Nada desbloqueado: llevar `docs/records/aviso-gart.md` a la persona (ver «Hecho») y seguir con 0.1.0-2/3 cuando gart esté disponible. |
| **Check** | `python3 -m unittest discover -s tests`, `python3 .claude/gw/scripts/tests-after-main.py`, `python3 .claude/gw/scripts/ci-local.py --validate`: verde (109 tests, 2 saltados hasta que exista `vendor/gart/`). Tras 0.1.0: barridos tres leves de `gforge` (picklado de `SourceError`/`PortUnavailable`, `__slots__` str en `_record`, fsync tras publicar en `build`); en 0.1.0-9 se cerraron narración vacía, `.JSONL`, comodines de maestros y `_publish` con directorio vacío. |

## Para la próxima publicación

F0: el DDD con las decisiones de §8 cerradas y el reparto en versiones; espera a F-1.

## Hecho (5 últimas)

0. 2026-12-08 — la persona fija el flujo de ramas: rama de trabajo → PR → rama de versión → PR → `main` (en «Reglas del proyecto» de `AGENTS.md`). Pendiente: confirmar `pushToProtected: pr` y crear la primera rama de versión.
1. 2026-12-08 — retro de v0.10.2 aprobada (T1 aplicada; R1-R3 al flujo); revisión de código trivial sin hallazgos; subida a main con confirmación de la persona.
2. 2026-12-08 — quitada de .claude/settings.json la entrada antigua de review-before-main.sh (duplicada por el matcher nuevo); AGENTS.md cita v0.10.2; doctor sin FAIL.
3. 2026-12-08 — flujo actualizado a Galivelop-workflow v0.10.2 (/gw-update): 111 archivos del flujo, AGENTS.md fusionado (línea de branchCheck = full; conservadas las reglas del proyecto), marcadores a v0.10.2. Pendiente: quitar de .claude/settings.json la entrada antigua de review-before-main.sh (duplicada por el matcher nuevo; doctor da FAIL).
4. 2026-12-03 — flujo actualizado a Galivelop-workflow v0.10.1 (/gw-update): 115 archivos del flujo, `settings.json` con el gancho de rama protegida ampliado (`push_files`, `create_or_update_file`, `delete_file`), `AGENTS.md` fusionado (conservados el punto de identidad del commit, «no se sigue con nada más» y «Reglas del proyecto»), marcadores a v0.10.1; doctor sin FAIL, `apply.py --check` en 0. Fase 1 (revisión del diff contra `main`): sin hallazgos; cerrados en `pending.md` la guarda de `push_files`/`create_or_update_file` y `</dev/null`. Fusionada en `main` por PR #1 (8563c03) con confirmación de la persona.
5. 2026-11-29 — flujo actualizado a Galivelop-workflow v0.10.0 (/gw-update): 110 archivos del flujo, marcadores, punto «Sin firmas de Claude» en CLAUDE.md; retro P1-P4 aprobada.

## Pendiente

Lo pendiente está en [`docs/records/pending.md`](records/pending.md); se añade y se quita allí.

## Comprobar el estado

- Últimos commits: `git fetch origin <rama> && git log --oneline -5 origin/<rama>`.
- El check: `python3 -m unittest discover -s tests`, `python3 .claude/gw/scripts/tests-after-main.py`, `python3 .claude/gw/scripts/ci-local.py --validate`.
- Flujo bien montado: `python3 .claude/gw/scripts/doctor.py`.
- Estado de la bitácora tal como lo recibe una sesión nueva: `python3 .claude/gw/scripts/recover.py --state`.

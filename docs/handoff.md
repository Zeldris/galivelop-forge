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
| **Siguiente paso** | Un agente en local pone en inglés la release `v0.1.0-pre.1` (orden en `docs/records/pending.md`). Flujo v0.10.2 aplicado en la rama (pendiente: commit, tres fases y PR). Nada desbloqueado: llevar `docs/records/aviso-gart.md` a la persona (ver «Hecho») y seguir con 0.1.0-2/3 cuando gart esté disponible. |
| **Check** | `python3 -m unittest discover -s tests`, `python3 .claude/gw/scripts/tests-after-main.py`, `python3 .claude/gw/scripts/ci-local.py --validate`: verde (109 tests, 2 saltados hasta que exista `vendor/gart/`). Tras 0.1.0: barridos tres leves de `gforge` (picklado de `SourceError`/`PortUnavailable`, `__slots__` str en `_record`, fsync tras publicar en `build`); en 0.1.0-9 se cerraron narración vacía, `.JSONL`, comodines de maestros y `_publish` con directorio vacío. |

## Para la próxima publicación

F0: el DDD con las decisiones de §8 cerradas y el reparto en versiones; espera a F-1.

## Hecho (5 últimas)

1. 2026-12-09 — lo público, en inglés (la persona): README traducido y `languages.public.primary: "en"` en `.claude/gw.json`; la descripción del repo ya lo estaba. Las notas de `v0.1.0-pre.1` en inglés están en `docs/records/release-0.1.0.en.md`: la sesión no puede editar releases (403), las pega la persona. Desde aquí, commits y PR también en inglés (regla en «Reglas del proyecto» de AGENTS.md).
2. 2026-12-08 — GVSDealer activado (`gvsd.enabled: true`, `gvsd` 0.1.0a1 instalado, skills `gvsd-send`/`gvsd-inbox` en `.claude/skills/`). Buzón leído (vacío) tras dar acceso de lectura a `zeldris/gvsd-data` a la sesión.
3. 2026-12-08 — confirmado: pushToProtected pr y rama de versión version/0.1.0 creada desde main; mismo flujo en galivelop-evaluator.
4. 2026-12-08 — la persona fija el flujo de ramas: rama de trabajo → PR → rama de versión → PR → main (en «Reglas del proyecto» de AGENTS.md). Pendiente: confirmar pushToProtected: pr y crear la primera rama de versión.
5. 2026-12-08 — retro de v0.10.2 aprobada (T1 aplicada; R1-R3 al flujo); revisión de código trivial sin hallazgos; subida a main con confirmación de la persona.

## Pendiente

Lo pendiente está en [`docs/records/pending.md`](records/pending.md); se añade y se quita allí.

## Comprobar el estado

- Últimos commits: `git fetch origin <rama> && git log --oneline -5 origin/<rama>`.
- El check: `python3 -m unittest discover -s tests`, `python3 .claude/gw/scripts/tests-after-main.py`, `python3 .claude/gw/scripts/ci-local.py --validate`.
- Flujo bien montado: `python3 .claude/gw/scripts/doctor.py`.
- Estado de la bitácora tal como lo recibe una sesión nueva: `python3 .claude/gw/scripts/recover.py --state`.

<!-- galivelop-workflow v0.10.0 -->
# Bitácora (traspaso)

> Léela entera al empezar cualquier sesión. Lo que no está subido no existe: commit + push en cada punto estable,
> con esta bitácora actualizada en el mismo commit. El flujo nunca la sobrescribe una vez creada.

## Estado actual

| Campo | Valor |
|---|---|
| **Rama** | `claude/gart-adelanto` (esta sesión, 2026-11-29; salió de `claude/siguiente-ftxnzk` al ver que otra sesión subía allí el flujo v0.10.0, y la trae por merge) |
| **Fase / tarea** | Versión 0.1.0 (F1, datos). Hechas 0.1.0-1, -4, -5, -6, -7, -9 y -12 (en `main`, 505926b; detalle en «Hecho»). 0.1.0-2/3 bloqueadas por gart (revisado 2026-11-29 en 7d26869: hay código, pero sin versión ni etiqueta, sin `LICENSE`, sin kit `gart vendor` ni registro de espacios; `records/aviso-gart.md` al día). **Adelantadas sin copiar nada** (la persona, 2026-11-29: «1. a, 2. ok, 3. ok»): `tests/vendorcheck.py` (huella `gart.vendor/0`, campos supuestos), `gforge/schemas/gforge.dataset.0.json`; gart pasa la sintaxis 3.8 con `ast` (sin 3.8 real). Presupuesto de compactaciones: 1. |
| **Último punto estable** | `claude/gart-adelanto` en `main` = cdab439 (subida directa, fast-forward, confirmada por la persona 2026-11-29: «1. sí»; pre-push en verde, CI verde, marca de revisión cdab439, retro `retro-2026-11-29-gart-adelanto.md` aprobada). Antes: 0.1.0-12 en 505926b; `v0.1.0-pre.1` sobre 74c2004. |
| **Siguiente paso** | Nada en curso: `claude/gart-adelanto` ya está en `main` (cdab439). 0.1.0-2/3 siguen bloqueadas por gart: llevar `records/aviso-gart.md` a gart (la persona) y, cuando gart publique versión, `LICENSE` y kit `gart vendor`, copiar a `vendor/gart/` y quitar los 2 tests saltados. 0.2.0: revisado 2026-11-29, GVE ya en v0.4.1 y gmod en v0.1.0 (gart sin cambios desde 7d26869); esperan respuesta Q-12 (abrir 0.2.0 ya, rec. a) y Q-13 (quitar el bloqueo del roadmap, rec. sí). Con «a», primero un subagente lee GVE y gmod y devuelve resumen con rutas. Leves en `docs/records/pending.md`. Aviso para Tarkor: Cerebras, Mistral y SambaNova fallan en su `.env`. |
| **Check** | `python3 -m unittest discover -s tests`, `python3 .claude/gw/scripts/tests-after-main.py`, `python3 .claude/gw/scripts/ci-local.py --validate`: verde (109 tests, 2 saltados hasta que exista `vendor/gart/`). Tras 0.1.0: barridos tres leves de `gforge` (picklado de `SourceError`/`PortUnavailable`, `__slots__` str en `_record`, fsync tras publicar en `build`); en 0.1.0-9 se cerraron narración vacía, `.JSONL`, comodines de maestros y `_publish` con directorio vacío. |

## Para la próxima publicación

F0: el DDD con las decisiones de §8 cerradas y el reparto en versiones; espera a F-1.

## Hecho (5 últimas)

1. 2026-11-29 — flujo actualizado a Galivelop-workflow v0.10.0 (/gw-update): 110 archivos del flujo, marcadores, punto «Sin firmas de Claude» en CLAUDE.md; retro P1-P4 aprobada.
2. 2026-11-27 — 0.1.0-7: `gforge/datasets.py`: `build` (criba, parte, escribe `datasets/<objetivo>/<versión>/` con `LICENSE` y `manifest.json` `gforge.dataset/0`), `combine`/`model_licence` (unión de condiciones; licencia desconocida o ausente falla), la versión no se sobrescribe, los rechazados van por id y regla sin texto.
3. 2026-11-27 — 0.1.0-6: particiones deterministas (`gforge/splits.py`): cubo = sha256(semilla, id), test < val < train; id repetido o semilla vacía fallan con motivo.
4. 2026-11-27 — 0.1.0-5: filtros de datos personales y de maestro (`gforge/filters.py`, `gforge/teachers.py`); `pyproject.toml` empaqueta también `gforge.sources`.
5. 2026-11-26 — 0.1.0-2: gart leído con un subagente; sin código, ADR 0002 sin detalle del test de huella, sin LICENSE ni registro de espacios. Preguntas Q-1..Q-3, respondidas: seguir con 0.1.0-4..7 y aviso a gart escrito (`docs/records/aviso-gart.md`, con el choque Python 3.10 frente a 3.8).

## Pendiente

Lo pendiente está en [`docs/records/pending.md`](records/pending.md); se añade y se quita allí.

## Comprobar el estado

- Últimos commits: `git fetch origin <rama> && git log --oneline -5 origin/<rama>`.
- El check: `python3 -m unittest discover -s tests`, `python3 .claude/gw/scripts/tests-after-main.py`, `python3 .claude/gw/scripts/ci-local.py --validate`.
- Flujo bien montado: `python3 .claude/gw/scripts/doctor.py`.
- Estado de la bitácora tal como lo recibe una sesión nueva: `python3 .claude/gw/scripts/recover.py --state`.

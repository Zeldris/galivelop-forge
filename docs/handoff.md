<!-- galivelop-workflow v0.10.0 -->
# Bitácora (traspaso)

> Léela entera al empezar cualquier sesión. Lo que no está subido no existe: commit + push en cada punto estable,
> con esta bitácora actualizada en el mismo commit. El flujo nunca la sobrescribe una vez creada.

## Estado actual

| Campo | Valor |
|---|---|
| **Rama** | `claude/siguiente-ftxnzk` (sigue a `ccr-9d1db1a5-uvw2uh`, traída por fast-forward) |
| **Fase / tarea** | Versión 0.1.0 (F1, datos). Hecha 0.1.0-12 en la rama (falso teléfono con fecha ISO; exports reales validados: destilación 374 leídos, 179 pasan; DPO 485 leídos, 363 pasan; `docs/sources/tarkor.md`). Hechas 0.1.0-9 (barrido de leves), 0.1.0-1, 0.1.0-4, 0.1.0-5, 0.1.0-6 y 0.1.0-7 (`gforge.datasets`; `gforge.splits`; `gforge.filters`: correos, teléfonos y nombres de una lista que da quien llama, fuera del repo; `gforge.teachers`: lista de maestros abiertos que falla cerrada). 0.1.0-2/3 bloqueadas por gart. Q-6 contestada (lista de maestros confirmada). Presupuesto de compactaciones: 1 (para la 0.1.0 entera). |
| **Último punto estable** | 0.1.0-11 en `main` = 3f53b06 (subida directa, confirmada por la persona 2026-11-27; CI verde, marca de revisión `a4751dd`, retro `retro-2026-11-27-0-1-0-11.md` aprobada y aplicada). `v0.1.0-pre.1` publicada sobre 74c2004. |
| **Siguiente paso** | Llevar 0.1.0-12 a `main` con las tres fases (decidido por la persona 2026-11-28; el DPO real ya está validado). Hechos `merge-main.py` (al día) y la fase 1 (revisión trivial en la sesión: 1 hallazgo medio, falso negativo de teléfono con prefijo y separador largo, arreglado y con test rojo sin arreglo). Hecho `gw-opt-tokens` (sin propuestas); retro `docs/records/retro-2026-11-28-0-1-0-12.md` aprobada (Q-8 a Q-11): P1 test combinatorio y P2 regla en `REVIEW.md` aplicadas; P3 (copia local del flujo a v0.9.1) la hace la persona. Subida directa confirmada (Q-11). Flujo actualizado a v0.10.0 en esta rama (`/gw-update`, 2026-11-29; marcadores de `REVIEW.md`, `GLOSSARY.md`, bitácora y `gw-opt-tokens.md` subidos; añadido a `CLAUDE.md` el punto «Sin firmas de Claude»; `AGENTS.md` sin cambios de fondo; aviso de `doctor`: `AGENTS.md` con 154 líneas, pasa de 150). Falta: revisar el cambio del flujo (fase 1: solo lo editado a mano), `reviewed.sh`, subida directa con su confirmación. Después nada desbloqueado: 0.1.0-2/3 esperan a gart (sin releases, sin `LICENSE`, Q-17 abierta); 0.2.0, a GVE 0.3 y gmod. Leves en `docs/records/pending.md`; notas W1-W5 para el flujo. Aviso para Tarkor (no se toca desde aquí): Cerebras, Mistral y SambaNova fallan en su `.env`. |
| **Check** | `python3 -m unittest discover -s tests`, `python3 .claude/gw/scripts/tests-after-main.py`, `python3 .claude/gw/scripts/ci-local.py --validate`: verde (92 tests). Tras 0.1.0: barridos tres leves de `gforge` (picklado de `SourceError`/`PortUnavailable`, `__slots__` str en `_record`, fsync tras publicar en `build`); en 0.1.0-9 se cerraron narración vacía, `.JSONL`, comodines de maestros y `_publish` con directorio vacío. |

## Para la próxima publicación

F0: el DDD con las decisiones de §8 cerradas y el reparto en versiones; espera a F-1.

## Hecho (5 últimas)

1. 2026-11-27 — 0.1.0-7: `gforge/datasets.py`: `build` (criba, parte, escribe `datasets/<objetivo>/<versión>/` con `LICENSE` y `manifest.json` `gforge.dataset/0`), `combine`/`model_licence` (unión de condiciones; licencia desconocida o ausente falla), la versión no se sobrescribe, los rechazados van por id y regla sin texto.
2. 2026-11-27 — 0.1.0-6: particiones deterministas (`gforge/splits.py`): cubo = sha256(semilla, id), test < val < train; id repetido o semilla vacía fallan con motivo.
3. 2026-11-27 — 0.1.0-5: filtros de datos personales y de maestro (`gforge/filters.py`, `gforge/teachers.py`); `pyproject.toml` empaqueta también `gforge.sources`.
4. 2026-11-26 — 0.1.0-2: gart leído con un subagente; sin código, ADR 0002 sin detalle del test de huella, sin LICENSE ni registro de espacios. Preguntas Q-1..Q-3, respondidas: seguir con 0.1.0-4..7 y aviso a gart escrito (`docs/records/aviso-gart.md`, con el choque Python 3.10 frente a 3.8).
5. 2026-11-26 — 0.1.0-1: paquete `gforge` con `pyproject.toml`, `ports.py` (`PortUnavailable` y los puertos `Unavailable*`), `services.py`; `tests/test_smoke.py` sustituido.

## Pendiente

Lo pendiente está en [`docs/records/pending.md`](records/pending.md); se añade y se quita allí.

## Comprobar el estado

- Últimos commits: `git fetch origin <rama> && git log --oneline -5 origin/<rama>`.
- El check: `python3 -m unittest discover -s tests`, `python3 .claude/gw/scripts/tests-after-main.py`, `python3 .claude/gw/scripts/ci-local.py --validate`.
- Flujo bien montado: `python3 .claude/gw/scripts/doctor.py`.
- Estado de la bitácora tal como lo recibe una sesión nueva: `python3 .claude/gw/scripts/recover.py --state`.

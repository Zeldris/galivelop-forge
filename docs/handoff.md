<!-- galivelop-workflow v0.10.2 -->
# Bitácora (traspaso)

> Léela entera al empezar cualquier sesión. Lo que no está subido no existe: commit + push en cada punto estable,
> con esta bitácora actualizada en el mismo commit. El flujo nunca la sobrescribe una vez creada.

## Estado actual

| Campo | Valor |
|---|---|
| **Rama** | `claude/siguiente-ftxnzk` (2026-12-03; trae `main` por merge, 8563c03) |
| **Fase / tarea** | Versión 0.1.0 (F1, datos). Hechas 0.1.0-1, -4, -5, -6, -7, -9 y -12 (en `main`, 505926b; detalle en «Hecho»). 0.1.0-2/3 bloqueadas por gart (revisado 2026-11-29 en 7d26869: hay código, pero sin versión ni etiqueta, sin `LICENSE`, sin kit `gart vendor` ni registro de espacios; `records/aviso-gart.md` al día). **Adelantadas sin copiar nada** (la persona, 2026-11-29: «1. a, 2. ok, 3. ok»): `tests/vendorcheck.py` (huella `gart.vendor/0`, campos supuestos), `gforge/schemas/gforge.dataset.0.json`; gart pasa la sintaxis 3.8 con `ast` (sin 3.8 real). Presupuesto de compactaciones: 1. |
| **Último punto estable** | `claude/gart-adelanto` en `main` = cdab439 (subida directa, fast-forward, confirmada por la persona 2026-11-29: «1. sí»; pre-push en verde, CI verde, marca de revisión cdab439, retro `retro-2026-11-29-gart-adelanto.md` aprobada). Antes: 0.1.0-12 en 505926b; `v0.1.0-pre.1` sobre 74c2004. |
| **Siguiente paso** | 0.2.0-3 en curso (`roadmap.md`; Q-17/18: n5 del actual frente a `tarkor-narrador-qwen25`, Tarkor 60cc6b6). Corrida relanzada el 2026-12-03 18:58 y **parada por la persona** (37 narraciones a medias en `~/gve-forge/qwen25/`). Para relanzar: `podman start tarkor-postgres` si hace falta, apartar `qwen25/narrar-trabajo.json` y `reg-trabajo.jsonl`, y `cd ~/gve-forge && setsid nohup ./run-qwen25.sh > run.log 2>&1 &` vía `flatpak-spawn --host bash -lic` (~110 min, `FIN OK`). Para pararla: matar por PID los `tsx` (`pkill -f` se mata a sí mismo). El 2026-12-10 no se lanzó (Deck ocupada con Portal-Galivelop, Q-19); la sesión corre ya en el host (sin `flatpak-spawn`) y Ollama no respondía: arrancar `~/ollama-bin/bin/ollama serve` antes. Luego: ingerir `~/gve-forge/qwen25/narrar-{trabajo,reserva}.json`, validar `indice_hash` `sha256:69d1ae90…` y comparar con n5. 0.1.0-2/3 bloqueadas por gart. Leves en `docs/records/pending.md`. Aviso Tarkor: Cerebras, Mistral, SambaNova fallan en `.env`. |
| **Check** | `python3 -m unittest discover -s tests`, `python3 .claude/gw/scripts/tests-after-main.py`, `python3 .claude/gw/scripts/ci-local.py --validate`: verde (130 tests, 2 saltados hasta que exista `vendor/gart/`). Tras 0.1.0: barridos tres leves de `gforge` (picklado de `SourceError`/`PortUnavailable`, `__slots__` str en `_record`, fsync tras publicar en `build`); en 0.1.0-9 se cerraron narración vacía, `.JSONL`, comodines de maestros y `_publish` con directorio vacío. |

## Para la próxima publicación

F0: el DDD con las decisiones de §8 cerradas y el reparto en versiones; espera a F-1.

## Hecho (5 últimas)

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

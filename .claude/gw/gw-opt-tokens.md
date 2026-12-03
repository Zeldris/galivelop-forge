<!-- galivelop-workflow v0.10.1 -->
# gw-opt-tokens — notas del proyecto

Las lee la skill `gw-opt-tokens` antes de proponer nada, y se actualizan cuando la persona aprueba un cambio. El flujo
las crea una vez; desde entonces son del proyecto.

## Herramientas que ya ahorran

<!-- Una línea cada una, con cómo se corre. -->
- `python3 .claude/gw/scripts/recover.py --state` y `--search "<texto>"`: recuperar lo que se llevó una
  compactación.
- `gw-orchestrate-dealer`: el trabajo de más de un paso, repartido a subagentes de contexto limpio.

## Costes conocidos

<!-- Lo que se ha visto que cuesta mucho en este proyecto (archivos grandes leídos enteros, salidas largas...). -->
- El arranque fijo (prompt, herramientas, MCP) es ~95 k por llamada, el 81 % de la entrada; en Claude en la nube los
  conectores no se pueden desactivar (T1 rechazada): solo baja con menos llamadas.
- `AGENTS.md` se leyó 12 veces en una sesión: se lee una vez por tarea; para una regla puntual, `grep -n` (T3).

- Un test o módulo editado en varios ajustes seguidos se releyó 6 veces (`tests/test_source_tarkor.py`): léelo una vez
  entero antes de editar y agrupa los ajustes en una sola pasada.

- En `/gw-update`, compara plantillas con `git diff -w --word-diff` (el reajuste de líneas no es cambio) y reparte a un
  subagente ligero la lectura de lo que pase de ~200 líneas: un diff de plantillas leído entero se arrastró ~100 k.

- La bitácora (`docs/handoff.md`) se leyó 7 veces y `docs/records/aviso-gart.md` 5 en una sesión (~85 k arrastrados):
  se leen una vez por sesión; un campo suelto, con `recover.py --state` o `grep -n` (P1, retro 2026-11-29).

## Ajustes en vigor

- Ventana de compactación automática: `CLAUDE_CODE_AUTO_COMPACT_WINDOW` en `.claude/settings.json`.

## Referencias medidas

<!-- Cifras medidas con las que comparar: fecha, sesión, contexto medio, llamadas, total. -->
- 2026-11-26, sesión a54c4183 (instalación, F-1, F0): 64 llamadas, contexto medio 117 k, 7,48 M de entrada; con
  los subagentes, 10,08 M.
- 2026-11-27, sesión e13ef396 (bloque 0.1.0, revisión y arreglos): 16 llamadas, contexto medio 96 k (84 % arranque
  fijo), 1,53 M de entrada; con los subagentes (reviewer sonnet 5 llamadas, worker opus 9), 1,95 M.
- 2026-11-27, sesión 3a868f3e (0.1.0-9, fase 1 y arreglos): 31 llamadas, contexto medio 105 k (76 % arranque fijo),
  3,27 M de entrada; con los subagentes (reviewer opus 7 llamadas), 3,84 M. Sin compactaciones.
- 2026-11-29, sesión 1beba623 (0.1.0-2/3 adelantadas): 39 llamadas, contexto medio 73 k (29 % arranque fijo), 2,86 M
  de entrada; con los subagentes (worker sonnet 19, Explore sonnet 7), 3,89 M. Sin compactaciones.

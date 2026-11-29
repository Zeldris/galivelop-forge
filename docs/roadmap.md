# Roadmap de galivelop-forge

Los hitos de `docs/ddd.md` §7 repartidos en versiones semver. Cada tarea tiene un id (`<versión>-<n>`) para los
commits y un estado: `hecho`, `en curso`, `pendiente` o `bloqueado (<por qué>)`. Una versión se cierra cuando todas
sus tareas están hechas y se cumple su «Pasa si».

| Versión | Hito | Pasa si | Depende de | Estado |
|---|---|---|---|---|
| 0.0.1 | F-1 + F0 | DDD borrador 2, ADR 0001-0013, reglas y roadmap en `main`. | — | hecho |
| 0.1.0 | F1 Datos | Un export real de Tarkor entra como `gforge.dataset/0` válido en gart, con las invariantes 1, 2, 3, 7, 9 y 10 con su test. | gart (alta de `gforge`) | pendiente |
| 0.2.0 | F2 Línea base | Hay una `gve.evidence/1` válida del narrador para el modelo actual y para el candidato pequeño. | GVE 0.3, gmod | abierta (GVE v0.4.1 y gmod v0.1.0 publicados; Q-12, 2026-11-29) |
| 0.3.0 | F3 Peldaño 1 | Prompt y Modelfile del narrador tienen su `gve.comparison/1` y `next_rung` decide con ella. | 0.2.0, grun | bloqueado (0.2.0, grun) |
| 0.4.0 | F4 Peldaño 2 | Un SFT con LoRA/QLoRA hecho fuera de la Deck da un GGUF que corre en la Deck y tiene su medida. | 0.3.0 | bloqueado (0.3.0) |
| 0.5.0 | F5 Publicación | El primer modelo que pasa se publica solo en Hugging Face con su `gforge.card/0`. | 0.4.0, credencial de HF | bloqueado (0.4.0) |
| 0.6.0 | F6 Peldaño 3 | Un DPO del narrador tiene su medida, y un segundo objetivo de otra aplicación entra con su adaptador. | 0.5.0 | bloqueado (0.5.0) |
| 1.0.0 | Estable | Se cumplen los criterios de éxito 1-4 del DDD §1 y los artefactos `gforge.*` pasan de `/0` a `/1`. | 0.6.0 | bloqueado (0.6.0) |

## 0.0.1: diseño (F-1 + F0)

- 0.0.1-1 DDD borrador 2 con las decisiones q1-q13. `hecho`
- 0.0.1-2 ADR 0001-0013. `hecho`
- 0.0.1-3 `AGENTS.md`, `REVIEW.md` y `GLOSSARY.md` al día con los ADR. `hecho`
- 0.0.1-4 Este roadmap. `hecho`
- 0.0.1-5 Revisión del bloque, retro y subida a `main` con la confirmación de la persona. `hecho`

## 0.1.0: datos (F1)

- 0.1.0-1 Paquete `gforge` (stdlib), puertos vacíos que fallan cerrados (invariante 10) y test de importación limpia (invariante 7). `hecho`
- 0.1.0-2 Vendorizar gart con su test de huella sha256; alta del espacio `gforge` en gart. `bloqueada`: gart tiene código desde 7d26869, pero sin versión ni etiqueta, sin `LICENSE`, sin el kit `gart vendor` (`VENDOR.json`, `gart.vendor/0`) y sin registro de espacios; aviso en [`records/aviso-gart.md`](records/aviso-gart.md), revisado 2026-11-29. Adelantado sin copiar nada: test de huella (`tests/vendorcheck.py`, `tests/test_vendor_gart.py`; formato `gart.vendor/0` supuesto, campo `files`), Python 3.8, borrador del esquema.
- 0.1.0-3 Esquema `gforge.dataset/0` y su validación. `bloqueada` (espera a 0.1.0-2). Adelantado: borrador del esquema en [`gforge/schemas/gforge.dataset.0.json`](../gforge/schemas/gforge.dataset.0.json), con test de conformidad que se salta hasta que exista `vendor/gart/`.
- 0.1.0-4 Fuente Tarkor: leer los exports de destilación y DPO (sin ejecutar los scripts del juego). `hecho`: `gforge.sources.tarkor`, formato en [`sources/tarkor.md`](sources/tarkor.md); probado con exports reales de destilación y DPO (2026-11-28, `sources/tarkor.md`).
- 0.1.0-5 Filtros de datos personales (invariante 2) y de maestro (invariante 9, lista de maestros abiertos). `hecho`: `gforge.filters` y `gforge.teachers`; la lista de maestros, a falta de que la persona la confirme (Q-6).
- 0.1.0-6 Particiones deterministas por semilla y hash (invariante 3); `test` como lote de reserva del GVE. `hecho`: `gforge.splits` (cubo por sha256 de semilla e id; no depende del orden ni de los demás ejemplos).
- 0.1.0-7 La licencia viaja (invariante 1) y `datasets/<objetivo>/<versión>/` en el repo. `hecho`: `gforge.datasets` (`build` criba, parte y escribe `<partición>.jsonl`, `LICENSE` y `manifest.json` `gforge.dataset/0` provisional; `combine`/`model_licence` dan la licencia más restrictiva; una versión no se sobrescribe).
- 0.1.0-8 Barrido de leves de `gforge/datasets.py` (retro del bloque 0.1.0). `hecho`: `combine` falla con `LicenceError` si mezcla CC BY-SA con NC; `build` publica sin ventana `exists`→`rename`, con `fsync` y limpia el temporal; `date` debe ser ISO; `_record` recoge los `__slots__` heredados. Una fuente `build` con `CC-BY-SA-4.0` nunca puede construir: falla cerrado frente a la licencia NC-SA del contenido.
- 0.1.0-9 Barrido de leves de 0.1.0-5. `hecho`: los patrones de maestros abiertos se anclan al inicio del nombre (tras el prefijo de proveedor) y llama-3.2 visión y deepseek-r1-distill-llama se rechazan; `_narration` rechaza una narración vacía; `read_distillation` acepta `.JSONL`; `_publish` documenta el reemplazo de un directorio vacío en POSIX, con test.
- 0.1.0-10 Barrido de leves de `gforge/datasets.py` (retro 2026-11-27). `_record` falla con `DatasetError` ante un slot `__dict__`; `_publish` avisa si falla el fsync del directorio padre; el docstring de `build` dice la excepción del directorio de versión vacío. `hecho`, con test rojo sin arreglo en los dos primeros.
- 0.1.0-12 Falso positivo de teléfono con una fecha ISO con rango (`2026-07-21/22`, 10 dígitos), visto al leer el export real de destilación de Tarkor. `hecho`: `_has_phone` descarta el tramo de dígitos que es entero una fecha ISO; una pegada a otros grupos de dígitos, con cualquier separador (`(91) 2026-07-21`, `91  2026-07-21`), sigue contando (arreglo de la revisión de fase 1). Test rojo sin arreglo.

## 0.2.0: línea base (F2)

Abierta el 2026-11-29 (Q-12) con 0.1.0-2/3 aún bloqueadas por gart. Lo que se sabe de los hermanos (lectura del
2026-11-29): el GVE (v0.4.1, Python ≥3.10, sin `LICENSE`) no corre modelos; convierte la salida de `rag-eval` de
Tarkor en `gve.evidence/1` con `python3 -m gve record` y la comprueba con `gve validate`; el esquema vive en
`gve/evidence.py`, sin JSON Schema. La señal del narrador es la cobertura de entidades (`gve narration`). gmod
(v0.1.0, stdlib, MIT) da `detect_hardware` y `recommend(task, machine, catalog)`, sin roles ni CLI. Decidido (Q-14 a Q-16,
2026-11-29): la evidencia del narrador es `rag-eval --narrar` (work + reserve) más la cobertura de `gve narration`;
el GVE se usa por CLI en subproceso; el candidato es `qwen2.5-1.5b-instruct:gguf-q4_k_m` (`qwen3.5-2b` de reserva).

- 0.2.0-1 `MeasurePort` sobre el GVE por CLI (`python3 -m gve`, subproceso): `record` y `validate`; falla cerrado
  con la orden que lo instala si no está. Tests con un `gve` falso. `hecho`: `gforge/measure_gve.py` (`GveMeasurePort`, `RagEvalRun`; `record --json`, `validate --json`, `narration --json`; exige lotes work y reserve; `lore` e `index_hash` pasan a `--lore`/`--index-hash`, sin los que el GVE real no da el registro por evidencia). Probado a mano contra el GVE v0.4.1 real con `narrar-trabajo/reserva.json` de su `docs/evidence/tarkor/2026-11-21-0.3/n5` y el lore de Tarkor en 60cc6b6: `gve.evidence/1` válida (470 + 40 casos), cobertura media 0,209 / 0,184 (2026-11-29).
- 0.2.0-2 `MachinePort` sobre gmod (`detect_hardware`, `recommend("text", ...)`) y la `Baseline` del objetivo
  narrador: modelo actual `tarkor-narrador-llama31` → `llama3.1-8b-instruct:gguf-q4_k_m` (correspondencia fijada
  en forge) y el candidato pequeño `qwen2.5-1.5b-instruct:gguf-q4_k_m` (Q-16). `hecho`: `gforge/machine_gmod.py` (`GmodMachinePort`, `BaseModelQuery`; gmod no se importa: un puente `python3 -c` imprime un JSON, falla cerrado con la orden que instala gmod; `register` no existe en gmod v0.1.0 y da `PortUnavailable`) y `gforge/narrator_baseline.py` (`narrator_baseline`, `Baseline`, falla cerrado si el candidato no cabe). Nota: qwen3.5-2b solo tiene `gguf-q8_0` en el catálogo de gmod, la reserva sería esa variante. Probado contra el gmod real en `steam-deck`: ambas variantes `fits`.
- 0.2.0-3 Las dos `gve.evidence/1` del narrador (actual y candidato), lotes `work` y `reserve`, a partir de
  `rag-eval --narrar` de Tarkor. Depende de la máquina: lo corre la persona en la Deck; aquí se ingieren y validan.
  `en curso`: leído Tarkor (2026-11-29). `npm run -s rag-eval -- --json --narrar` en `backend/` (`IA_PERFIL=deck`);
  work = casos por defecto (470), reserve = `--casos ia/rag-casos-reserva.jsonl`; el narrador sale solo de la variable
  `OLLAMA_MODEL_NARRADOR` (solo Ollama; un GGUF se importa con `ollama create`). La evidencia actual de n5 del GVE es
  de Tarkor 60cc6b6 con `tarkor-narrador-llama31`. Decidido (Q-17, Q-18): se reutiliza esa como la del modelo actual y
  el candidato se corre en un worktree de Tarkor en 60cc6b6, como `tarkor-narrador-qwen25` (el `Modelfile.llama31`
  con solo `FROM qwen2.5:1.5b-instruct-q4_K_M`); su `indice_hash` tiene que ser `sha256:69d1ae90…`. Espera a la corrida de la persona.
- 0.2.0-4 Avisos a los hermanos: GVE (`LICENSE`, JSON Schema de `gve.evidence/1`, máquina y motor en la evidencia:
  ya pedido por gmod en GVE #17), gmod (etiqueta que fije la API) y Tarkor (el narrador ya se elige con `OLLAMA_MODEL_NARRADOR`;
  falta un flag de `rag-eval` y el modelo en su salida, para que la evidencia diga qué narrador midió). `pendiente`
- 0.2.0-5 Revisión, retro y subida a `main` con la confirmación de la persona. `pendiente`

## 0.3.0 en adelante

Las tareas se detallan al abrir cada versión, con los DDD de gmod y grun y la versión 0.3 del GVE ya disponibles. Lo
que no se puede probar con tests aquí (la Deck, una GPU alquilada) se apunta como pendiente, con quién lo comprueba y
dónde.

Avisos que hay que dar a los repos hermanos (a cargo de la persona o de una sesión en ese repo; desde aquí no se
modifican):
- gart: alta del espacio `gforge`.
- gmod/grun: lo que forge espera de `MachinePort` y `QueuePort`.
- GVE: forge va a consumir `gve.evidence/1` y `gve.comparison/1` del narrador.

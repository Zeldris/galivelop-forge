# Questions

Questions for the user, one entry each; `python3 .claude/gw/scripts/questions.py` reads and rewrites this
file (format: header of scripts/questions.py). Answer by number: `questions.py answer "5. a, 6. ok"`.

## Q-1
- Refs: 0.1.0-2
- Status: answered
- Asked: 2026-11-26
- Question: gart todavía no tiene código (main en 2eca8da: solo documentación y flujo), así que no hay nada que vendorizar. ¿Cómo sigo? a) espero a gart sin avanzar; b) salto a 0.1.0-4..7 y dejo 0.1.0-2/3 bloqueadas; c) escribo en gforge un validador mínimo provisional de gforge.dataset/0 tras un puerto y lo cambio por gart cuando exista.
- Recommendation: b) Bloquear 0.1.0-2 y 0.1.0-3 hasta que gart publique código, y seguir ya con 0.1.0-4 a 0.1.0-7, que no dependen de gart; el dataset se valida al final con gart vendorizado.
- Answer: b
- Answered: 2026-11-27

## Q-2
- Refs: 0.1.0-2
- Status: answered
- Asked: 2026-11-26
- Question: ¿Redacto ya el aviso para gart (alta del espacio gforge y propuesta de la forma del test de huella sha256, que su ADR 0002 no define)?
- Recommendation: Sí: redacto en este repo (docs/records/aviso-gart.md) el aviso para gart: alta del espacio gforge, el KindId gforge.dataset/0, y una propuesta de cómo es el test de huella (qué bytes se hashean, dónde va el hash esperado y la versión), que ADR 0002 de gart no concreta. Lo llevas tú o una sesión en gart.
- Answer: ok
- Answered: 2026-11-27

## Q-3
- Refs: 0.1.0-2
- Status: answered
- Asked: 2026-11-26
- Question: gart no tiene archivo LICENSE (su ADR 0006 dice «la misma licencia que los demás repos Galivelop», sin fijarla). ¿Lo dejo como pendiente para gart en el aviso?
- Recommendation: Lo decide gart; aquí solo se apunta como pendiente en el aviso (sin licencia no se puede vendorizar ni declarar en THIRD-PARTY.md).
- Answer: ok
- Answered: 2026-11-27

## Q-4
- Refs: 0.1.0-4
- Status: answered
- Asked: 2026-11-27
- Question: Para 0.1.0-4 tengo que leer los exports de Tarkor, pero esta sesión no tiene su repo y el añadirlo (add_repo de Zeldris/Instalador-WMF-Tarkor) lo bloqueó el modo automático. ¿Cómo sigo? a) lo autorizas (o lo añades tú a la sesión) y lo leo con un subagente; b) me pasas un export de ejemplo (destilación y DPO) y trabajo sobre él; c) adelanto 0.1.0-5/6 sobre un registro genérico y dejo 0.1.0-4 bloqueada.
- Recommendation: a) Añadirlo solo para lectura: lo lee un subagente y devuelve un resumen con rutas y el formato de los exports; desde aquí no se modifica.
- Answer: a
- Answered: 2026-11-27

## Q-5
- Refs: 0.1.0-4
- Status: answered
- Asked: 2026-11-27
- Question: ¿Es Zeldris/Instalador-WMF-Tarkor el repo que tiene los scripts de dataset de Tarkor (es el único que encuentro con ese nombre)?
- Recommendation: Sí, si los scripts del DDD (generate-distillation-dataset.ts, generate-dpo-dataset.ts…) están en ese repo; si no, dime cuál es.
- Answer: World-Maker-Fantasy (Zeldris/World-Maker-Fantasy)
- Answered: 2026-11-27

## Q-6
- Refs: 0.1.0-5
- Status: answered
- Asked: 2026-11-27
- Question: La lista de maestros abiertos (gforge/teachers.py) decide qué ejemplos de Tarkor entran. ¿La confirmas? Propuesta: abiertos Llama 3.1+/Llama 4, DeepSeek-R1/V3 y gpt-oss; cerrados Claude, GPT, o1-o9 y Gemini (Gemini incluye todo lo de Tarkor con provider gemini:…); el resto (Qwen, Mistral, Gemma…) se rechaza hasta que alguien lo añada con su licencia. ¿O sigue otra lista ya decidida en galivelop-developer?
- Recommendation: a) Dejo la propuesta conservadora tal cual (Llama 3.1+/4, DeepSeek-R1/V3, gpt-oss abiertos; Claude, GPT, o1-o9 y Gemini cerrados; cualquier otro, rechazado) y tú me confirmas o añades familias. Si Tarkor genera sobre todo con gemini:…, esos ejemplos quedan fuera y conviene regenerarlos con un maestro abierto.
- Answer: a
- Answered: 2026-11-27

## Q-7
- Refs: 0.1.0-9
- Status: answered
- Asked: 2026-11-27
- Question: En read_dpo, ¿debe rechazarse también una narración vacía en el lado rejected? Hoy una sola pareja así hace fallar la lectura entera de live-dpo.jsonl.
- Recommendation: Pedir narración no vacía solo en SFT y en chosen; en rejected se acepta vacía (una salida vacía del narrador local es un negativo DPO válido), con un test por lado.
- Answer: ok
- Answered: 2026-11-27

## Q-8
- Refs: 0.1.0-12
- Status: answered
- Asked: 2026-11-28
- Question: Retro 0.1.0-12, P1: ¿test combinatorio del filtro de teléfonos (prefijo × separador × fecha ISO)?
- Recommendation: Aplicar: test combinatorio de prefijos × separadores de _SEP × fecha en tests/test_filters.py
- Answer: ok
- Answered: 2026-11-28

## Q-9
- Refs: 0.1.0-12
- Status: answered
- Asked: 2026-11-28
- Question: Retro 0.1.0-12, P2: ¿regla en REVIEW.md para excepciones a filtros de datos personales?
- Recommendation: Aplicar: una línea en REVIEW.md sobre buscar el falso negativo en excepciones a filtros de datos personales
- Answer: ok
- Answered: 2026-11-28

## Q-10
- Refs: 0.1.0-12
- Status: answered
- Asked: 2026-11-28
- Question: Retro 0.1.0-12, P3: ¿actualizas la copia local ../Galivelop-workflow a v0.9.1?
- Recommendation: Hazlo tú cuando puedas: git -C ../Galivelop-workflow fetch --tags && git -C ../Galivelop-workflow checkout v0.9.1
- Answer: ok
- Answered: 2026-11-28

## Q-11
- Refs: 0.1.0-12
- Status: answered
- Asked: 2026-11-28
- Question: ¿Confirmas la subida directa de 0.1.0-12 a main?
- Recommendation: Sí, subir directo a main tras aplicar lo aprobado, reviewed.sh y CI en verde
- Answer: ok
- Answered: 2026-11-28

## Q-12
- Refs: 0.2.0
- Status: answered
- Asked: 2026-11-29
- Question: ¿Abrimos 0.2.0 (línea base: gve.evidence/1 del narrador para el modelo actual y el candidato pequeño) aunque 0.1.0 siga sin cerrar? a) sí, ya; b) no, esperar a gart
- Recommendation: a) abrir 0.2.0 ya, con 0.1.0-2/3 aún bloqueadas por gart (0.2.0 mide el narrador con GVE y no necesita gart): lo primero, un subagente lee GVE y gmod y devuelve un resumen con rutas para detallar las tareas de 0.2.0
- Answer: a
- Answered: 2026-11-29

## Q-13
- Refs: 0.2.0
- Status: answered
- Asked: 2026-11-29
- Question: ¿Quito del roadmap el bloqueo «GVE 0.3, gmod» de 0.2.0?
- Recommendation: ok: actualizar en el roadmap el estado de 0.2.0 (GVE ya en v0.4.1 y gmod en v0.1.0: deja de estar bloqueado por ellos)
- Answer: ok
- Answered: 2026-11-29

## Q-14
- Refs: 0.2.0
- Status: answered
- Asked: 2026-11-29
- Question: ¿Qué cuenta como «gve.evidence/1 válida del narrador» en 0.2.0? a) evidence/1 de rag-eval --narrar (work + reserve) más la cobertura de gve narration; b) solo evidence/1 (recall/MRR)
- Recommendation: a: gve.evidence/1 de rag-eval --narrar con work y reserve, y la cobertura de entidades de gve narration como señal del narrador (es lo que el GVE ya mide)
- Answer: a
- Answered: 2026-11-29

## Q-15
- Refs: 0.2.0
- Status: answered
- Asked: 2026-11-29
- Question: ¿Cómo depende forge del GVE? a) CLI por subproceso (python3 -m gve); b) pip install desde git como extra opcional
- Recommendation: a: CLI por subproceso; forge sigue en 3.8 y el GVE pide 3.10 y no tiene LICENSE, así que no se puede vendorizar ni importar
- Answer: a
- Answered: 2026-11-29

## Q-16
- Refs: 0.2.0
- Status: answered
- Asked: 2026-11-29
- Question: ¿Qué candidato pequeño mide 0.2.0? a) qwen2.5-1.5b-instruct q4_k_m; b) qwen3.5-2b; c) qwen3.5-4b; d) los dos primeros
- Recommendation: a: qwen2.5-1.5b-instruct:gguf-q4_k_m (apache-2.0, el más probado de los pequeños del catálogo); qwen3.5-2b como segundo si el primero se queda corto
- Answer: a
- Answered: 2026-11-29

## Q-17
- Refs: 0.2.0-3
- Status: answered
- Asked: 2026-11-29
- Question: ¿Evidencia del modelo actual (tarkor-narrador-llama31)? a) reutilizar la de n5 del GVE (Tarkor 60cc6b6) y correr solo el candidato en ese commit; b) correr los dos de nuevo en el commit actual de Tarkor
- Recommendation: a: ya está validada en 0.2.0-1 (470 + 40 casos, cobertura 0,209 / 0,184); ahorra más de 2 h de Deck. El candidato se corre en el mismo commit 60cc6b6 con el mismo índice (sha256:69d1ae90…) para que la comparación valga
- Answer: a
- Answered: 2026-11-29

## Q-18
- Refs: 0.2.0-3
- Status: answered
- Asked: 2026-11-29
- Question: ¿Cómo se monta el candidato en Ollama (OLLAMA_MODEL_NARRADOR)? a) tarkor-narrador-qwen25 con el Modelfile.llama31 cambiando solo FROM; b) la etiqueta qwen2.5:1.5b-instruct-q4_K_M tal cual
- Recommendation: a: mismo Modelfile.llama31 (SYSTEM, num_ctx 8192) cambiando solo FROM a qwen2.5:1.5b-instruct-q4_K_M; con la etiqueta pelada se mediría el prompt y no el modelo
- Answer: a
- Answered: 2026-11-29

## Q-19
- Refs: 0.2.0-3
- Status: open
- Asked: 2026-12-10
- Question: ¿Cuándo relanzo la corrida del candidato (~110 min)? a) ya, aunque Portal-Galivelop esté pasando checks; b) cuando me digas que la Deck está libre
- Recommendation: b: en cuanto cierres la otra sesión; evita frenarla y falsear los tiempos

# Retro 2026-12-10 — README en inglés

**Estado:** aprobada por la persona (2026-12-10) y aplicada (P1, P2).

## Qué pasó

La persona pidió el inglés como idioma principal en GitHub. `README.md` pasa a inglés, el español a `README.es.md` y
`languages.public` a `en`. La sesión se salió de `forge`: repasó todos los repos y envió diez solicitudes por `gvsd`,
retiradas a petición de la persona. Revisión de código en la sesión (4 líneas de código, trivial): sin hallazgos.

La rama sale de `main` para no arrastrar el código de 0.2.0-1/2 de `claude/gart-adelanto`, que no tiene revisión de
bloque.

## Gasto (`gw-opt-tokens`)

30 llamadas, contexto medio 79 k, sin compactar: no hay cambio que proponer.

## Candidatos

- **P1 (proyecto):** activar `gvsd.enabled` en `.claude/gw.json`. El aviso de que gart v0.1.0 ya está publicado
  (`A-tktk8t`, desbloquea 0.1.0-2/3) estaba en la bandeja y la bitácora seguía diciendo «bloqueadas por gart».
- **P2 (proyecto):** apuntar en `docs/records/pending.md` la revisión de bloque de 0.2.0-1/2 antes de subir
  `claude/gart-adelanto` a `main`.

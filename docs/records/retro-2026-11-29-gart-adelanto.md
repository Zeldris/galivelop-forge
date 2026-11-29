# Retro — `claude/gart-adelanto` (0.1.0-2/3 adelantadas), 2026-11-29

**Estado:** aprobada por la persona (2026-11-29, «1. ok, 2. ok, 3. ok, 4. ok»); P1 aplicada; P2 y P3 apuntadas para el flujo; barrido decidido: sin tarea nueva.

## Medida (gw-opt-tokens, desde 505926b)

Sesión principal: 39 llamadas, contexto medio 73 k (techo 95 k, sin compactar), 2,86 M de entrada (29 % arranque
fijo). Subagentes: worker sonnet 19 llamadas y Explore sonnet 7, 1,03 M. Total 3,89 M. Curva sana; el desperdicio
visible son relecturas: `docs/handoff.md` 7 veces (53 k arrastrados), `docs/records/aviso-gart.md` 5 (32 k).

## Propuestas

- **P1 (tokens, proyecto):** en `.claude/gw/gw-opt-tokens.md`, «Costes conocidos»: la bitácora se lee una vez por
  sesión; un campo suelto, con `recover.py --state` o `grep -n`, y `aviso-gart.md` igual. Ahorro estimado ~80 k
  arrastrados por sesión parecida. Riesgo: ninguno (es una nota).
- **P2 (flujo):** la lista local de nombres privados (`privateCheck.requireNames: protected`) solo se descubrió al
  subir a `main`, con `reviewed.sh` ya hecho. `doctor.py` y el gancho de inicio deberían avisar de que falta en cuanto
  la rama tenga trabajo para `main`, no en el `pre-push`. Riesgo: ninguno.
- **P3 (flujo):** al crear la lista, el nombre del autor entró como privado y `private-check.py --all` lo cazó porque
  está en `LICENSE` a propósito (copyright). Un `private-check.py --init-local` que proponga candidatos y descarte los
  que ya están publicados en archivos con seguimiento evitaría el paso en falso. Riesgo: bajo; la comprobación
  `--all` sigue siendo la red.
- **Barrido:** los 8 leves de la revisión del bloque tocan `tests/vendorcheck.py` y el esquema, y ya están atados a
  traer gart a `vendor/`: sin tarea nueva.

Lo que funcionó: salir a una rama propia al ver otra sesión subiendo a `claude/siguiente-ftxnzk`, y el `pre-push`
que pasó el check entero antes de mover `main`.

## For Galivelop-workflow

- P2: avisar de la lista local que falta (`requireNames`) en `doctor.py` y al inicio de sesión, antes de la fase 3.
- P3: `private-check.py --init-local`, que proponga nombres y descarte los que ya son públicos en el repo.

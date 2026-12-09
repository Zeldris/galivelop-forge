# Pendiente

Lo que queda abierto; la bitácora solo apunta aquí. Se añade y se quita en este archivo.

## Pendiente

- **Para un agente en local (la persona, 2026-12-09), release en inglés:** la sesión en la nube no puede editar releases
  (403). Desde local, con `gh` autenticado: título `gforge 0.1.0 (partial): data layer, not yet validated with gart` y
  notas desde `docs/records/release-0.1.0.en.md` (desde `## What's in`):
  `gh release edit v0.1.0-pre.1 -R Zeldris/galivelop-forge --title "<título>" --notes-file <(sed -n "/^## What's in/,\$p" docs/records/release-0.1.0.en.md)`.
  Comprobar en la web que se ve en inglés y quitar esta entrada.
- **Flujo (Galivelop-workflow), revisión 0.0.1-5, medio:** el matcher de `review-before-main.sh` en
  `.claude/settings.json` solo casa con `mcp__github__…`; un servidor con otro prefijo se salta la marca. Arreglar en
  el repo del flujo y reinstalar.
- **Flujo, W5 (nota para el repo del flujo), leve:** correr el check en Python 3.8 de verdad: `ubuntu-latest` (26.04) ya no trae 3.8 en `setup-python` (probado 2026-11-27, CI rojo); hace falta un runner `ubuntu-22.04`/`24.04` fijo o un contenedor. Hoy solo `tests/test_py38_syntax.py` lo aproxima.
  `check.yml` es del flujo (`apply.py`, v0.9.1) y sin `pyproject.toml`/`requirements*.txt` `setup-python` se salta, así que
  `ciPython` no basta: pedir al flujo un `ciRunner` o un job en contenedor con 3.8. No se edita `check.yml` aquí.
- **Leve:** registrar `docs/roadmap.md` en `plan`/`roadmapFiles` de `.claude/gw.json` cuando se compruebe que su
  formato casa con lo que espera el flujo.
- **0.1.0-6, observación:** `_seed` trata igual `1` y `"1"`; un kill duro puede dejar un `.build-*` huérfano (no se puede cubrir).
- **0.1.0-2/3, revisión de bloque 2026-11-29, leves** (borradores adelantados; cerrar al traer gart a `vendor/`):
  - `tests/vendorcheck.py:51`: `"__pycache__/" not in "/" + rel` también descarta `x__pycache__/…`; usar `"/__pycache__/"`.
  - `tests/vendorcheck.py:49`: `os.walk` no entra en enlaces a carpeta y no los da por «extra».
  - `tests/vendorcheck.py:70`: el `open()` de la huella lanza `OSError` suelto en vez de `VendorError` con el archivo.
  - `gforge/schemas/gforge.dataset.0.json:35`: acepta `seed`/`ids` vacíos, `fractions` = 1 y cualquier `licence.url`;
    `minLength: 1` y que `verify` compruebe rango y url, o corregir el `$comment`.
  - `gforge/schemas/gforge.dataset.0.json:19`: enums de spdx y condiciones y `$defs/name.pattern` copiados a mano de
    `gforge/datasets.py` (`LICENCES`, `BY/NC/SA`, `_NAME`) sin test que los iguale.
  - `tests/test_dataset_schema.py:73`: solo compara claves de primer nivel; lo anidado solo lo mira `Conformance`, que
    hoy se salta. Al cerrar 0.1.0-2, que los tests de vendor fallen en vez de saltarse si falta la copia.
  - `tests/test_dataset_schema.py:17`: palabras clave copiadas de `gart.schema` (`ANNOTATIONS`/`VALIDATING`); importar
    las de `vendor/` cuando exista, o apuntar el commit de gart de donde salen.
  - `tests/test_dataset_schema.py:86`: si `gart` ya está en `sys.modules` (instalado), la conformidad se mide contra
    otra copia; comprobar `gart_schema.__file__` o cargar por ruta.

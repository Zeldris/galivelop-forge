# Aviso para gart (galivelop-artifacts)

**De:** galivelop-forge (`gforge`) · **Fecha:** 2026-11-27, revisado 2026-12-02 · **Estado:** pendiente de llevar a gart · **Tarea:** 0.1.0-2

Desde forge no se modifica gart: este aviso lo lleva la persona o una sesión que trabaje en gart. Se escribió tras leer
gart en `main` 2eca8da (solo documentación y flujo, sin código).

## Lo que forge pide

1. **Alta del espacio `gforge`**, con forge como dueño único (la regla «solo su dueño publica en él»). KindIds
   previstos, todos provisionales (`/0`): `gforge.dataset/0`, `gforge.recipe/0`, `gforge.training/0`,
   `gforge.card/0` (`docs/ddd.md` de forge, §4). Hoy gart no tiene registro de espacios ni procedimiento de alta
   (su ADR 0004: «no hay registro central»), así que habría que decidir dónde queda apuntado.
2. **Una primera versión del validador que se pueda vendorizar**: el paquete `gart` con `KindId`, `validate` y
   `ValidationError`, que describe su DDD (§5-§6), y su número de versión declarado en algún sitio (hoy no hay ninguno).
3. **Concretar el ADR 0002** (copia vendorizada con versión y test de huella sha256), que no dice qué se copia ni
   qué se hashea. Propuesta de forge, para que gart la acepte o la cambie:
   - gart publica cada versión con una etiqueta `vX.Y.Z` y, en ella, un `SHA256SUMS` (formato de `sha256sum`) con una
     línea por cada archivo del paquete `gart/`.
   - El consumidor copia el paquete tal cual en `vendor/gart/`, con `VERSION` (versión y commit de origen) y el
     `SHA256SUMS` de esa etiqueta.
   - El test del consumidor rehace el sha256 de cada archivo de `vendor/gart/` y lo compara con `SHA256SUMS`;
     falla si un archivo cambió, falta o sobra, y nombra el archivo.
   - Actualizar la copia es cambiar los tres juntos (paquete, `VERSION`, `SHA256SUMS`) en un solo commit.
4. **Licencia:** gart no tiene archivo `LICENSE` (su ADR 0006 dice «la misma licencia que los demás repos
   Galivelop», sin fijarla). Sin licencia escrita, forge no puede vendorizar la copia ni declararla en `THIRD-PARTY.md`.
5. **Versión de Python:** el DDD de gart dice «Python ≥ 3.10»; el núcleo de forge promete 3.8+ (`pyproject.toml`).
   O el validador evita lo que exige 3.10 (`match`, `X | Y` en anotaciones evaluadas…), o forge sube su mínimo a
   3.10; forge prefiere lo primero. Hay que decidirlo antes de vendorizar.

## Revisión del 2026-11-29 (gart en `main` 7d26869)

gart ya tiene código (PR #1: `KindId`, `validate`/`check_schema`, `canon`), pero sigue sin lo que forge necesita para
vendorizar:

- Punto 1 (alta de `gforge`): sin atender. Falta `gart/namespaces.json` (ADR 0011 de gart, hito gart-H11).
- Punto 2 (versión vendorizable): a medias. El paquete existe; no hay número de versión (ni `VERSION`, ni
  `__version__`, ni `pyproject.toml`) ni ninguna etiqueta.
- Punto 3 (ADR 0002): gart decidió otro formato en sus ADR 0012 y 0014: Semver y un `VENDOR.json` (`gart.vendor/0`)
  que genera `gart vendor`, con el sha256 de cada archivo copiado. **forge lo acepta en lugar de su `SHA256SUMS`.** El
  kit `gart vendor` aún no existe (gart-H11).
- Punto 4 (licencia): sin atender. Sigue sin `LICENSE` en la raíz.
- Punto 5 (Python): sin decisión escrita; el DDD de gart sigue en ≥ 3.10. **forge necesita 3.8.** El código actual
  usa `from __future__ import annotations` y no tiene `match` ni `removeprefix`, así que hoy parece compatible, pero
  nadie lo ha probado. Lo que forge pide es que gart lo asuma como garantía y lo compruebe en su check.

## Revisión del 2026-12-02 (gart en `main` 760ffbc)

Lo que ya está: `gart/namespaces.json` con el espacio `gforge` dado de alta (punto 1); `__version__ = "0.1.0"`
(punto 2); el kit `gart vendor` con `gart/vendor.py`, el esquema `gart.vendor/0` y la plantilla de test (punto 3);
`release.yml` y `scripts/release_check.py`. Lo que falta para que forge vendorice:

1. **Etiqueta `v0.1.0`** y `docs/releases/0.1.0.vendor.json` (el CHANGELOG dice «sin publicar»; los pone la persona).
2. **`LICENSE`** en la raíz (punto 4, sin atender).
3. **El campo `repo` del espacio `gforge`** dice `gforge`; el repo se llama `galivelop-forge`. Corregirlo o confirmar
   que `gforge` es el nombre definitivo (Q-51 de gart: faltan por apuntar los repos de gve, gmod, grun, gforge y gworld).
4. **Python 3.8** (punto 5): sin `pyproject.toml` ni prueba de 3.8 en el check de gart (no aparece «3.8» en
   `tests/` ni `.github/`). Sigue pendiente que gart lo asuma y lo compruebe.

## Qué hace forge mientras

Las tareas 0.1.0-2 (vendorizar) y 0.1.0-3 (esquema `gforge.dataset/0` validado en gart) quedan bloqueadas; forge
sigue con 0.1.0-4 a 0.1.0-7, que no dependen de gart (respuestas a Q-1..Q-3, `docs/questions.md`).
Desde el 2026-11-29, forge adelanta lo que no necesita la copia: el test de huella con el formato `gart.vendor/0`, la
compatibilidad de gart con Python 3.8 y un borrador del esquema `gforge.dataset/0`. No se vendoriza nada hasta que
gart tenga etiqueta y licencia.

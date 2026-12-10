# gw-update — notas del proyecto

Las lee la skill `gw-update` antes de actualizar; son del proyecto.

- La lectura de solo lectura (tabla de `AGENTS.md.gw-new`, diffs de plantillas, `--dry-run` largo) se reparte a un
  `gw-worker` con el encargo «solo lectura», no a `general-purpose` (arranque ~31 k frente a ~76 k).
- Del CHANGELOG del flujo se imprime solo `### ES`, con `python3 .claude/gw/scripts/changelog.py --from <X> --to <Y> --lang es
  --file <flujo>/CHANGELOG.md`, no con `sed` (que trae las dos secciones).
- `AGENTS.md` se fusiona conservando el punto de identidad del commit, la frase «y no se sigue con nada más» y la sección
  «Reglas del proyecto».

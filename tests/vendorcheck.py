"""Comprobador de huella de una copia vendorizada (formato `gart.vendor/0`, ADR 0012 y 0014 de gart).

Vive en `tests/` y no en `gforge/`: solo lo usan los tests, no es parte del producto, y gart traerá su propia
plantilla de test con `gart vendor` (entonces este módulo se sustituye o se retira).

Supuesto, a confirmar cuando gart publique el kit: `VENDOR.json` es un objeto con `"schema": "gart.vendor/0"` y
`"files"`, un objeto `{ruta relativa con "/": sha256 en hex}`. Los demás campos (origen, versión) no se comprueban.
Sin red y solo con la stdlib.
"""
import hashlib
import json
import os
import re

VENDOR_FILE = "VENDOR.json"
SCHEMA = "gart.vendor/0"
_SHA256 = re.compile(r"^[0-9a-f]{64}$")


class VendorError(Exception):
    """La copia no coincide con su `VENDOR.json`, o este está mal formado; el mensaje nombra el archivo."""


def _listed(directory):
    path = os.path.join(directory, VENDOR_FILE)
    try:
        with open(path, encoding="utf-8") as handle:
            data = json.load(handle)
    except OSError as error:
        raise VendorError("{}: cannot read: {}".format(VENDOR_FILE, error))
    except ValueError as error:
        raise VendorError("{}: malformed (not JSON): {}".format(VENDOR_FILE, error))
    if not isinstance(data, dict):
        raise VendorError("{}: malformed: must be an object".format(VENDOR_FILE))
    if data.get("schema") != SCHEMA:
        raise VendorError("{}: malformed: schema must be {!r}, got {!r}".format(VENDOR_FILE, SCHEMA, data.get("schema")))
    files = data.get("files")
    if not isinstance(files, dict) or not files:
        raise VendorError("{}: malformed: files must be a non-empty object".format(VENDOR_FILE))
    for name, digest in files.items():
        if not isinstance(digest, str) or not _SHA256.match(digest):
            raise VendorError("{}: malformed: files[{!r}] is not a lowercase sha256 hex".format(VENDOR_FILE, name))
    return files


def _present(directory):
    found = set()
    for base, _dirs, names in os.walk(directory):
        for name in names:
            rel = os.path.relpath(os.path.join(base, name), directory).replace(os.sep, "/")
            if rel != VENDOR_FILE and "__pycache__/" not in "/" + rel:
                found.add(rel)
    return found


def check(directory):
    """Rehace el sha256 de cada archivo de `directory` y lo compara con `VENDOR.json`.

    Lanza `VendorError` nombrando el archivo que cambió, falta o sobra (el primero por orden alfabético de cada
    clase), o si `VENDOR.json` está mal formado. No devuelve nada si todo casa.
    """
    files = _listed(directory)
    present = _present(directory)
    for name in sorted(files):
        if name not in present:
            raise VendorError("{}: missing from the copy (listed in {})".format(name, VENDOR_FILE))
    for name in sorted(present - set(files)):
        raise VendorError("{}: extra file, not listed in {}".format(name, VENDOR_FILE))
    for name in sorted(files):
        with open(os.path.join(directory, *name.split("/")), "rb") as handle:
            actual = hashlib.sha256(handle.read()).hexdigest()
        if actual != files[name]:
            raise VendorError("{}: changed (sha256 {} != {} in {})".format(name, actual, files[name], VENDOR_FILE))

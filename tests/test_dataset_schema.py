"""0.1.0-3 (borrador): el esquema gforge.dataset/0 usa solo lo que gart soporta y describe el manifiesto de `build`."""
import json
import os
import sys
import tempfile
import unittest

from gforge import datasets
from gforge.sources.tarkor import SftExample

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCHEMA_PATH = os.path.join(ROOT, "gforge", "schemas", "gforge.dataset.0.json")
VENDOR = os.path.join(ROOT, "vendor")

# Palabras clave de gart/schema.py en origin/main (ANNOTATIONS y VALIDATING); `allOf`, `if/then/else`,
# `maxProperties` y `dependentRequired` quedan fuera a propósito.
ANNOTATIONS = {"$schema", "$id", "title", "description", "default", "examples", "$comment"}
VALIDATING = {"type", "properties", "required", "additionalProperties", "propertyNames", "minProperties", "items",
              "minItems", "maxItems", "enum", "const", "pattern", "minLength", "maxLength", "minimum", "maximum",
              "$ref", "$defs"}
# Dentro de `properties` y `$defs` las claves son nombres de campo, no palabras clave.
NAMED = ("properties", "$defs")


def load():
    with open(SCHEMA_PATH, encoding="utf-8") as handle:
        return json.load(handle)


def keywords(node, path="#"):
    """(ruta, palabra clave) de cada clave de esquema; recorre los subesquemas, no los valores de enum/const."""
    if not isinstance(node, dict):
        return
    for key, value in node.items():
        yield path, key
        if key in NAMED and isinstance(value, dict):
            for name, sub in value.items():
                for found in keywords(sub, "{}/{}/{}".format(path, key, name)):
                    yield found
        elif key in ("items", "additionalProperties", "propertyNames"):
            for found in keywords(value, "{}/{}".format(path, key)):
                yield found


def real_manifest():
    """El manifest.json que escribe `build` de verdad, con un ejemplo rechazado para recorrer `rejected`."""
    def example(id_, text):
        return SftExample(id_, "cat", "groq:llama-3.3-70b-versatile", [
            {"role": "system", "content": "s"}, {"role": "user", "content": text},
            {"role": "assistant", "content": json.dumps({"narration": "ok"})}])
    examples = [example("ex-{}".format(i), "hola") for i in range(40)] + [example("ex-mail", "x@example.org")]
    with tempfile.TemporaryDirectory() as root:
        path = datasets.build(root, "tarkor.narrator", "0.1.0", examples, source="tarkor", source_commit="abc",
                              date="2026-11-27", seed="s")
        return datasets.read_manifest(path)


class SchemaDraft(unittest.TestCase):
    def test_is_valid_json_with_the_right_kind(self):
        schema = load()
        self.assertEqual(schema["properties"]["schema"], {"const": datasets.SCHEMA})

    def test_only_keywords_gart_supports(self):
        allowed = ANNOTATIONS | VALIDATING
        for path, key in keywords(load()):
            self.assertIn(key, allowed, "{}: keyword {!r} is not supported by gart".format(path, key))

    def test_guard_catches_an_unsupported_keyword(self):
        found = [key for _path, key in keywords({"properties": {"a": {"allOf": []}}})]
        self.assertIn("allOf", found)
        self.assertNotIn("allOf", ANNOTATIONS | VALIDATING)

    def test_every_manifest_field_is_described(self):
        manifest = real_manifest()
        schema = load()
        self.assertEqual(set(manifest), set(schema["properties"]))
        self.assertEqual(set(manifest), set(schema["required"]))


@unittest.skipUnless(os.path.isdir(os.path.join(VENDOR, "gart")),
                     "no hay copia en vendor/gart/ (0.1.0-2 espera a la etiqueta, la LICENSE y el kit de gart)")
class Conformance(unittest.TestCase):
    def test_real_manifest_conforms(self):
        sys.path.insert(0, VENDOR)
        try:
            from gart import schema as gart_schema
        finally:
            sys.path.remove(VENDOR)
        schema = load()
        manifest = real_manifest()
        self.assertTrue(manifest["rejected"], "the fixture must exercise `rejected`")
        self.assertEqual(gart_schema.validate(manifest, schema), [])


if __name__ == "__main__":
    unittest.main()

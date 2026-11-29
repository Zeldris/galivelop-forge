"""0.1.0-2: la copia vendorizada de gart coincide con su `VENDOR.json` (huella sha256, sin red)."""
import hashlib
import json
import os
import tempfile
import unittest

import vendorcheck
from vendorcheck import VendorError

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COPY = os.path.join(ROOT, "vendor", "gart")


def sha(data):
    return hashlib.sha256(data).hexdigest()


class Fixture(unittest.TestCase):
    FILES = {"__init__.py": b"x = 1\n", "sub/mod.py": b"y = 2\n"}

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = tmp.name
        for name, data in self.FILES.items():
            self.write(name, data)
        self.manifest({n: sha(d) for n, d in self.FILES.items()})

    def write(self, name, data):
        path = os.path.join(self.dir, *name.split("/"))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "wb") as handle:
            handle.write(data)

    def manifest(self, files, **extra):
        data = dict({"schema": "gart.vendor/0", "files": files}, **extra)
        self.raw(json.dumps(data))

    def raw(self, text):
        with open(os.path.join(self.dir, "VENDOR.json"), "w", encoding="utf-8") as handle:
            handle.write(text)

    def fails(self, *fragments):
        with self.assertRaises(VendorError) as caught:
            vendorcheck.check(self.dir)
        for fragment in fragments:
            self.assertIn(fragment, str(caught.exception))


class CheckTests(Fixture):
    def test_matching_copy_passes(self):
        vendorcheck.check(self.dir)

    def test_changed_file_is_named(self):
        self.write("sub/mod.py", b"y = 3\n")
        self.fails("sub/mod.py", "changed")

    def test_missing_file_is_named(self):
        os.remove(os.path.join(self.dir, "__init__.py"))
        self.fails("__init__.py", "missing")

    def test_extra_file_is_named(self):
        self.write("sub/extra.py", b"z = 0\n")
        self.fails("sub/extra.py", "extra")

    def test_pycache_is_ignored(self):
        self.write("__pycache__/mod.cpython-38.pyc", b"\x00")
        vendorcheck.check(self.dir)

    def test_missing_vendor_json(self):
        os.remove(os.path.join(self.dir, "VENDOR.json"))
        self.fails("VENDOR.json", "cannot read")

    def test_vendor_json_not_json(self):
        self.raw("{not json")
        self.fails("VENDOR.json", "not JSON")

    def test_vendor_json_not_an_object(self):
        self.raw("[]")
        self.fails("VENDOR.json", "must be an object")

    def test_wrong_schema(self):
        self.raw(json.dumps({"schema": "gart.vendor/9", "files": {"a": sha(b"")}}))
        self.fails("VENDOR.json", "schema must be")

    def test_empty_files(self):
        self.manifest({})
        self.fails("VENDOR.json", "non-empty")

    def test_bad_digest(self):
        self.manifest({"__init__.py": "ABC"})
        self.fails("VENDOR.json", "__init__.py", "sha256")


@unittest.skipUnless(os.path.isdir(COPY), "no hay copia en vendor/gart/ (0.1.0-2 espera a la etiqueta, la LICENSE y el kit de gart)")
class RealCopy(unittest.TestCase):
    def test_vendor_gart_matches_its_vendor_json(self):
        vendorcheck.check(COPY)


if __name__ == "__main__":
    unittest.main()

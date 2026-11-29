"""A fake ``gmod`` package for the bridge tests, written to a temp dir."""
import tempfile
from pathlib import Path

INIT = '''
import os

class CatalogError(ValueError):
    def __init__(self, problems):
        super().__init__("catalog.invalid")
        self.problems = problems

class _Obj:
    def __init__(self, d):
        self.d = d
    def to_dict(self):
        return self.d

def detect_hardware():
    return _Obj({"schema": "gmod.machine/0", "cpu": "x", "ramMiB": 16000, "gpus": [], "computeApis": [], "os": "linux"})

def load_catalog(path):
    if os.environ.get("FAKE_BAD_CATALOG"):
        raise CatalogError(["models.json: broken"])
    return path

def recommend(task, machine, catalog, license_use=None):
    if os.environ.get("FAKE_NONJSON"):
        print("not json"); raise SystemExit(0)
    if machine == "nowhere":
        raise ValueError("recommend.unknown_machine", machine)
    out = [{"model": "llama3.1-8b-instruct", "variant": "llama3.1-8b-instruct:gguf-q4_k_m", "license": "llama3.1",
            "fit": {"verdict": "tight"}, "seen": [task, machine if isinstance(machine, str) else "dict", license_use]}]
    if not os.environ.get("FAKE_NO_QWEN"):
        out.append({"model": "qwen2.5-1.5b-instruct", "variant": "qwen2.5-1.5b-instruct:gguf-q4_k_m",
                    "license": "apache-2.0", "fit": {"verdict": "fits"}})
    return [_Obj(d) for d in out]
'''


def write_fake(tmp: Path) -> Path:
    root = tmp / "fakegmod"
    (root / "gmod").mkdir(parents=True)
    (root / "gmod" / "__init__.py").write_text(INIT)
    return root

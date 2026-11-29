"""MachinePort over galivelop-models (gmod), in a subprocess.

gmod is never imported (same reason as GVE, decision Q-15): the core is stdlib-only Python 3.8 and gmod needs
Python >= 3.10. gmod has no CLI, so a small bridge script runs with ``-c``, imports gmod, does one operation and
prints one JSON object. Errors come out as ``{"error": code, "detail": ...}`` with a non-zero exit.
Every failure is closed: no partial result is returned (invariant 10).
"""
from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path
from typing import Any, Dict, List, NamedTuple, Optional, Sequence, Union

from gforge.ports import MachinePort, PortUnavailable

GMOD_TAG = "v0.1.0"
GMOD_REMEDY = (
    "install it with Python >= 3.10: pip install "
    "'git+https://github.com/Zeldris/galivelop-models@{tag}', pass its catalog/ dir from a checkout of "
    "that tag, or pass the command of a Python >= 3.10 that has it as GmodMachinePort(command=[...])"
).format(tag=GMOD_TAG)

BRIDGE = r'''
import json, sys

def out(obj, code=0):
    sys.stdout.write(json.dumps(obj))
    sys.exit(code)

try:
    import gmod
except ImportError as exc:
    out({"error": "gmod.import", "detail": str(exc)}, 3)
op = sys.argv[1]
arg = json.loads(sys.argv[2])
try:
    if op == "machine":
        out(gmod.detect_hardware().to_dict())
    elif op == "recommend":
        machine = arg.get("machine")
        if machine is None:
            machine = gmod.detect_hardware().to_dict()
        catalog = gmod.load_catalog(arg["catalog"])
        recs = gmod.recommend(arg["task"], machine, catalog, license_use=arg.get("license_use"))
        out({"recommendations": [r.to_dict() for r in recs]})
    else:
        out({"error": "bridge.unknown_op", "detail": op}, 2)
except ValueError as exc:
    code = exc.args[0] if exc.args and isinstance(exc.args[0], str) else type(exc).__name__
    detail = getattr(exc, "problems", None)
    out({"error": code, "detail": detail if detail is not None else [str(a) for a in exc.args[1:]]}, 1)
'''


class GmodError(RuntimeError):
    """gmod ran but failed, or its output is not what the port needs."""


class BaseModelQuery(NamedTuple):
    """What to ask gmod: base models for a task on a machine (catalog id, machine dict, or None = detect)."""

    task: str = "text"
    machine: Union[str, Dict[str, Any], None] = None
    license_use: Optional[str] = "derivatives"


class GmodMachinePort(MachinePort):
    def __init__(
        self,
        catalog: Union[str, Path],
        command: Optional[Sequence[str]] = None,
        env: Optional[Dict[str, str]] = None,
    ) -> None:
        self.catalog = str(catalog)
        self.command = list(command) if command is not None else ["python3"]
        self.env = env

    def machine(self) -> Dict[str, Any]:
        data = self._bridge("machine", {})
        if "error" in data:
            raise GmodError("gmod machine failed: {}".format(self._why(data)))
        return data

    def base_models(self, target: BaseModelQuery) -> List[Dict[str, Any]]:
        if not Path(self.catalog).is_dir():
            raise GmodError("gmod catalog directory not found: {}".format(self.catalog))
        data = self._bridge("recommend", {
            "catalog": self.catalog, "task": target.task,
            "machine": target.machine, "license_use": target.license_use,
        })
        recs = data.get("recommendations")
        if not isinstance(recs, list) or not all(isinstance(r, dict) for r in recs):
            raise GmodError("gmod recommend printed no list of recommendations")
        return recs

    def register(self, model: Any) -> Any:
        raise PortUnavailable(
            "MachinePort", "a register operation in galivelop-models (gmod {} has none)".format(GMOD_TAG),
            "register the model in gmod's catalog by hand until gmod provides it",
        )

    # -- internals

    @staticmethod
    def _why(data: Dict[str, Any]) -> str:
        return "{} {}".format(data.get("error"), json.dumps(data.get("detail"))).strip()

    def _bridge(self, op: str, arg: Dict[str, Any]) -> Dict[str, Any]:
        env = None
        if self.env is not None:
            env = dict(os.environ)
            env.update(self.env)
        unavailable = PortUnavailable("MachinePort", "galivelop-models (gmod)", GMOD_REMEDY)
        try:
            proc = subprocess.run(
                self.command + ["-c", BRIDGE, op, json.dumps(arg)], stdout=subprocess.PIPE,
                stderr=subprocess.PIPE, universal_newlines=True, env=env,
            )
        except OSError as exc:
            raise unavailable from exc
        if proc.returncode != 0 and "No module named" in proc.stderr and "gmod" in proc.stderr:
            raise unavailable
        try:
            data = json.loads(proc.stdout)
        except ValueError as exc:
            raise GmodError("gmod {} failed (exit {}), printed no JSON: {!r} {}".format(
                op, proc.returncode, proc.stdout[:200], proc.stderr.strip()[:300])) from exc
        if not isinstance(data, dict):
            raise GmodError("gmod {} printed JSON that is not an object".format(op))
        if data.get("error") == "gmod.import":
            raise unavailable
        if proc.returncode != 0:
            if "error" in data:
                raise GmodError("gmod {} failed: {}".format(op, self._why(data)))
            raise GmodError("gmod {} failed (exit {}): {}".format(op, proc.returncode, proc.stderr.strip()))
        if op == "recommend" and "error" in data:
            raise GmodError("gmod {} failed: {}".format(op, self._why(data)))
        return data

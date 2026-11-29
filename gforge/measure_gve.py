"""MeasurePort over the GVE (galivelop-evaluator) command line, in a subprocess.

GVE is never imported (decision Q-15): the core is stdlib-only Python 3.8 and GVE needs Python >= 3.10.
GVE does not run models; it turns ``rag-eval --json`` output (with ``--narrar``) into a ``gve.evidence/1`` record.
Every failure is closed: no partial result is returned (invariant 10).
"""
from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path
from typing import Any, Dict, List, NamedTuple, Optional, Sequence, Union

from gforge.ports import MeasurePort, PortUnavailable

GVE_TAG = "v0.4.1"
GVE_REMEDY = (
    "install it with Python >= 3.10: pip install "
    "'git+https://github.com/Zeldris/galivelop-evaluator@{}' (GVE has no PyPI release), or pass "
    "the command of a Python >= 3.10 that has it as GveMeasurePort(command=[...])".format(GVE_TAG)
)
_BATCHES = ("work", "reserve")


class GveError(RuntimeError):
    """GVE ran but failed, or its output is not what narrator evidence needs."""


class RagEvalRun(NamedTuple):
    """Provisional: the model measured is one Tarkor ``rag-eval --json --narrar`` run in two batches."""

    model: str
    work: Union[str, Path]
    reserve: Union[str, Path, None]
    commit: Optional[str] = None
    lore: Union[str, Path, None] = None
    """Directory with the lore sources; real GVE refuses the record as evidence without its hash."""
    index_hash: Optional[str] = None


class GveMeasurement(NamedTuple):
    """What GVE wrote and said about one run."""

    record_path: str
    record: Dict[str, Any]
    coverage: Dict[str, Any]


class GveMeasurePort(MeasurePort):
    def __init__(
        self,
        project: str,
        out_dir: Union[str, Path],
        command: Optional[Sequence[str]] = None,
        env: Optional[Dict[str, str]] = None,
    ) -> None:
        self.command = list(command) if command is not None else ["python3", "-m", "gve"]
        self.project = project
        self.out_dir = str(out_dir)
        self.env = env

    def baseline(self, target: Any, model: RagEvalRun) -> GveMeasurement:
        return self._run(model)

    def measure(self, target: Any, model: RagEvalRun) -> GveMeasurement:
        return self._run(model)

    # -- internals

    def _gve(self, args: List[str]) -> "subprocess.CompletedProcess[str]":
        env = None
        if self.env is not None:
            env = dict(os.environ)
            env.update(self.env)
        try:
            proc = subprocess.run(
                self.command + args, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                universal_newlines=True, env=env,
            )
        except OSError as exc:
            raise PortUnavailable("MeasurePort", "galivelop-evaluator (GVE)", GVE_REMEDY) from exc
        if proc.returncode != 0 and "No module named gve" in proc.stderr:
            raise PortUnavailable("MeasurePort", "galivelop-evaluator (GVE)", GVE_REMEDY)
        return proc

    def _ok(self, step: str, args: List[str]) -> Dict[str, Any]:
        proc = self._gve(args)
        if proc.returncode != 0:
            raise GveError("gve {} failed (exit {}): {}".format(step, proc.returncode, proc.stderr.strip()))
        try:
            data = json.loads(proc.stdout)
        except ValueError as exc:
            raise GveError("gve {} printed no JSON: {!r}".format(step, proc.stdout[:200])) from exc
        if not isinstance(data, dict):
            raise GveError("gve {} printed JSON that is not an object".format(step))
        return data

    def _run(self, run: RagEvalRun) -> GveMeasurement:
        if not run.reserve:
            raise GveError("narrator evidence needs both batches: the reserve batch is missing for " + run.model)
        for name, path in (("work", run.work), ("reserve", run.reserve)):
            if not Path(path).is_file():
                raise GveError("{} batch file not found: {}".format(name, path))
        args = ["record", "--work", str(run.work), "--reserve", str(run.reserve),
                "--project", self.project, "--out-dir", self.out_dir, "--json"]
        if run.commit:
            args += ["--commit", run.commit]
        if run.lore:
            args += ["--lore", str(run.lore)]
        if run.index_hash:
            args += ["--index-hash", run.index_hash]
        made = self._ok("record", args)
        path = made.get("path")
        if not path:
            raise GveError("gve record wrote no record file")
        if made.get("valid") is not True:
            raise GveError("gve record is not valid as evidence: {}".format("; ".join(made.get("reasons") or [])))
        checked = self._ok("validate", ["validate", path, "--json"])
        if checked.get("ok") is not True:
            raise GveError("gve validate rejected {}: {}".format(path, json.dumps(checked.get("records"))))
        coverage = self._ok("narration", ["narration", path, "--json"])
        missing = [b for b in _BATCHES if b not in (coverage.get("batches") or {})]
        if missing:
            raise GveError("narration coverage lacks batch(es) {}: narrator evidence needs work and reserve".format(missing))
        with open(path, encoding="utf-8") as fh:
            record = json.load(fh)
        return GveMeasurement(path, record, coverage)

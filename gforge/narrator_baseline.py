"""Baseline of the narrator: the model Tarkor runs today against a small candidate, on one machine.

Both are gmod variant ids. Tarkor names the current model by its own name; the mapping to gmod is fixed here.
"""
from __future__ import annotations

from typing import Any, Dict, NamedTuple, Optional

from gforge.machine_gmod import BaseModelQuery
from gforge.ports import MachinePort

NARRATOR_MODELS = {"tarkor-narrador-llama31": "llama3.1-8b-instruct:gguf-q4_k_m"}
NARRATOR_CANDIDATE = "qwen2.5-1.5b-instruct:gguf-q4_k_m"  # Q-16


class BaselineError(RuntimeError):
    """The baseline cannot be established; nothing partial is returned."""


class Baseline(NamedTuple):
    target: str
    current: str
    candidate: str
    machine: Any
    fits: Dict[str, Dict[str, Any]]


def narrator_baseline(
    machine_port: MachinePort,
    machine: Any = None,
    current: str = "tarkor-narrador-llama31",
    candidate: str = NARRATOR_CANDIDATE,
) -> Baseline:
    if current not in NARRATOR_MODELS:
        raise ValueError("unknown narrator model {!r}; known: {}".format(current, ", ".join(sorted(NARRATOR_MODELS))))
    current_variant = NARRATOR_MODELS[current]
    recs = machine_port.base_models(BaseModelQuery("text", machine, "derivatives"))
    by_variant = {r.get("variant"): r for r in recs}
    if candidate not in by_variant:
        raise BaselineError(
            "candidate {} is not among the variants gmod returned for this machine: it does not fit the "
            "machine or its licence forbids derivatives".format(candidate)
        )
    fits = {candidate: by_variant[candidate]}
    if current_variant in by_variant:
        fits[current_variant] = by_variant[current_variant]
    described = machine
    if described is None:
        getter = getattr(machine_port, "machine", None)
        described = getter() if callable(getter) else None
    return Baseline("narrator", current_variant, candidate, described, fits)

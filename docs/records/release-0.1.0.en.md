# Release v0.1.0-pre.1 — English notes

Paste into the GitHub release (the session cannot edit releases). Title:
`gforge 0.1.0 (partial): data layer, not yet validated with gart`

## What's in

`gforge` core using only the Python 3.8+ standard library. Trainers are still out (they arrive in later phases).

- **Package and ports** (0.1.0-1): empty ports fail closed (invariant 10); the package imports with no dependencies (invariant 7).
- **Tarkor source** (0.1.0-4): `gforge.sources.tarkor` reads the distillation and DPO exports without running the game's scripts. Format in `docs/sources/tarkor.md`.
- **Filters** (0.1.0-5): `gforge.filters` rejects whole, without editing it, any example containing an email, a phone number or a name from a list supplied by the caller, kept outside the repo (invariant 2). `gforge.teachers` filters by a list of open teacher models (invariant 9).
- **Splits** (0.1.0-6): `gforge.splits` assigns by hash of seed and id, deterministic and order-independent; `test` is the GVE's held-out set (invariant 3).
- **Datasets** (0.1.0-7, 0.1.0-8): `gforge.datasets.build` screens, splits and writes `datasets/<target>/<version>/` with `<split>.jsonl`, `LICENSE` and `manifest.json`; the licence travels with the data and the most restrictive one wins (invariant 1); a published version is never overwritten. `combine` refuses to mix CC BY-SA with NC.
- 76 tests; CI green on the review mark.

## Missing (hence pre-release)

- **0.1.0-2 and 0.1.0-3, blocked by gart:** gart has no code yet, so there is no vendored gart, no sha256 fingerprint test and no real validation of `gforge.dataset/0`. `manifest.json` is **provisional**. Notice for gart in `docs/records/aviso-gart.md`.
- **Not tested with a real Tarkor export:** the maintainer generates it.
- **Conservative list of open teachers** (Q-6): open are Llama 3.1+/Llama 4, DeepSeek-R1/V3 and gpt-oss; closed are Claude, GPT, o1-o9 and Gemini; anything else is rejected until someone adds it with its licence. Tarkor examples with `provider gemini:…` are left out.
- **The teacher filter is looser than planned in this version:** it accepts any model whose name contains an open pattern, including llama-3.2 vision and deepseek-r1-distill-llama, which have their own licences. The fix comes in the next version.
- **Python 3.8 in CI:** `ubuntu-latest` (26.04) no longer ships it; today only `tests/test_py38_syntax.py` approximates it.
- Known minor review findings in `docs/records/pending.md`.

## Licences

Code under `LICENSE`; datasets under CC BY-NC-SA 4.0 (`LICENSE-content.md`, ADR 0002), with no examples from closed teachers (ADR 0007). Nothing is published to Hugging Face with this release.

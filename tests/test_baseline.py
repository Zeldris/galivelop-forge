import sys
import tempfile
import unittest
from pathlib import Path

from gforge.narrator_baseline import NARRATOR_CANDIDATE, Baseline, BaselineError, narrator_baseline
from gforge.machine_gmod import GmodMachinePort
from tests.fakegmod import write_fake


class NarratorBaselineTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        tmp_path = Path(tmp.name)
        self.fake = write_fake(tmp_path)
        (tmp_path / "catalog").mkdir()
        self.catalog = tmp_path / "catalog"

    def port(self, extra=None):
        env = {"PYTHONPATH": str(self.fake)}
        env.update(extra or {})
        return GmodMachinePort(self.catalog, command=[sys.executable], env=env)

    def test_candidate_fits(self):
        b = narrator_baseline(self.port(), "steam-deck")
        self.assertIsInstance(b, Baseline)
        self.assertEqual(b.current, "llama3.1-8b-instruct:gguf-q4_k_m")
        self.assertEqual(b.candidate, NARRATOR_CANDIDATE)
        self.assertEqual(b.machine, "steam-deck")
        self.assertEqual(b.fits[NARRATOR_CANDIDATE]["fit"]["verdict"], "fits")
        self.assertEqual(b.fits[b.current]["fit"]["verdict"], "tight")

    def test_machine_none_is_detected(self):
        self.assertEqual(narrator_baseline(self.port()).machine["schema"], "gmod.machine/0")

    def test_candidate_missing_fails_closed(self):
        with self.assertRaises(BaselineError) as ctx:
            narrator_baseline(self.port({"FAKE_NO_QWEN": "1"}), "steam-deck")
        self.assertIn("does not fit the machine or its licence forbids derivatives", str(ctx.exception))
        self.assertIn(NARRATOR_CANDIDATE, str(ctx.exception))

    def test_unknown_current(self):
        with self.assertRaises(ValueError) as ctx:
            narrator_baseline(self.port(), "steam-deck", current="otro")
        self.assertIn("tarkor-narrador-llama31", str(ctx.exception))


if __name__ == "__main__":
    unittest.main()

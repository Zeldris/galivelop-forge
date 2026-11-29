import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

from gforge.measure_gve import GveError, GveMeasurePort, RagEvalRun
from gforge.ports import PortUnavailable

FAKE = '''
import json, os, sys
a = sys.argv[1:]
def opt(n):
    return a[a.index(n) + 1] if n in a else None
cmd = a[0]
if cmd == "record":
    out = opt("--out-dir"); os.makedirs(out, exist_ok=True)
    p = os.path.join(out, "20260101T000000Z-deadbeef.json")
    json.dump({"schema": "gve.evidence/1", "run": {"id": "r1"}, "argv": a}, open(p, "w"))
    print(json.dumps({"id": "r1", "path": p, "valid": True, "reasons": [], "limitations": []}))
elif cmd == "validate":
    if os.environ.get("FAKE_VALIDATE_FAIL"):
        sys.stderr.write("gve: derived field mismatch\\n"); sys.exit(1)
    print(json.dumps({"records": [{"path": a[1], "valid": True, "problems": [], "warnings": []}], "ok": True}))
elif cmd == "narration":
    b = {"work": {"cases": 1, "coverage_mean": 0.5, "expected_ignored_rate": 0.0}}
    if not os.environ.get("FAKE_NO_RESERVE"):
        b["reserve"] = {"cases": 1, "coverage_mean": 0.7, "expected_ignored_rate": 0.0}
    print(json.dumps({"schema": "gve.narration/1", "run": "r1", "batches": b, "cases": [], "without_narration": 0}))
'''


class GveMeasureTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        (self.tmp / "fake" / "gve").mkdir(parents=True)
        (self.tmp / "fake" / "gve" / "__init__.py").write_text("")
        (self.tmp / "fake" / "gve" / "__main__.py").write_text(FAKE)
        self.work = self.tmp / "work.json"
        self.reserve = self.tmp / "reserve.json"
        self.work.write_text("{}")
        self.reserve.write_text("{}")
        self.out = self.tmp / "evidence"

    def port(self, extra=None, fake=True):
        env = {"PYTHONPATH": str(self.tmp / "fake") if fake else str(self.tmp / "empty")}
        env.update(extra or {})
        return GveMeasurePort("o/r", self.out, command=[sys.executable, "-m", "gve"], env=env)

    def run_of(self, reserve=True):
        return RagEvalRun("m", self.work, self.reserve if reserve else None, "abc123")

    def test_happy_path(self):
        res = self.port().measure(None, self.run_of())
        self.assertTrue(os.path.isfile(res.record_path))
        self.assertEqual(res.record["run"]["id"], "r1")
        self.assertEqual(sorted(res.coverage["batches"]), ["reserve", "work"])
        self.assertEqual(self.port().baseline(None, self.run_of()).record["schema"], "gve.evidence/1")

    def test_lore_and_index_hash_reach_gve(self):
        run = self.run_of()._replace(lore="/lore", index_hash="ih1")
        argv = self.port().measure(None, run).record["argv"]
        self.assertEqual(argv[argv.index("--lore") + 1], "/lore")
        self.assertEqual(argv[argv.index("--index-hash") + 1], "ih1")

    def test_gve_missing(self):
        with self.assertRaises(PortUnavailable) as cm:
            self.port(fake=False).measure(None, self.run_of())
        self.assertIn("galivelop-evaluator", str(cm.exception))
        self.assertIn("v0.4.1", cm.exception.remedy)
        self.assertIn("3.10", cm.exception.remedy)

    def test_command_not_found(self):
        port = GveMeasurePort("o/r", self.out, command=[str(self.tmp / "nope")])
        with self.assertRaises(PortUnavailable) as cm:
            port.measure(None, self.run_of())
        self.assertIn("v0.4.1", cm.exception.remedy)

    def test_reserve_missing(self):
        with self.assertRaises(GveError) as cm:
            self.port().measure(None, self.run_of(reserve=False))
        self.assertIn("reserve batch is missing", str(cm.exception))
        self.assertFalse(self.out.exists())

    def test_validate_failure_carries_stderr(self):
        with self.assertRaises(GveError) as cm:
            self.port({"FAKE_VALIDATE_FAIL": "1"}).measure(None, self.run_of())
        self.assertIn("derived field mismatch", str(cm.exception))
        self.assertIn("validate", str(cm.exception))

    def test_narration_without_reserve_coverage(self):
        with self.assertRaises(GveError) as cm:
            self.port({"FAKE_NO_RESERVE": "1"}).measure(None, self.run_of())
        self.assertIn("reserve", str(cm.exception))


if __name__ == "__main__":
    unittest.main()

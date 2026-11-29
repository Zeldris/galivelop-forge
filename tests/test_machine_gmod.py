import sys
import tempfile
import unittest
from pathlib import Path

from gforge.machine_gmod import GMOD_REMEDY, BaseModelQuery, GmodError, GmodMachinePort
from gforge.ports import PortUnavailable
from tests.fakegmod import write_fake


class GmodMachineTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.fake = write_fake(self.tmp)
        self.catalog = self.tmp / "catalog"
        self.catalog.mkdir()

    def port(self, extra=None, fake=True, catalog=None, command=None):
        env = {"PYTHONPATH": str(self.fake) if fake else str(self.tmp / "empty")}
        env.update(extra or {})
        return GmodMachinePort(catalog or self.catalog, command=command or [sys.executable], env=env)

    def test_machine(self):
        self.assertEqual(self.port().machine()["schema"], "gmod.machine/0")

    def test_base_models_keeps_order_and_passes_query(self):
        recs = self.port().base_models(BaseModelQuery("text", "steam-deck", "derivatives"))
        self.assertEqual([r["model"] for r in recs], ["llama3.1-8b-instruct", "qwen2.5-1.5b-instruct"])
        self.assertEqual(recs[0]["seen"], ["text", "steam-deck", "derivatives"])

    def test_machine_dict_and_detect(self):
        recs = self.port().base_models(BaseModelQuery(machine={"cpu": "x"}))
        self.assertEqual(recs[0]["seen"][1], "dict")
        self.assertEqual(len(self.port().base_models(BaseModelQuery())), 2)

    def test_gmod_missing_is_unavailable_with_remedy(self):
        with self.assertRaises(PortUnavailable) as ctx:
            self.port(fake=False).machine()
        self.assertIn(GMOD_REMEDY, str(ctx.exception))
        self.assertIn("pip install 'git+https://github.com/Zeldris/galivelop-models@v0.1.0'", str(ctx.exception))

    def test_command_not_found_is_unavailable(self):
        with self.assertRaises(PortUnavailable) as ctx:
            self.port(command=[str(self.tmp / "no-such-python")]).machine()
        self.assertIn("Python >= 3.10", str(ctx.exception))

    def test_catalog_dir_missing(self):
        with self.assertRaises(GmodError) as ctx:
            self.port(catalog=self.tmp / "nope").base_models(BaseModelQuery())
        self.assertIn("catalog directory not found", str(ctx.exception))

    def test_catalog_error(self):
        with self.assertRaises(GmodError) as ctx:
            self.port({"FAKE_BAD_CATALOG": "1"}).base_models(BaseModelQuery())
        self.assertIn("catalog.invalid", str(ctx.exception))
        self.assertIn("models.json: broken", str(ctx.exception))

    def test_recommend_error_code(self):
        with self.assertRaises(GmodError) as ctx:
            self.port().base_models(BaseModelQuery("text", "nowhere"))
        self.assertIn("recommend.unknown_machine", str(ctx.exception))

    def test_non_json_output(self):
        with self.assertRaises(GmodError) as ctx:
            self.port({"FAKE_NONJSON": "1"}).base_models(BaseModelQuery())
        self.assertIn("printed no JSON", str(ctx.exception))

    def test_register_unavailable(self):
        with self.assertRaises(PortUnavailable) as ctx:
            self.port().register({"name": "m"})
        self.assertIn("a register operation in galivelop-models", str(ctx.exception))
        self.assertIn("by hand", str(ctx.exception))


if __name__ == "__main__":
    unittest.main()

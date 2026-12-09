"""Tests for scripts/merge-settings.py. Run: python3 -m unittest discover tests"""
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "merge-settings.py"
spec = importlib.util.spec_from_file_location("merge_settings", SCRIPT)
merge_settings = importlib.util.module_from_spec(spec)
spec.loader.exec_module(merge_settings)
merge = merge_settings.merge


class MergeTests(unittest.TestCase):
    def test_arrays_are_merged_without_duplicates(self):
        base = {"permissions": {"deny": ["A", "B"]}}
        extra = {"permissions": {"deny": ["B", "C"]}}
        self.assertEqual(merge(base, extra, False)["permissions"]["deny"], ["A", "B", "C"])

    def test_existing_keys_are_never_removed(self):
        base = {"theme": "dark", "enabledPlugins": {"mine@x": True}}
        extra = {"enabledPlugins": {"dev-workflow@dev-setup": True}}
        result = merge(base, extra, False)
        self.assertEqual(result["theme"], "dark")
        self.assertEqual(result["enabledPlugins"], {"mine@x": True, "dev-workflow@dev-setup": True})

    def test_existing_scalar_is_kept_unless_overwrite(self):
        base = {"outputStyle": "Explanatory"}
        extra = {"outputStyle": "dev-workflow:STE"}
        self.assertEqual(merge(base, extra, False)["outputStyle"], "Explanatory")
        self.assertEqual(merge(base, extra, True)["outputStyle"], "dev-workflow:STE")

    def test_missing_scalar_is_added(self):
        self.assertEqual(merge({}, {"outputStyle": "dev-workflow:STE"}, False), {"outputStyle": "dev-workflow:STE"})


class ScriptTests(unittest.TestCase):
    def test_writes_target_and_keeps_backup(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "settings.json"
            target.write_text(json.dumps({"theme": "light"}))
            subprocess.run([sys.executable, str(SCRIPT), "--target", str(target)], check=True, capture_output=True)
            result = json.loads(target.read_text())
            self.assertEqual(result["theme"], "light")
            self.assertIn("Bash(git commit*--no-verify*)", result["permissions"]["deny"])
            self.assertEqual(json.loads((Path(tmp) / "settings.json.before-merge").read_text()), {"theme": "light"})

    def test_dry_run_writes_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "settings.json"
            target.write_text("{}")
            subprocess.run([sys.executable, str(SCRIPT), "--dry-run", "--target", str(target)], check=True, capture_output=True)
            self.assertEqual(target.read_text(), "{}")


if __name__ == "__main__":
    unittest.main()

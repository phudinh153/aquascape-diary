import json
import sys
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import tankctl  # noqa: E402

EXAMPLE = ROOT / "examples" / "aquarium" / "nano-10l" / "tank.json"


class TankctlTest(unittest.TestCase):
    def setUp(self):
        self.tank = json.loads(EXAMPLE.read_text(encoding="utf-8"))

    def test_example_is_valid(self):
        self.assertEqual(tankctl.validate(self.tank), [])

    def test_validate_catches_bad_data(self):
        self.tank["livestock"][0]["status"] = "sleeping"
        self.tank["livestock"][1]["id"] = self.tank["livestock"][0]["id"]
        self.tank["parameters"].append({"date": "11/12/2026"})
        errors = "\n".join(tankctl.validate(self.tank))
        self.assertIn("status must be one of", errors)
        self.assertIn("duplicate id", errors)
        self.assertIn("bad date", errors)

    def test_status_buckets(self):
        s = tankctl.build_status(self.tank, date(2026, 12, 16))
        overdue = {r["label"] for r in s["overdue"]}
        self.assertIn("Clean first week", overdue)
        self.assertEqual(s["achievements"]["done"], 2)
        self.assertEqual(s["tank_age_days"], 17)

    def test_routine_due(self):
        due = tankctl.routine_due(self.tank, date(2026, 12, 11))
        self.assertTrue(any("Top up" in r["task"] for r in due))

    def test_lost_livestock_milestones_hidden(self):
        self.tank["livestock"][0]["status"] = "lost"
        s = tankctl.build_status(self.tank, date(2026, 12, 30))
        self.assertFalse(any(r["owner"] == "Neon tetra" for r in s["overdue"]))

    def test_plan_dates(self):
        templates = json.loads(tankctl.DEFAULT_TEMPLATES.read_text(encoding="utf-8"))
        for name, items in templates.items():
            if name.startswith("_"):
                continue
            for t in items:
                self.assertTrue({"key", "day", "label", "criteria"} <= t.keys(), name)


if __name__ == "__main__":
    unittest.main()

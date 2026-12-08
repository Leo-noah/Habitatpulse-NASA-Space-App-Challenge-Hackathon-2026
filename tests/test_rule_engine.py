"""Behavior tests with synthetic inputs; not clinical validation."""

import json
import sys
import unittest
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from healthcare_rule_engine import evaluate_checkin


class RuleEngineTests(unittest.TestCase):
    def setUp(self):
        sample = ROOT / "examples" / "sample_checkin.json"
        self.data = json.loads(sample.read_text(encoding="utf-8"))

    def test_complete_sample(self):
        report = evaluate_checkin(self.data)

        self.assertEqual(
            report["workflow_status"],
            "draft_evidence_ready_for_review",
        )
        self.assertEqual(report["possible_patterns_for_review"], [])

    def test_missing_required_field(self):
        del self.data["daily_context"]["sleep_hours"]
        report = evaluate_checkin(self.data)

        self.assertIn(
            "daily_context.sleep_hours",
            report["input_quality"]["missing_required_fields"],
        )
        self.assertEqual(
            report["workflow_status"],
            "additional_review_answers_required",
        )

    def test_missing_safety_answer(self):
        del self.data["safety"]["loss_of_consciousness"]
        report = evaluate_checkin(self.data)

        self.assertIn(
            "safety.loss_of_consciousness",
            report["red_flag_review"]["unknown_fields"],
        )

    def test_each_explicit_safety_flag(self):
        for field in self.data["safety"]:
            with self.subTest(field=field):
                data = deepcopy(self.data)
                data["safety"][field] = True
                report = evaluate_checkin(data)

                self.assertEqual(
                    report["workflow_status"],
                    "medical_review_required",
                )
                self.assertTrue(
                    report["red_flag_review"]["triggered_rules"]
                )

    def test_conflicting_symptom_selection(self):
        self.data["symptoms"].append({"name": "headache"})
        report = evaluate_checkin(self.data)

        issues = report["input_quality"]["symptom_input_issues"]
        self.assertTrue(
            any("exclusive" in issue for issue in issues)
        )

    def test_does_not_modify_input(self):
        before = deepcopy(self.data)
        evaluate_checkin(self.data)

        self.assertEqual(self.data, before)

    def test_does_not_generate_medication(self):
        report = evaluate_checkin(self.data)

        self.assertEqual(
            report["medicine_recommendation"]["status"],
            "not_generated",
        )


if __name__ == "__main__":
    unittest.main()

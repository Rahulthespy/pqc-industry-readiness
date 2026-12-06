import copy
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import readiness_check as rc


class ReadinessAssessmentTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / "examples" / "readiness-assessment.json").read_text())

    def test_example_detects_partial_migration(self):
        report = rc.assess(self.data)
        system = report["systems"][0]
        self.assertTrue(system["uses"][0]["pqc_operationally_observed"])
        self.assertFalse(system["uses"][1]["pqc_operationally_observed"])
        self.assertFalse(system["fully_post_quantum_for_recorded_scope"])
        self.assertGreater(report["summary"]["open_gaps"], 0)

    def test_all_functions_must_be_migrated_and_verified(self):
        data = copy.deepcopy(self.data)
        signature = copy.deepcopy(data["systems"][0]["uses"][0])
        signature.update({
            "use_id": "EX-SYS-001-AUTH",
            "function": "signature",
            "protocol": "X.509",
            "algorithm": "ML-DSA-65",
            "classification": "post_quantum",
            "target": "ML-DSA-65",
        })
        for item in signature["evidence"]:
            if item["kind"] == "live_observation":
                item["observed_algorithm"] = "ML-DSA-65"
        data["systems"][0]["uses"][1] = signature
        report = rc.assess(data)
        self.assertTrue(report["systems"][0]["fully_post_quantum_for_recorded_scope"])
        self.assertEqual(report["summary"]["open_gaps"], 0)

    def test_vendor_claim_is_not_live_observation(self):
        data = copy.deepcopy(self.data)
        data["systems"][0]["uses"][0]["evidence"] = [{
            "kind": "stated",
            "source": "Fictional vendor statement",
            "observed_at": "2026-12-06",
            "result": "pass",
        }]
        result = rc.assess(data)["systems"][0]["uses"][0]
        self.assertFalse(result["pqc_operationally_observed"])
        self.assertTrue(any("passing live observation" in gap for gap in result["gaps"]))

    def test_observed_algorithm_must_match_claim(self):
        data = copy.deepcopy(self.data)
        for item in data["systems"][0]["uses"][0]["evidence"]:
            if item["kind"] == "live_observation":
                item["observed_algorithm"] = "X25519"
        result = rc.assess(data)["systems"][0]["uses"][0]
        self.assertFalse(result["pqc_operationally_observed"])
        self.assertTrue(any("differs from claimed" in gap for gap in result["gaps"]))

    def test_expired_evidence_is_a_gap(self):
        data = copy.deepcopy(self.data)
        data["systems"][0]["uses"][0]["evidence"][0]["valid_until"] = "2026-01-01"
        result = rc.assess(data)["systems"][0]["uses"][0]
        self.assertFalse(result["pqc_operationally_observed"])
        self.assertTrue(any("expired evidence" in gap for gap in result["gaps"]))

    def test_secret_bearing_fields_are_rejected(self):
        data = copy.deepcopy(self.data)
        data["systems"][0]["private_key"] = "synthetic test placeholder"
        with self.assertRaises(rc.AssessmentError):
            rc.assess(data)

    def test_cli_non_strict_and_strict(self):
        command = [sys.executable, str(ROOT / "tools" / "readiness_check.py"), str(ROOT / "examples" / "readiness-assessment.json")]
        normal = subprocess.run(command, capture_output=True, text=True, check=False)
        self.assertEqual(normal.returncode, 0, normal.stderr)
        self.assertTrue(json.loads(normal.stdout)["assessment_only"])
        strict = subprocess.run(command + ["--strict"], capture_output=True, text=True, check=False)
        self.assertEqual(strict.returncode, 1, strict.stderr)


if __name__ == "__main__":
    unittest.main()

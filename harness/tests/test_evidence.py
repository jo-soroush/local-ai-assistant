import copy
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from evidence_check import evaluate, record_digest

SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "evidence_check.py"


def fixture():
    contract = {
        "task_id": "HARNESS-SYNTHETIC", "baseline_commit": "a" * 40,
        "criteria": ["original criterion A"],
        "required_checks": [{"name": "unit", "command": "python3 -B -m unittest", "method": "AUTOMATED"}],
    }
    snapshot = {"task_id": contract["task_id"], "contract_id": record_digest(contract),
                "artifact_manifest": {"synthetic.txt": "b" * 64}}
    sid = record_digest(snapshot)
    evidence = {
        "task_id": contract["task_id"], "contract_id": record_digest(contract), "snapshot_id": sid,
        "checks": [{"name": "unit", "command": "python3 -B -m unittest", "method": "AUTOMATED",
                    "snapshot_id": sid, "result": "PASS", "exit_code": 0, "evidence": "synthetic runner record"}],
        "findings": [],
        "review": {"contract_id": record_digest(contract), "snapshot_id": sid, "reviewer": "Claude Code",
                   "independent": True, "conclusion": "READY_FOR_OWNER", "evidence": "synthetic review reference"},
        "owner_decision": {"status": "PENDING"},
    }
    return contract, snapshot, evidence


def rebind(contract, snapshot, evidence):
    snapshot["contract_id"] = record_digest(contract)
    sid = record_digest(snapshot)
    evidence.update(contract_id=record_digest(contract), snapshot_id=sid)
    for check in evidence["checks"]:
        if isinstance(check, dict):
            check["snapshot_id"] = sid
    evidence["review"].update(contract_id=record_digest(contract), snapshot_id=sid)


def finding(evidence, disposition="OPEN", mandatory=True):
    return {"id": "F1", "snapshot_id": evidence["snapshot_id"], "severity": "MEDIUM",
            "criterion": "original criterion A", "evidence": "synthetic reproduction reference",
            "mandatory": mandatory, "disposition": disposition}


class EvidenceCheckerTests(unittest.TestCase):
    def setUp(self):
        self.c, self.s, self.e = fixture()

    def assert_status(self, expected):
        status, reasons = evaluate(self.c, self.s, self.e)
        self.assertEqual(expected, status, reasons)
        return "\n".join(reasons)

    def test_separate_contract_and_snapshot_are_consistent_not_approved(self):
        self.assertNotIn("snapshot_id", self.c)
        self.assertNotIn("artifact_manifest", self.c)
        self.assert_status("CONSISTENT_NOT_ATTESTED")

    def test_new_implementation_does_not_modify_frozen_contract(self):
        original = copy.deepcopy(self.c)
        self.s["artifact_manifest"]["synthetic.txt"] = "c" * 64
        rebind(self.c, self.s, self.e)
        self.assert_status("CONSISTENT_NOT_ATTESTED")
        self.assertEqual(original, self.c)

    def test_contract_with_final_snapshot_is_rejected(self):
        for field in ["snapshot_id", "artifact_manifest"]:
            with self.subTest(field=field):
                self.c, self.s, self.e = fixture()
                self.c[field] = "future"
                rebind(self.c, self.s, self.e)
                self.assert_status("BLOCKED")

    def test_snapshot_cannot_hash_itself(self):
        self.s["snapshot_id"] = "c" * 64
        self.assert_status("BLOCKED")

    def test_empty_required_checks_rejected(self):
        self.c["required_checks"] = []
        rebind(self.c, self.s, self.e)
        self.assertIn("at least one required", self.assert_status("BLOCKED"))

    def test_empty_criteria_rejected(self):
        self.c["criteria"] = []
        rebind(self.c, self.s, self.e)
        self.assert_status("BLOCKED")

    def test_duplicate_criteria_rejected(self):
        self.c["criteria"] *= 2
        rebind(self.c, self.s, self.e)
        self.assert_status("BLOCKED")

    def test_arbitrary_digest_rejected(self):
        self.s["artifact_manifest"]["synthetic.txt"] = "x"
        self.assert_status("BLOCKED")

    def test_empty_manifest_rejected(self):
        self.s["artifact_manifest"] = {}
        self.assert_status("BLOCKED")

    def test_changed_frozen_contract_invalidates_snapshot(self):
        self.c["criteria"].append("changed criterion")
        self.assert_status("BLOCKED")

    def test_changed_manifest_invalidates_existing_evidence(self):
        self.s["artifact_manifest"]["synthetic.txt"] = "c" * 64
        self.assert_status("BLOCKED")

    def test_stale_top_level_snapshot(self):
        self.e["snapshot_id"] = "c" * 64
        self.assert_status("BLOCKED")

    def test_stale_check(self):
        self.e["checks"][0]["snapshot_id"] = "c" * 64
        self.assertIn("stale check", self.assert_status("BLOCKED"))

    def test_stale_review(self):
        self.e["review"]["snapshot_id"] = "c" * 64
        self.assert_status("BLOCKED")

    def test_review_must_reference_original_contract(self):
        self.e["review"]["contract_id"] = "c" * 64
        self.assert_status("BLOCKED")

    def test_missing_required_check(self):
        self.e["checks"] = []
        self.assert_status("BLOCKED")

    def test_duplicate_required_checks(self):
        self.c["required_checks"] *= 2
        rebind(self.c, self.s, self.e)
        self.assertIn("duplicate required", self.assert_status("BLOCKED"))

    def test_duplicate_observed_checks(self):
        self.e["checks"] *= 2
        self.assertIn("duplicate observed", self.assert_status("BLOCKED"))

    def test_failed_check(self):
        self.e["checks"][0].update(result="FAIL", exit_code=1)
        self.assert_status("FAIL")

    def test_failure_and_wrong_command_both_reported(self):
        self.e["checks"][0]["command"] = "wrong command"
        failed = copy.deepcopy(self.e["checks"][0])
        failed.update(name="extra", command="extra command", result="FAIL", exit_code=1)
        self.e["checks"].append(failed)
        reasons = self.assert_status("FAIL")
        self.assertIn("extra", reasons)
        self.assertIn("wrong command/method", reasons)

    def test_extra_failed_check_not_ignored(self):
        failed = copy.deepcopy(self.e["checks"][0])
        failed.update(name="extra", result="FAIL", exit_code=1)
        self.e["checks"].append(failed)
        self.assert_status("FAIL")

    def test_duplicate_failure_not_hidden_by_pass(self):
        failed = copy.deepcopy(self.e["checks"][0])
        failed.update(result="FAIL", exit_code=1)
        self.e["checks"].append(failed)
        reasons = self.assert_status("FAIL")
        self.assertIn("duplicate observed", reasons)

    def test_wrong_method(self):
        self.e["checks"][0]["method"] = "STATIC_INSPECTION"
        self.assert_status("BLOCKED")

    def test_boolean_exit_code_rejected(self):
        self.e["checks"][0]["exit_code"] = True
        self.assert_status("BLOCKED")

    def test_contradictory_pass_and_failed_exit(self):
        self.e["checks"][0]["exit_code"] = 1
        self.assertIn("contradictory", self.assert_status("FAIL"))

    def test_required_unverified_check_blocks(self):
        self.e["checks"][0].update(result="UNVERIFIED", exit_code=0)
        self.assert_status("BLOCKED")

    def test_unexecuted_check_needs_no_fabricated_exit(self):
        self.e["checks"][0].update(result="UNVERIFIED")
        self.e["checks"][0].pop("exit_code")
        self.assertIn("required check incomplete", self.assert_status("BLOCKED"))

    def test_missing_check_evidence_blocks(self):
        self.e["checks"][0].pop("evidence")
        self.assert_status("BLOCKED")

    def test_non_automated_evidence_preserves_attribution(self):
        for method in ["HUMAN_OBSERVED", "OWNER_REPORTED", "STATIC_INSPECTION"]:
            with self.subTest(method=method):
                self.c, self.s, self.e = fixture()
                self.c["required_checks"][0]["method"] = method
                self.e["checks"][0].update(method=method, observer="named source")
                self.e["checks"][0].pop("exit_code")
                rebind(self.c, self.s, self.e)
                self.assert_status("CONSISTENT_NOT_ATTESTED")

    def test_owner_report_cannot_replace_direct_observation(self):
        self.e["checks"][0].update(method="OWNER_REPORTED", observer="owner")
        self.e["checks"][0].pop("exit_code")
        self.assert_status("BLOCKED")

    def test_inference_cannot_satisfy_required_check(self):
        self.c["required_checks"][0]["method"] = "INFERENCE"
        rebind(self.c, self.s, self.e)
        self.assert_status("BLOCKED")

    def test_inference_cannot_be_passing_optional_evidence(self):
        item = copy.deepcopy(self.e["checks"][0])
        item.update(name="optional-inference", method="INFERENCE", observer="reasoned only")
        item.pop("exit_code")
        self.e["checks"].append(item)
        self.assert_status("BLOCKED")

    def test_open_mandatory_finding_fails(self):
        self.e["findings"].append(finding(self.e))
        self.assert_status("FAIL")

    def test_optional_suggestion_does_not_fail_mandatory_criteria(self):
        self.e["findings"].append(finding(self.e, mandatory=False))
        self.assert_status("CONSISTENT_NOT_ATTESTED")

    def test_open_high_finding_not_downclassified_by_mandatory_flag(self):
        item = finding(self.e, mandatory=False)
        item["severity"] = "HIGH"
        self.e["findings"].append(item)
        self.assert_status("FAIL")

    def test_duplicate_findings_block(self):
        item = finding(self.e, mandatory=False)
        self.e["findings"] = [item, copy.deepcopy(item)]
        self.assert_status("BLOCKED")

    def test_old_observation_fixed_in_new_snapshot_keeps_history(self):
        item = finding(self.e, "FIXED")
        old_id = item["snapshot_id"]
        self.s["artifact_manifest"]["synthetic.txt"] = "c" * 64
        rebind(self.c, self.s, self.e)
        item.update(fix_snapshot_id=self.e["snapshot_id"], fix_reference="synthetic diff", verification="synthetic recheck")
        self.e["findings"].append(item)
        self.assert_status("CONSISTENT_NOT_ATTESTED")
        self.assertEqual(item["snapshot_id"], old_id)
        self.assertNotEqual(item["snapshot_id"], item["fix_snapshot_id"])

    def test_fixed_requires_reference_and_verification_and_current_snapshot(self):
        for missing in ["fix_reference", "verification", "fix_snapshot_id"]:
            with self.subTest(missing=missing):
                self.c, self.s, self.e = fixture()
                item = finding(self.e, "FIXED")
                item.update(fix_reference="synthetic diff", verification="synthetic check", fix_snapshot_id=self.e["snapshot_id"])
                item.pop(missing)
                self.e["findings"].append(item)
                self.assert_status("BLOCKED")

    def test_not_applicable_requires_rationale_and_current_review(self):
        item = finding(self.e, "NOT_APPLICABLE")
        self.e["findings"].append(item)
        self.assert_status("BLOCKED")
        item.update(rationale="synthetic false-positive evidence", reviewed_snapshot_id=self.e["snapshot_id"])
        self.assert_status("CONSISTENT_NOT_ATTESTED")

    def test_deferred_optional_finding_is_recognized(self):
        item = finding(self.e, "DEFERRED", mandatory=False)
        item.update(rationale="optional suggestion", destination="separate approved task", owner_reference="synthetic owner decision")
        self.e["findings"].append(item)
        self.assert_status("CONSISTENT_NOT_ATTESTED")

    def test_deferred_mandatory_finding_cannot_pass(self):
        item = finding(self.e, "DEFERRED")
        item.update(rationale="not yet done", destination="later task", owner_reference="synthetic owner reference")
        self.e["findings"].append(item)
        self.assert_status("BLOCKED")

    def test_risk_acceptance_needs_reference_and_does_not_satisfy_mandatory_gate(self):
        item = finding(self.e, "ACCEPTED_RISK")
        self.e["findings"].append(item)
        self.assert_status("BLOCKED")
        item.update(rationale="synthetic risk record", owner_reference="synthetic owner reference")
        self.assert_status("BLOCKED")

    def test_reviewer_identity_required(self):
        self.e["review"].pop("reviewer")
        self.assert_status("BLOCKED")

    def test_independence_not_reported(self):
        self.e["review"]["independent"] = False
        self.assert_status("BLOCKED")

    def test_review_conclusion_failed(self):
        self.e["review"]["conclusion"] = "FAIL"
        self.assert_status("FAIL")

    def test_pending_owner_decision_not_approval(self):
        self.assertIn("owner decision pending", self.assert_status("CONSISTENT_NOT_ATTESTED"))

    def test_missing_owner_decision_record_blocks(self):
        self.e.pop("owner_decision")
        self.assert_status("BLOCKED")

    def test_recorded_owner_decision_requires_identity_and_reference(self):
        self.e["owner_decision"] = {"status": "APPROVED"}
        self.assert_status("BLOCKED")

    def test_stale_owner_decision_blocks(self):
        self.e["owner_decision"] = {"status": "APPROVED", "owner": "synthetic owner", "reference": "synthetic request",
                                    "contract_id": self.e["contract_id"], "snapshot_id": "c" * 64}
        self.assert_status("BLOCKED")

    def test_reported_owner_approval_is_not_authenticated(self):
        self.e["owner_decision"] = {"status": "APPROVED", "owner": "synthetic owner", "reference": "synthetic request",
                                    "contract_id": self.e["contract_id"], "snapshot_id": self.e["snapshot_id"]}
        self.assertIn("not authenticated", self.assert_status("CONSISTENT_NOT_ATTESTED"))

    def test_malformed_record_types_fail_closed(self):
        for section in ["checks", "findings", "review", "owner_decision"]:
            for value in [None, 1, "bad", True]:
                with self.subTest(section=section, value=value):
                    self.c, self.s, self.e = fixture()
                    self.e[section] = value
                    self.assert_status("BLOCKED")

    def test_malformed_nested_data_does_not_crash(self):
        for section in ["checks", "findings"]:
            for value in [None, [], "bad", {"id": []}, {"method": {}}]:
                with self.subTest(section=section, value=value):
                    self.c, self.s, self.e = fixture()
                    self.e[section].append(value)
                    self.assert_status("BLOCKED")

    def test_known_failure_retained_when_contract_is_malformed(self):
        self.c = None
        self.e["checks"][0].update(result="FAIL", exit_code=1)
        reasons = self.assert_status("FAIL")
        self.assertIn("must be an object", reasons)

    def test_recorded_command_is_not_executed_or_manifest_target_read(self):
        with tempfile.TemporaryDirectory(prefix="rise-harness-no-execution-") as directory:
            target = Path(directory) / "must-not-exist"
            command = f"touch {target}"
            self.c["required_checks"][0]["command"] = command
            self.e["checks"][0]["command"] = command
            self.s["artifact_manifest"] = {str(target): "b" * 64}
            rebind(self.c, self.s, self.e)
            self.assert_status("CONSISTENT_NOT_ATTESTED")
            self.assertFalse(target.exists())

    def test_documented_three_record_example_matches_checker(self):
        document = (SCRIPT.parents[1] / "docs" / "EVIDENCE_FORMAT.md").read_text()
        records = [json.loads(block) for block in re.findall(r"```json\n(.*?)\n```", document, re.S)]
        self.assertEqual(3, len(records))
        self.assertEqual("CONSISTENT_NOT_ATTESTED", evaluate(*records)[0])


class CommandLineTests(unittest.TestCase):
    def run_cli(self, mutate=None, raw_contract=None):
        contract, snapshot, evidence = fixture()
        if mutate:
            mutate(contract, snapshot, evidence)
        with tempfile.TemporaryDirectory(prefix="rise-harness-cli-") as directory:
            paths = [Path(directory) / name for name in ["contract.json", "snapshot.json", "evidence.json"]]
            for path, record in zip(paths, [contract, snapshot, evidence]):
                path.write_text(json.dumps(record))
            if raw_contract is not None:
                paths[0].write_text(raw_contract)
            result = subprocess.run([sys.executable, "-B", str(SCRIPT), *map(str, paths)],
                                    capture_output=True, text=True, timeout=10,
                                    env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
        self.assertEqual("", result.stderr)
        return result.returncode, json.loads(result.stdout)

    def test_consistent_cli_is_deliberately_nonzero(self):
        code, result = self.run_cli()
        self.assertEqual(3, code)
        self.assertEqual("CONSISTENT_NOT_ATTESTED", result["status"])

    def test_failed_cli(self):
        code, result = self.run_cli(lambda c, s, e: e["checks"][0].update(result="FAIL", exit_code=1))
        self.assertEqual((1, "FAIL"), (code, result["status"]))

    def test_blocked_cli(self):
        code, result = self.run_cli(lambda c, s, e: e["checks"].clear())
        self.assertEqual((2, "BLOCKED"), (code, result["status"]))

    def test_invalid_json(self):
        self.assertEqual(2, self.run_cli(raw_contract="not JSON")[0])

    def test_duplicate_json_keys_rejected_at_any_depth(self):
        for text in ['{"task_id":"first","task_id":"second"}', '{"nested":{"x":1,"x":2}}']:
            with self.subTest(text=text):
                code, result = self.run_cli(raw_contract=text)
                self.assertEqual((2, "BLOCKED"), (code, result["status"]))
                self.assertIn("duplicate JSON key", str(result["reasons"]))

    def test_deep_json_is_blocked_without_traceback(self):
        code, result = self.run_cli(raw_contract="[" * 5000 + "0" + "]" * 5000)
        self.assertEqual((2, "BLOCKED"), (code, result["status"]))

    def test_non_json_numeric_constants_blocked(self):
        for constant in ["NaN", "Infinity", "-Infinity"]:
            with self.subTest(constant=constant):
                self.assertEqual(2, self.run_cli(raw_contract='{"x":'+constant+'}')[0])

    def test_oversized_input_blocked(self):
        self.assertEqual(2, self.run_cli(raw_contract=" " * (1024 * 1024 + 1))[0])

    def test_missing_input_blocked_without_traceback(self):
        with tempfile.TemporaryDirectory(prefix="rise-harness-missing-") as directory:
            missing = str(Path(directory)/"missing.json")
            result = subprocess.run([sys.executable, "-B", str(SCRIPT), missing, missing, missing],
                                    capture_output=True, text=True, timeout=10)
        self.assertEqual((2, "BLOCKED"), (result.returncode, json.loads(result.stdout)["status"]))
        self.assertEqual("", result.stderr)


if __name__ == "__main__":
    unittest.main()

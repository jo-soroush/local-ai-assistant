"""Synthetic regression suite for the optional team evidence checker (schema v2).
No product tests, real credentials, remote services or actual approvals are used.
The documentation example is a mandatory regression, not an optional skip.
"""
import copy
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from evidence_check import InvalidEvidence, evaluate, load_record, record_digest

SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "evidence_check.py"


def fixture():
    contract = {
        "schema_version": 2, "record_type": "TASK", "task_revision": "synthetic-v1", "authorization_reference": "synthetic approval reference", "implementer": "person-A", "reviewer": "person-B", "task_id": "HARNESS-SYNTHETIC", "baseline_commit": "a" * 40,
        "criteria": ["original criterion A"],
        "required_checks": [{"name": "unit", "command": "python3 -B -m unittest", "method": "AUTOMATED", "tier": "DETERMINISTIC", "criterion": "original criterion A"}],
    }
    snapshot = {"schema_version": 2, "record_type": "SNAPSHOT", "candidate_commit": "d" * 40, "candidate_reference": "synthetic candidate diff", "task_id": contract["task_id"], "task_record_id": record_digest(contract),
                "artifact_manifest": {"synthetic.txt": "b" * 64}}
    sid = record_digest(snapshot)
    evidence = {
        "schema_version": 2, "record_type": "REVIEW", "task_id": contract["task_id"], "task_record_id": record_digest(contract), "snapshot_id": sid,
        "checks": [{"name": "unit", "command": "python3 -B -m unittest", "method": "AUTOMATED",
                    "snapshot_id": sid, "tier": "DETERMINISTIC", "criterion": "original criterion A", "result": "PASS", "exit_code": 0, "evidence": "synthetic runner record"}],
        "findings": [],
        "review": {"task_record_id": record_digest(contract), "snapshot_id": sid, "reviewer": "person-B", "reviewer_kind": "HUMAN",
                   "independent": True, "conclusion": "PASS", "evidence": "synthetic review reference"},
        "team_decision": {"status": "PENDING"},
    }
    return contract, snapshot, evidence


def rebind(contract, snapshot, evidence):
    snapshot["task_record_id"] = record_digest(contract)
    sid = record_digest(snapshot)
    evidence.update(task_record_id=record_digest(contract), snapshot_id=sid)
    for check in evidence["checks"]:
        if isinstance(check, dict):
            check["snapshot_id"] = sid
    evidence["review"].update(task_record_id=record_digest(contract), snapshot_id=sid)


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
        self.e["review"]["task_record_id"] = "c" * 64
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

    def test_unverified_label_does_not_hide_failed_exit(self):
        self.e["checks"][0].update(result="UNVERIFIED", exit_code=-9, blocker="synthetic pretext")
        reasons = self.assert_status("FAIL")
        self.assertIn("exit -9", reasons)
        self.assertIn("unverified check has a recorded exit_code", reasons)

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
        for method in ["HUMAN_OBSERVED", "REPORTED", "STATIC_INSPECTION"]:
            with self.subTest(method=method):
                self.c, self.s, self.e = fixture()
                self.c["required_checks"][0]["method"] = method
                self.e["checks"][0].update(method=method, observer="named source")
                self.e["checks"][0].pop("exit_code")
                rebind(self.c, self.s, self.e)
                self.assert_status("CONSISTENT_NOT_ATTESTED")

    def test_reported_result_cannot_replace_direct_observation(self):
        self.e["checks"][0].update(method="REPORTED", observer="synthetic relayed source")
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
        item.update(rationale="optional suggestion", destination="separate approved task", authority_reference="synthetic team decision")
        self.e["findings"].append(item)
        self.assert_status("CONSISTENT_NOT_ATTESTED")

    def test_deferred_mandatory_finding_cannot_pass(self):
        item = finding(self.e, "DEFERRED")
        item.update(rationale="not yet done", destination="later task", authority_reference="synthetic authority reference")
        self.e["findings"].append(item)
        self.assert_status("BLOCKED")

    def test_risk_acceptance_needs_reference_and_does_not_satisfy_mandatory_gate(self):
        item = finding(self.e, "ACCEPTED_RISK")
        self.e["findings"].append(item)
        self.assert_status("BLOCKED")
        item.update(rationale="synthetic risk record", authority_reference="synthetic authority reference")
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

    def test_pending_team_decision_not_approval(self):
        self.assertIn("team decision pending", self.assert_status("CONSISTENT_NOT_ATTESTED"))

    def test_missing_team_decision_record_blocks(self):
        self.e.pop("team_decision")
        self.assert_status("BLOCKED")

    def test_recorded_team_decision_requires_identity_and_reference(self):
        self.e["team_decision"] = {"status": "APPROVED"}
        self.assert_status("BLOCKED")

    def test_stale_team_decision_blocks(self):
        self.e["team_decision"] = {"status": "APPROVED", "authority": "synthetic authority", "reference": "synthetic request",
                                    "task_record_id": self.e["task_record_id"], "snapshot_id": "c" * 64}
        self.assert_status("BLOCKED")

    def test_reported_team_approval_is_not_authenticated(self):
        self.e["team_decision"] = {"status": "APPROVED", "authority": "synthetic authority", "reference": "synthetic request",
                                    "task_record_id": self.e["task_record_id"], "snapshot_id": self.e["snapshot_id"]}
        self.assertIn("not authenticated", self.assert_status("CONSISTENT_NOT_ATTESTED"))

    def test_individual_implementer_self_approval_blocks(self):
        self.e["team_decision"] = {
            "status": "APPROVED", "authority": " PERSON-A ", "reference": "synthetic individual approval",
            "task_record_id": self.e["task_record_id"], "snapshot_id": self.e["snapshot_id"],
        }
        self.assertIn("implementer self-approval", self.assert_status("BLOCKED"))

    def test_collective_decision_can_include_implementer(self):
        self.e["team_decision"] = {
            "status": "APPROVED", "authority": "synthetic team",
            "reference": "synthetic collective decision with person-A participating and person-B reviewing",
            "task_record_id": self.e["task_record_id"], "snapshot_id": self.e["snapshot_id"],
        }
        self.assertIn("not authenticated", self.assert_status("CONSISTENT_NOT_ATTESTED"))

    def test_malformed_record_types_fail_closed(self):
        for section in ["checks", "findings", "review", "team_decision"]:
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
            self.s["artifact_manifest"] = {"must-not-exist": "b" * 64}
            rebind(self.c, self.s, self.e)
            with patch("builtins.open", side_effect=AssertionError("unexpected artifact read")), patch("os.open", side_effect=AssertionError("unexpected artifact read")), patch("subprocess.run", side_effect=AssertionError("unexpected command execution")):
                self.assert_status("CONSISTENT_NOT_ATTESTED")
            self.assertFalse(target.exists())

    def test_documented_three_record_example_matches_checker(self):
        document = (SCRIPT.parents[1] / "docs" / "EVIDENCE_FORMAT.md").read_text()
        records = [json.loads(block) for block in re.findall(r"```json\n(.*?)\n```", document, re.S)]
        self.assertEqual(3, len(records))
        self.assertEqual("CONSISTENT_NOT_ATTESTED", evaluate(*records)[0])


    def test_self_review_rejected(self):
        self.e["review"]["reviewer"] = " PERSON-A "
        self.assertIn("self-review", self.assert_status("BLOCKED"))

    def test_same_task_roles_rejected(self):
        self.c["reviewer"] = self.c["implementer"]
        rebind(self.c, self.s, self.e)
        self.assert_status("BLOCKED")

    def test_ai_review_does_not_replace_human(self):
        self.e["review"]["reviewer_kind"] = "AI"
        self.assertIn("human peer review", self.assert_status("BLOCKED"))

    def test_unassigned_reviewer_requires_reassignment(self):
        self.e["review"]["reviewer"] = "person-C"
        self.assert_status("BLOCKED")

    def test_rise_target_cannot_be_substituted(self):
        self.c["required_checks"][0]["tier"] = "RISE_TARGET"
        rebind(self.c, self.s, self.e)
        for tier in ("DETERMINISTIC", "LOCAL_MODEL", "NOT_APPLICABLE"):
            self.e["checks"][0]["tier"] = tier
            self.assertIn("wrong evidence tier", self.assert_status("BLOCKED"))
        self.e["checks"][0]["tier"] = "RISE_TARGET"
        self.assert_status("CONSISTENT_NOT_ATTESTED")

    def test_deterministic_evidence_cannot_satisfy_local_model(self):
        self.c["required_checks"][0]["tier"] = "LOCAL_MODEL"
        rebind(self.c, self.s, self.e)
        self.assertIn("wrong evidence tier", self.assert_status("BLOCKED"))
        self.e["checks"][0]["tier"] = "LOCAL_MODEL"
        self.assert_status("CONSISTENT_NOT_ATTESTED")

    def test_missing_criterion_coverage(self):
        self.c["criteria"].append("additional criterion")
        rebind(self.c, self.s, self.e)
        self.assertIn("no required check", self.assert_status("BLOCKED"))

    def test_legacy_or_unknown_version_rejected(self):
        for version in (1, 3, True, None, "2"):
            self.c["schema_version"] = version
            self.assert_status("BLOCKED")

    def test_wrong_record_type_rejected(self):
        self.e["record_type"] = "TASK"
        self.assert_status("BLOCKED")

    def test_unsafe_manifest_labels_rejected(self):
        for label in ("/absolute", "../escape", "a/../b", "C:/secret", "a//b", "a/./b"):
            self.s["artifact_manifest"] = {label: "b" * 64}
            rebind(self.c, self.s, self.e)
            self.assert_status("BLOCKED")

    def test_rejected_team_decision_not_consistent(self):
        self.e["team_decision"] = {"status":"REJECTED", "authority":"team", "reference":"synthetic refusal", "task_record_id":self.e["task_record_id"], "snapshot_id":self.e["snapshot_id"]}
        self.assert_status("BLOCKED")

    def test_reported_infrastructure_block_preserves_nonzero(self):
        self.e["checks"][0].update(result="BLOCKED", exit_code=7, blocker="synthetic socket permission failure")
        reasons = self.assert_status("FAIL")
        self.assertIn("exit 7", reasons)
        self.assertIn("reported infrastructure/permission blocker", reasons)
        self.e["checks"][0].pop("blocker")
        self.assert_status("FAIL")

    def test_genuine_execution_blocker_has_no_check_exit(self):
        self.e["checks"][0].update(result="BLOCKED", blocker="required environment unavailable before launch")
        self.e["checks"][0].pop("exit_code")
        reasons = self.assert_status("BLOCKED")
        self.assertIn("reported infrastructure/permission blocker", reasons)
        self.assertIn("required check incomplete", reasons)

    def test_blocked_label_with_zero_exit_is_inconsistent(self):
        self.e["checks"][0].update(result="BLOCKED", blocker="synthetic contradictory declaration")
        self.assertIn("blocked check has a recorded exit_code", self.assert_status("BLOCKED"))

    def test_supplementary_incomplete_checks_do_not_block(self):
        for result in ("BLOCKED", "UNVERIFIED"):
            for has_blocker in (False, True):
                with self.subTest(result=result, has_blocker=has_blocker):
                    check = dict(self.e["checks"][0], name="supplementary", result=result)
                    check.pop("exit_code")
                    if has_blocker:
                        check["blocker"] = "synthetic environment unavailable"
                    self.e["checks"][1:] = [check]
                    reasons = self.assert_status("CONSISTENT_NOT_ATTESTED")
                    self.assertEqual(has_blocker, "reported infrastructure/permission blocker: supplementary" in reasons)

    def test_required_incomplete_checks_block_with_or_without_explanation(self):
        check = self.e["checks"][0]
        check.pop("exit_code")
        for result in ("BLOCKED", "UNVERIFIED"):
            for has_blocker in (False, True):
                with self.subTest(result=result, has_blocker=has_blocker):
                    check["result"] = result
                    check.pop("blocker", None)
                    if has_blocker:
                        check["blocker"] = "synthetic environment unavailable"
                    self.assertIn(f"required check incomplete: unit ({result})", self.assert_status("BLOCKED"))

    def test_supplementary_failed_exit_takes_precedence_over_missing_required_check(self):
        original = self.e["checks"][0]
        for result in ("FAIL", "BLOCKED", "UNVERIFIED"):
            with self.subTest(result=result):
                self.e["checks"] = [dict(original, name="supplementary", result=result, exit_code=7,
                                         blocker="synthetic environment explanation")]
                reasons = self.assert_status("FAIL")
                self.assertIn("reported check FAILED: supplementary (exit 7)", reasons)
                self.assertIn("missing required check: unit", reasons)

    def test_malformed_supplementary_checks_still_block(self):
        original = self.e["checks"][0]
        for fields, reason in (
            ({"blocker": " "}, "blocker evidence must be a nonempty string"),
            ({"exit_code": 0}, "blocked check has a recorded exit_code"),
            ({"snapshot_id": "c" * 64}, "stale check: supplementary"),
        ):
            with self.subTest(fields=fields):
                check = dict(original, name="supplementary", result="BLOCKED")
                check.pop("exit_code")
                check.update(fields)
                self.e["checks"][1:] = [check]
                self.assertIn(reason, self.assert_status("BLOCKED"))

    def test_unverified_severe_finding_blocks(self):
        item = finding(self.e, "UNVERIFIED", mandatory=False)
        item["severity"] = "HIGH"
        self.e["findings"].append(item)
        self.assert_status("BLOCKED")

    def test_missing_candidate_build_reference_blocks(self):
        self.s.pop("candidate_reference")
        rebind(self.c, self.s, self.e)
        self.assert_status("BLOCKED")

    def test_cli_malformed_task_does_not_hide_reported_failure(self):
        # Reuse the CLI test helper to exercise the exact artifact entry point.
        code, result = CommandLineTests().run_cli(lambda c,s,e: e["checks"][0].update(result="FAIL", exit_code=1), raw_contract="not JSON")
        self.assertEqual((1, "FAIL"), (code, result["status"]))
        self.assertIn("Cannot read/parse TASK", str(result["reasons"]))


    def test_wrong_criterion_reference_blocks(self):
        self.e["checks"][0]["criterion"] = "different criterion"
        self.assertIn("wrong criterion reference", self.assert_status("BLOCKED"))

    def test_invalid_full_git_ids_block(self):
        for field in ("baseline_commit", "candidate_commit"):
            with self.subTest(field=field):
                self.c, self.s, self.e = fixture()
                record = self.c if field == "baseline_commit" else self.s
                record[field] = "abc123"
                rebind(self.c, self.s, self.e)
                self.assert_status("BLOCKED")

class InputSafetyTests(unittest.TestCase):
    def test_protected_filenames_and_components_rejected_before_open(self):
        names = (".env", ".ENV.test", "fixture.PEM", "fixture.key", ".git/record.json",
                 ".ssh/record.json", ".aws/record.json", ".secrets/record.json")
        with tempfile.TemporaryDirectory(prefix="rise-harness-input-") as directory:
            for name in names:
                with self.subTest(name=name):
                    path = Path(directory) / name
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_text("{}")
                    with patch("os.open", side_effect=AssertionError("protected fixture must not be opened")):
                        with self.assertRaisesRegex(InvalidEvidence, "protected input path"):
                            load_record(path)

    def test_direct_symlink_rejected_before_open(self):
        with tempfile.TemporaryDirectory(prefix="rise-harness-input-") as directory:
            target = Path(directory) / "record.json"
            target.write_text("{}")
            link = Path(directory) / "link.json"
            link.symlink_to(target)
            with patch("os.open", side_effect=AssertionError("symlink must not be opened")):
                with self.assertRaisesRegex(InvalidEvidence, "regular non-symlink file"):
                    load_record(link)

    def test_directory_rejected_before_open(self):
        with tempfile.TemporaryDirectory(prefix="rise-harness-input-") as directory:
            with patch("os.open", side_effect=AssertionError("directory must not be opened")):
                with self.assertRaisesRegex(InvalidEvidence, "regular non-symlink file"):
                    load_record(Path(directory))

    @unittest.skipUnless(hasattr(os, "mkfifo"), "platform does not support FIFO fixtures")
    def test_fifo_rejected_without_waiting_for_a_writer(self):
        with tempfile.TemporaryDirectory(prefix="rise-harness-input-") as directory:
            fifo = Path(directory) / "pipe.json"
            os.mkfifo(fifo)
            result = subprocess.run([sys.executable, "-B", str(SCRIPT), *([str(fifo)] * 3)],
                                    capture_output=True, text=True, timeout=5)
        self.assertEqual("", result.stderr)
        self.assertEqual((2, "BLOCKED"), (result.returncode, json.loads(result.stdout)["status"]))

    def test_record_size_limit_checks_raw_bytes(self):
        size = 1024 * 1024
        with tempfile.TemporaryDirectory(prefix="rise-harness-input-") as directory:
            path = Path(directory) / "record.json"
            raw = b"{}" + b" " * (size - 2)
            path.write_bytes(raw)
            self.assertEqual({}, load_record(path))
            path.write_bytes(raw + b" ")
            with self.assertRaisesRegex(InvalidEvidence, "record exceeds 1 MiB"):
                load_record(path)


class CommandLineTests(unittest.TestCase):
    def run_cli(self, mutate=None, raw_contract=None):
        contract, snapshot, evidence = fixture()
        if mutate:
            mutate(contract, snapshot, evidence)
        with tempfile.TemporaryDirectory(prefix="rise-harness-cli-") as directory:
            paths = [Path(directory) / name for name in ["contract.json", "snapshot.json", "evidence.json"]]
            for path, record in zip(paths, [contract, snapshot, evidence]):
                path.write_text(json.dumps(record))
            if isinstance(raw_contract, bytes):
                paths[0].write_bytes(raw_contract)
            elif raw_contract is not None:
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

    def test_cli_blocker_does_not_hide_nonzero_exit_with_invalid_task(self):
        code, result = self.run_cli(
            lambda c, s, e: e["checks"][0].update(result="BLOCKED", exit_code=7, blocker="synthetic claim"),
            raw_contract="not JSON",
        )
        self.assertEqual((1, "FAIL"), (code, result["status"]))
        self.assertTrue(any("Cannot read/parse TASK" in reason for reason in result["reasons"]))

    def test_blocked_cli(self):
        code, result = self.run_cli(lambda c, s, e: e["checks"].clear())
        self.assertEqual((2, "BLOCKED"), (code, result["status"]))

    def test_invalid_json(self):
        self.assertEqual(2, self.run_cli(raw_contract="not JSON")[0])

    def test_invalid_utf8_and_non_object_json_block(self):
        for raw in (b'{"message":"\xff"}', b'[]', b'null'):
            with self.subTest(raw=raw):
                code, result = self.run_cli(raw_contract=raw)
                self.assertEqual((2, "BLOCKED"), (code, result["status"]))

    def test_help_is_successful_usage_information_without_verdict(self):
        result = subprocess.run([sys.executable, "-B", str(SCRIPT), "--help"],
                                capture_output=True, text=True, timeout=5)
        self.assertEqual(0, result.returncode)
        self.assertEqual("", result.stderr)
        self.assertIn("usage:", result.stdout)
        self.assertNotIn('"status":', result.stdout)

    def test_usage_errors_exit_64_without_verdict(self):
        for args in ([], ["--invalid-option", "task.json", "snapshot.json", "review.json"]):
            with self.subTest(args=args):
                result = subprocess.run([sys.executable, "-B", str(SCRIPT), *args],
                                        capture_output=True, text=True, timeout=5)
                self.assertEqual(64, result.returncode)
                self.assertEqual("", result.stdout)
                self.assertIn("usage:", result.stderr)
                self.assertIn("error:", result.stderr)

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

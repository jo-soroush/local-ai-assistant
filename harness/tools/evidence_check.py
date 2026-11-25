#!/usr/bin/env python3
"""Check reported records only; never execute checks, authenticate people or approve work."""
import argparse
import hashlib
import json
import re
from pathlib import Path

METHODS = {"AUTOMATED", "HUMAN_OBSERVED", "STATIC_INSPECTION", "OWNER_REPORTED", "INFERENCE"}
RESULTS = {"PASS", "FAIL", "BLOCKED", "UNVERIFIED"}
DISPOSITIONS = {"OPEN", "FIXED", "NOT_APPLICABLE", "DEFERRED", "ACCEPTED_RISK", "UNVERIFIED"}
EXIT_CODES = {"FAIL": 1, "BLOCKED": 2, "CONSISTENT_NOT_ATTESTED": 3}


class InvalidEvidence(ValueError):
    pass


def required_dict(value, name):
    if not isinstance(value, dict):
        raise InvalidEvidence(f"{name} must be an object")
    return value


def required_list(value, name):
    if not isinstance(value, list):
        raise InvalidEvidence(f"{name} must be a list")
    return value


def nonempty_str(value, name):
    if not isinstance(value, str) or not value.strip():
        raise InvalidEvidence(f"{name} must be a nonempty string")
    return value


def choice(value, allowed, name):
    if not isinstance(value, str) or value not in allowed:
        raise InvalidEvidence(f"invalid {name}")
    return value


def sha256(value, name):
    if not isinstance(value, str) or re.fullmatch(r"[0-9a-f]{64}", value) is None:
        raise InvalidEvidence(f"{name} must be a lowercase SHA-256 digest")
    return value


def record_digest(record):
    """Identity of canonical JSON, not a signature or filesystem attestation."""
    encoded = json.dumps(record, sort_keys=True, separators=(",", ":"),
                         ensure_ascii=False, allow_nan=False).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise InvalidEvidence(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def invalid_constant(value):
    raise InvalidEvidence(f"non-JSON numeric constant: {value}")


def load_record(path):
    # A bounded local input; paths mentioned inside records are never opened.
    with path.open("rb") as handle:
        raw = handle.read(1024 * 1024 + 1)
    if len(raw) > 1024 * 1024:
        raise InvalidEvidence("record exceeds 1 MiB")
    return json.loads(raw.decode("utf-8"), object_pairs_hook=unique_object,
                      parse_constant=invalid_constant)


def reported_failures(evidence):
    """Keep failures visible even when another record is malformed or stale."""
    failures = []
    if not isinstance(evidence, dict):
        return failures
    checks = evidence.get("checks")
    if isinstance(checks, list):
        for index, check in enumerate(checks):
            if not isinstance(check, dict):
                continue
            exit_code = check.get("exit_code")
            if check.get("result") == "FAIL" or (type(exit_code) is int and exit_code != 0):
                failures.append(f"reported check FAILED: {check.get('name', index)}")
    findings = evidence.get("findings")
    if isinstance(findings, list):
        for index, finding in enumerate(findings):
            if not isinstance(finding, dict):
                continue
            severe = finding.get("severity") in ("HIGH", "CRITICAL")
            if finding.get("disposition") == "OPEN" and (finding.get("mandatory") is True or severe):
                failures.append(f"open mandatory/severe finding: {finding.get('id', index)}")
    review = evidence.get("review")
    if isinstance(review, dict) and review.get("conclusion") == "FAIL":
        failures.append("independent review reports FAIL")
    return failures


def evaluate(contract, snapshot, evidence):
    """Three separate records. FAIL dominates BLOCKED, with both reasons retained."""
    failures = reported_failures(evidence)
    problems = []
    notes = []

    def inspect(action):
        try:
            action()
        except (InvalidEvidence, TypeError, KeyError, RecursionError, OverflowError) as exc:
            problems.append(f"invalid or inconsistent evidence: {exc}")

    try:
        contract = required_dict(contract, "contract")
        snapshot = required_dict(snapshot, "snapshot")
        evidence = required_dict(evidence, "evidence")
        if "snapshot_id" in contract or "artifact_manifest" in contract:
            raise InvalidEvidence("frozen contract must not contain final snapshot_id/artifact_manifest")
        task = nonempty_str(contract.get("task_id"), "contract.task_id")
        baseline = nonempty_str(contract.get("baseline_commit"), "contract.baseline_commit")
        if re.fullmatch(r"[0-9a-f]{40,64}", baseline) is None or len(baseline) not in (40, 64):
            raise InvalidEvidence("baseline_commit must be a full Git object ID")
        criteria = required_list(contract.get("criteria"), "contract.criteria")
        if not criteria:
            raise InvalidEvidence("at least one original criterion is required")
        for criterion in criteria:
            nonempty_str(criterion, "criterion")
        if len(set(criteria)) != len(criteria):
            raise InvalidEvidence("duplicate criterion")
        contract_id = record_digest(contract)
        if "snapshot_id" in snapshot:
            raise InvalidEvidence("snapshot payload must not contain its own snapshot_id")
        if snapshot.get("task_id") != task or snapshot.get("contract_id") != contract_id:
            raise InvalidEvidence("snapshot task/contract reference mismatch")
        inventory = required_dict(snapshot.get("artifact_manifest"), "snapshot.artifact_manifest")
        if not inventory:
            raise InvalidEvidence("snapshot artifact_manifest must be nonempty")
        for path, digest in inventory.items():
            nonempty_str(path, "manifest path")
            sha256(digest, "artifact digest")
        snapshot_id = record_digest(snapshot)
        for field, expected in [("task_id", task), ("contract_id", contract_id), ("snapshot_id", snapshot_id)]:
            if evidence.get(field) != expected:
                problems.append(f"evidence {field} mismatch")
        required = required_list(contract.get("required_checks"), "contract.required_checks")
        if not required:
            raise InvalidEvidence("at least one required check is required")
        checks = required_list(evidence.get("checks"), "evidence.checks")
        findings = required_list(evidence.get("findings"), "evidence.findings")
        required_index = {}
        observed_index = {}

        def required_check(item):
            item = required_dict(item, "required check")
            name = nonempty_str(item.get("name"), "required check name")
            command = nonempty_str(item.get("command"), "required command/procedure")
            method = choice(item.get("method"), METHODS, "required method")
            if method == "INFERENCE":
                raise InvalidEvidence("inference cannot verify a required criterion")
            if name in required_index:
                raise InvalidEvidence(f"duplicate required check: {name}")
            required_index[name] = (command, method)

        for item in required:
            inspect(lambda item=item: required_check(item))

        def observed_check(item):
            item = required_dict(item, "observed check")
            name = nonempty_str(item.get("name"), "observed check name")
            if name in observed_index:
                raise InvalidEvidence(f"duplicate observed check: {name}")
            observed_index[name] = item
            method = choice(item.get("method"), METHODS, "observed method")
            command = nonempty_str(item.get("command"), "observed command/procedure")
            result = choice(item.get("result"), RESULTS, "check result")
            nonempty_str(item.get("evidence"), "check evidence/reference")
            if item.get("snapshot_id") != snapshot_id:
                problems.append(f"stale check: {name}")
            if name in required_index and required_index[name] != (command, method):
                problems.append(f"wrong command/method for {name}")
            if method == "AUTOMATED":
                code = item.get("exit_code")
                if ("exit_code" in item and type(code) is not int) or (result in ("PASS", "FAIL") and type(code) is not int):
                    raise InvalidEvidence(f"invalid/missing exit_code for {name}")
                if (result == "PASS" and code != 0) or (result == "FAIL" and code == 0):
                    problems.append(f"contradictory result/exit_code for {name}")
            else:
                nonempty_str(item.get("observer"), "observer/source attribution")
                if "exit_code" in item:
                    raise InvalidEvidence("non-automated observations do not have an exit_code")
                if method == "INFERENCE" and result == "PASS":
                    problems.append("inference is not verified passing evidence")
            if name in required_index and result in ("BLOCKED", "UNVERIFIED"):
                problems.append(f"required check incomplete: {name} ({result})")

        for item in checks:
            inspect(lambda item=item: observed_check(item))
        for name in required_index:
            if name not in observed_index:
                problems.append(f"missing required check: {name}")

        seen_findings = set()

        def finding_record(item):
            item = required_dict(item, "finding")
            fid = nonempty_str(item.get("id"), "finding id")
            if fid in seen_findings:
                raise InvalidEvidence(f"duplicate finding: {fid}")
            seen_findings.add(fid)
            sha256(item.get("snapshot_id"), "original finding snapshot_id")
            choice(item.get("severity"), {"LOW", "MEDIUM", "HIGH", "CRITICAL"}, "severity")
            nonempty_str(item.get("criterion"), "finding criterion/risk")
            nonempty_str(item.get("evidence"), "original finding evidence")
            if type(item.get("mandatory")) is not bool:
                raise InvalidEvidence("finding.mandatory must be a boolean")
            disposition = choice(item.get("disposition"), DISPOSITIONS, "disposition")
            # Original snapshot stays intact; resolution evidence names the new one.
            if disposition == "FIXED":
                nonempty_str(item.get("fix_reference"), "fix reference")
                nonempty_str(item.get("verification"), "fix verification evidence")
                if item.get("fix_snapshot_id") != snapshot_id:
                    problems.append(f"stale/missing fix snapshot: {fid}")
            elif disposition == "NOT_APPLICABLE":
                nonempty_str(item.get("rationale"), "not-applicable rationale")
                if item.get("reviewed_snapshot_id") != snapshot_id:
                    problems.append(f"stale/missing not-applicable review: {fid}")
            elif disposition in ("DEFERRED", "ACCEPTED_RISK"):
                nonempty_str(item.get("rationale"), "disposition rationale")
                nonempty_str(item.get("owner_reference"), "owner authorization reference")
                if disposition == "DEFERRED":
                    nonempty_str(item.get("destination"), "deferral destination")
                if item["mandatory"]:
                    problems.append(f"mandatory finding not satisfied by {disposition}: {fid}")
                notes.append(f"{fid}: reported {disposition}; project-specific authorization not authenticated")
            elif disposition == "UNVERIFIED" and item["mandatory"]:
                problems.append(f"mandatory finding unverified: {fid}")
            elif disposition == "OPEN" and not item["mandatory"]:
                notes.append(f"optional suggestion still open: {fid}")

        for item in findings:
            inspect(lambda item=item: finding_record(item))

        def review_record():
            review = required_dict(evidence.get("review"), "review")
            for field, expected in [("contract_id", contract_id), ("snapshot_id", snapshot_id)]:
                if review.get(field) != expected:
                    problems.append(f"stale/missing review {field}")
            nonempty_str(review.get("reviewer"), "reviewer identity/reference")
            nonempty_str(review.get("evidence"), "review evidence/reference")
            if review.get("independent") is not True:
                problems.append("independent review not reported")
            conclusion = choice(review.get("conclusion"), {"READY_FOR_OWNER", "FAIL", "BLOCKED", "UNVERIFIED"}, "review conclusion")
            if conclusion in ("BLOCKED", "UNVERIFIED"):
                problems.append(f"review incomplete: {conclusion}")

        inspect(review_record)

        def owner_record():
            decision = required_dict(evidence.get("owner_decision"), "owner_decision (use status PENDING if absent)")
            status = choice(decision.get("status"), {"PENDING", "APPROVED", "REJECTED"}, "owner decision")
            if status == "PENDING":
                notes.append("owner decision pending; no approval is recorded")
                return
            nonempty_str(decision.get("owner"), "owner identity/reference")
            nonempty_str(decision.get("reference"), "actual owner decision reference")
            if decision.get("contract_id") != contract_id or decision.get("snapshot_id") != snapshot_id:
                problems.append("owner decision references a different contract/snapshot")
            notes.append(f"owner decision reported as {status}; authorization/identity not authenticated")

        inspect(owner_record)
    except (InvalidEvidence, ValueError, TypeError, KeyError, RecursionError, OverflowError) as exc:
        problems.append(f"invalid or inconsistent evidence: {exc}")
    if failures:
        return "FAIL", failures + problems + notes
    if problems:
        return "BLOCKED", problems + notes
    return "CONSISTENT_NOT_ATTESTED", notes + [
        "Reported records consistent only; no execution, inventory completeness, identity or approval authenticated"
    ]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("contract", type=Path)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("evidence", type=Path)
    args = parser.parse_args(argv)
    try:
        contract, snapshot, evidence = (load_record(path) for path in (args.contract, args.snapshot, args.evidence))
    except (OSError, ValueError, RecursionError, OverflowError) as exc:
        print(json.dumps({"status": "BLOCKED", "reasons": [f"Cannot read/parse input: {exc}"]}))
        return EXIT_CODES["BLOCKED"]
    status, reasons = evaluate(contract, snapshot, evidence)
    print(json.dumps({"status": status, "reasons": reasons}))
    return EXIT_CODES[status]


if __name__ == "__main__":
    raise SystemExit(main())

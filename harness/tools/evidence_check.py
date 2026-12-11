#!/usr/bin/env python3
"""Optional team evidence consistency checker (proposed record schema v2).

Read three explicitly selected, non-secret JSON records: TASK, SNAPSHOT, REVIEW.
This is not a test runner, GitLab/Jira integration, artifact verifier, permission
system or approval gate. Even exit 3 is not attestation. Legacy evidence records
require the historical checker and format; do not silently translate them.
See EVIDENCE_FORMAT.md for the matching optional serialization before adoption.
"""
import argparse
import hashlib
import json
import re
import stat
import os
import sys
from pathlib import Path

METHODS = {"AUTOMATED", "HUMAN_OBSERVED", "STATIC_INSPECTION", "REPORTED", "INFERENCE"}
TIERS = {"NOT_APPLICABLE", "DETERMINISTIC", "LOCAL_MODEL", "RISE_TARGET"}
SCHEMA_VERSION = 2
RESULTS = {"PASS", "FAIL", "BLOCKED", "UNVERIFIED"}
DISPOSITIONS = {"OPEN", "FIXED", "NOT_APPLICABLE", "DEFERRED", "ACCEPTED_RISK", "UNVERIFIED"}
EXIT_CODES = {"FAIL": 1, "BLOCKED": 2, "CONSISTENT_NOT_ATTESTED": 3}
USAGE_EXIT_CODE = 64


class InvalidEvidence(ValueError):
    pass


class EvidenceArgumentParser(argparse.ArgumentParser):
    def error(self, message):
        self.print_usage(sys.stderr)
        self.exit(USAGE_EXIT_CODE, f"{self.prog}: error: {message}\n")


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


def full_git_id(value, name):
    if not isinstance(value, str) or re.fullmatch(r"(?:[0-9a-f]{40}|[0-9a-f]{64})", value) is None:
        raise InvalidEvidence(f"{name} must be a full Git object ID")
    return value


def record_header(value, kind):
    value = required_dict(value, kind)
    if type(value.get("schema_version")) is not int or value["schema_version"] != SCHEMA_VERSION:
        raise InvalidEvidence(f"{kind} requires schema_version 2; legacy or unknown format unsupported")
    if value.get("record_type") != kind:
        raise InvalidEvidence(f"wrong record_type for {kind}")
    return value


def identity(value, name):
    # Compare declared stable human identifiers, not display-name aliases.
    return nonempty_str(value, name).strip().casefold()


def artifact_label(value):
    value = nonempty_str(value, "manifest path")
    if ("\\" in value or ":" in value or any(ord(c) < 32 or ord(c) == 127 for c in value)
            or any(part in ("", ".", "..") for part in value.split("/"))):
        raise InvalidEvidence("manifest path must be a normalized repository-relative label")
    # Labels only: never resolve or open a referenced artifact.
    return value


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
    # Only explicitly selected non-secret regular inputs. Caller remains
    # responsible for data classification; name checks are not a secret scanner.
    for part in path.parts:
        name = part.casefold()
        if (name in {".git", ".ssh", ".aws", ".secrets", ".env"}
                or name.startswith(".env.") or name.endswith((".pem", ".key"))):
            raise InvalidEvidence("protected input path")
    if path.is_symlink() or not path.is_file():
        raise InvalidEvidence("input must be a regular non-symlink file")
    # Avoid opening an unexpected FIFO/device on supported platforms. These
    # checks are best effort and do not provide adversarial path confinement.
    flags = os.O_RDONLY | getattr(os, "O_BINARY", 0) | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0)
    fd = os.open(path, flags)
    with os.fdopen(fd, "rb") as handle:
        if not stat.S_ISREG(os.fstat(handle.fileno()).st_mode):
            raise InvalidEvidence("input must be a regular file")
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
            nonzero_exit = type(exit_code) is int and exit_code != 0
            if check.get("result") == "FAIL" or nonzero_exit:
                detail = f" (exit {exit_code})" if nonzero_exit else ""
                failures.append(f"reported check FAILED: {check.get('name', index)}{detail}")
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


def evaluate(task_record, snapshot, evidence):
    """TASK, SNAPSHOT and REVIEW records. FAIL dominates BLOCKED, with both reasons retained."""
    failures = reported_failures(evidence)
    problems = []
    notes = []

    def inspect(action):
        try:
            action()
        except (ValueError, TypeError, KeyError, RecursionError, OverflowError) as exc:
            problems.append(f"invalid or inconsistent evidence: {exc}")

    try:
        task_record = record_header(task_record, "TASK")
        snapshot = record_header(snapshot, "SNAPSHOT")
        evidence = record_header(evidence, "REVIEW")
        if "snapshot_id" in task_record or "artifact_manifest" in task_record:
            raise InvalidEvidence("frozen TASK must not contain final snapshot_id/artifact_manifest")
        task = nonempty_str(task_record.get("task_id"), "TASK.task_id")
        full_git_id(task_record.get("baseline_commit"), "baseline_commit")
        nonempty_str(task_record.get("task_revision"), "task_revision")
        nonempty_str(task_record.get("authorization_reference"), "authorization_reference")
        implementer = identity(task_record.get("implementer"), "implementer identity")
        assigned_reviewer = identity(task_record.get("reviewer"), "assigned reviewer identity")
        if implementer == assigned_reviewer:
            problems.append("implementer and assigned reviewer are the same identity")
        criteria = required_list(task_record.get("criteria"), "TASK.criteria")
        if not criteria:
            raise InvalidEvidence("at least one original criterion is required")
        for criterion in criteria:
            nonempty_str(criterion, "criterion")
        if len(set(criteria)) != len(criteria):
            raise InvalidEvidence("duplicate criterion")
        task_record_id = record_digest(task_record)
        if "snapshot_id" in snapshot:
            raise InvalidEvidence("snapshot payload must not contain its own snapshot_id")
        if snapshot.get("task_id") != task or snapshot.get("task_record_id") != task_record_id:
            raise InvalidEvidence("snapshot TASK identity/digest mismatch")
        full_git_id(snapshot.get("candidate_commit"), "candidate_commit")
        nonempty_str(snapshot.get("candidate_reference"), "candidate build/diff reference")
        inventory = required_dict(snapshot.get("artifact_manifest"), "snapshot.artifact_manifest")
        if not inventory:
            raise InvalidEvidence("snapshot artifact_manifest must be nonempty")
        for path, digest in inventory.items():
            artifact_label(path)
            sha256(digest, "artifact digest")
        snapshot_id = record_digest(snapshot)
        for field, expected in [("task_id", task), ("task_record_id", task_record_id), ("snapshot_id", snapshot_id)]:
            if evidence.get(field) != expected:
                problems.append(f"evidence {field} mismatch")
        required = required_list(task_record.get("required_checks"), "TASK.required_checks")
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
            tier = choice(item.get("tier"), TIERS, "required evidence tier")
            criterion = nonempty_str(item.get("criterion"), "required criterion reference")
            if criterion not in criteria:
                raise InvalidEvidence("required check references an unknown criterion")
            required_index[name] = (command, method, tier, criterion)

        for item in required:
            inspect(lambda item=item: required_check(item))

        covered = {entry[3] for entry in required_index.values()}
        if any(criterion not in covered for criterion in criteria):
            problems.append("one or more TASK criteria have no required check")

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
            tier = choice(item.get("tier"), TIERS, "observed evidence tier")
            criterion = nonempty_str(item.get("criterion"), "observed criterion reference")
            if name in required_index:
                expected_command, expected_method, expected_tier, expected_criterion = required_index[name]
                if (command, method) != (expected_command, expected_method):
                    problems.append(f"wrong command/method for {name}")
                if tier != expected_tier:
                    problems.append(f"wrong evidence tier for {name}")
                if criterion != expected_criterion:
                    problems.append(f"wrong criterion reference for {name}")
            if method == "AUTOMATED":
                code = item.get("exit_code")
                if ("exit_code" in item and type(code) is not int) or (result in ("PASS", "FAIL") and type(code) is not int):
                    raise InvalidEvidence(f"invalid/missing exit_code for {name}")
                if result in ("BLOCKED", "UNVERIFIED") and "blocker" in item:
                    nonempty_str(item["blocker"], "infrastructure/permission blocker evidence")
                    notes.append(f"reported infrastructure/permission blocker: {name}")
                if result in ("BLOCKED", "UNVERIFIED") and "exit_code" in item:
                    problems.append(f"{result.lower()} check has a recorded exit_code: {name}")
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
                nonempty_str(item.get("authority_reference"), "applicable authority reference")
                if disposition == "DEFERRED":
                    nonempty_str(item.get("destination"), "deferral destination")
                if item["mandatory"]:
                    problems.append(f"mandatory finding not satisfied by {disposition}: {fid}")
                # A nonmandatory risk decision still needs human review. The checker
                # cannot establish that the cited authority may accept a severe risk.
                if item["severity"] in ("HIGH", "CRITICAL"):
                    problems.append(f"severe finding requires separate authority review: {fid}")
                notes.append(f"{fid}: reported {disposition}; project-specific authorization not authenticated")
            elif disposition == "UNVERIFIED" and (item["mandatory"] or item["severity"] in ("HIGH", "CRITICAL")):
                problems.append(f"mandatory/severe finding unverified: {fid}")
            elif disposition == "OPEN" and not item["mandatory"]:
                notes.append(f"optional suggestion still open: {fid}")

        for item in findings:
            inspect(lambda item=item: finding_record(item))

        def review_record():
            review = required_dict(evidence.get("review"), "review")
            for field, expected in [("task_record_id", task_record_id), ("snapshot_id", snapshot_id)]:
                if review.get(field) != expected:
                    problems.append(f"stale/missing review {field}")
            reviewer = identity(review.get("reviewer"), "reviewer identity/reference")
            if review.get("reviewer_kind") != "HUMAN":
                problems.append("mandatory human peer review not reported")
            if reviewer == implementer:
                problems.append("self-review is not permitted")
            if reviewer != assigned_reviewer:
                problems.append("reviewer differs from TASK reviewer; record authorized reassignment")
            nonempty_str(review.get("evidence"), "review evidence/reference")
            if review.get("independent") is not True:
                problems.append("independent review not reported")
            conclusion = choice(review.get("conclusion"), {"PASS", "FAIL", "BLOCKED", "UNVERIFIED"}, "review conclusion")
            if conclusion in ("BLOCKED", "UNVERIFIED"):
                problems.append(f"review incomplete: {conclusion}")

        inspect(review_record)

        def team_record():
            decision = required_dict(evidence.get("team_decision"), "team_decision (use status PENDING if absent)")
            status = choice(decision.get("status"), {"PENDING", "APPROVED", "REJECTED"}, "team decision")
            if status == "PENDING":
                notes.append("team decision pending; no approval is recorded")
                return
            authority = identity(decision.get("authority"), "decision authority/reference")
            nonempty_str(decision.get("reference"), "actual team decision reference")
            if decision.get("task_record_id") != task_record_id or decision.get("snapshot_id") != snapshot_id:
                problems.append("team decision references a different TASK/SNAPSHOT")
            if status == "REJECTED":
                problems.append("team decision reports rejection; no acceptance established")
            elif authority == implementer:
                problems.append("individual implementer self-approval is not a collective team decision")
            notes.append(f"team decision reported as {status}; authorization/identity not authenticated")

        inspect(team_record)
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
    parser = EvidenceArgumentParser(description=__doc__)
    parser.add_argument("task_record", type=Path, help="safe TASK JSON record")
    parser.add_argument("snapshot", type=Path, help="safe SNAPSHOT JSON record")
    parser.add_argument("evidence", type=Path, help="safe REVIEW JSON record")
    args = parser.parse_args(argv)
    records = []
    parse_problems = []
    for kind, path in zip(("TASK", "SNAPSHOT", "REVIEW"), (args.task_record, args.snapshot, args.evidence)):
        try:
            records.append(load_record(path))
        except (OSError, ValueError, RecursionError, OverflowError) as exc:
            records.append(None)
            # Do not echo paths or arbitrary JSON key names from malformed files.
            detail = "duplicate JSON key" if isinstance(exc, InvalidEvidence) and str(exc).startswith("duplicate JSON key:") else type(exc).__name__
            parse_problems.append(f"Cannot read/parse {kind}: {detail}")
    status, reasons = evaluate(*records)
    if parse_problems:
        reasons.extend(parse_problems)
        if status != "FAIL":
            status = "BLOCKED"
    print(json.dumps({"status": status, "reasons": reasons}))
    return EXIT_CODES[status]


if __name__ == "__main__":
    raise SystemExit(main())

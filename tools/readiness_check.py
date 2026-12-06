#!/usr/bin/env python3
"""Validate and summarize function-level PQC readiness evidence."""

import argparse
import json
import sys
from collections import Counter
from datetime import date
from pathlib import Path

SCHEMA_VERSION = "1.0"
FUNCTIONS = {
    "key_exchange",
    "public_key_encryption",
    "encryption_at_rest",
    "signature",
}
CLASSIFICATIONS = {"vulnerable", "hybrid", "post_quantum", "unknown"}
DEPLOYMENT_STATES = {"planned", "supported", "enabled", "operational", "retired"}
EVIDENCE_KINDS = {
    "stated",
    "code",
    "live_observation",
    "known_answer_test",
    "negative_test",
    "interoperability_test",
    "performance_test",
    "independent_review",
}
RESULTS = {"pass", "fail", "not_applicable"}
CRITICALITY = {"high", "medium", "low", "unknown"}
DATA_LIFETIMES = {"ephemeral", "short", "medium", "long", "unknown", "not_applicable"}
PQC_CLASSIFICATIONS = {"hybrid", "post_quantum"}
REQUIRED_PQC_TESTS = {
    "known_answer_test": "final-standard known-answer evidence",
    "negative_test": "negative/fallback evidence",
    "interoperability_test": "interoperability evidence",
}
FORBIDDEN_KEYS = {
    "private_key",
    "private-key",
    "password",
    "secret",
    "token",
    "api_key",
    "apikey",
    "privatekey",
    "shared_secret",
    "shared-secret",
    "sharedsecret",
    "session_key",
    "session-key",
    "sessionkey",
    "keylog",
    "decrypted_payload",
}


class AssessmentError(ValueError):
    pass


def require(mapping, field, context):
    if field not in mapping or mapping[field] in (None, ""):
        raise AssessmentError(f"{context}: missing required field '{field}'")
    return mapping[field]


def parse_date(value, context):
    try:
        return date.fromisoformat(value)
    except (TypeError, ValueError) as error:
        raise AssessmentError(f"{context}: expected YYYY-MM-DD, got {value!r}") from error


def reject_secret_fields(value, path="assessment"):
    if isinstance(value, dict):
        for key, child in value.items():
            normalized = str(key).lower()
            if normalized in FORBIDDEN_KEYS:
                raise AssessmentError(f"{path}.{key}: secret-bearing fields are not accepted")
            reject_secret_fields(child, f"{path}.{key}")
    elif isinstance(value, list):
        for index, child in enumerate(value):
            reject_secret_fields(child, f"{path}[{index}]")


def passing_evidence(use, kind, assessment_date):
    return [
        item
        for item in use["evidence"]
        if item["kind"] == kind
        and item["result"] == "pass"
        and (not item.get("valid_until") or item["valid_until"] >= assessment_date.isoformat())
    ]


def assess_use(use, assessment_date):
    gaps = []
    live_matches = []
    expired = []

    for item in use["evidence"]:
        if item["result"] == "fail":
            gaps.append(f"failed {item['kind']} evidence: {item['source']}")
        if item.get("valid_until") and item["valid_until"] < assessment_date.isoformat():
            expired.append(item["source"])

    if expired:
        gaps.append("expired evidence: " + ", ".join(expired))

    if use["classification"] in PQC_CLASSIFICATIONS:
        for item in passing_evidence(use, "live_observation", assessment_date):
            if item.get("observed_algorithm") == use["algorithm"]:
                live_matches.append(item)
        if not live_matches:
            gaps.append("no current passing live observation matches the claimed PQC/hybrid algorithm")
        for kind, description in REQUIRED_PQC_TESTS.items():
            if not passing_evidence(use, kind, assessment_date):
                gaps.append(f"missing current passing {description}")
    elif use["classification"] == "vulnerable":
        gaps.append("quantum-vulnerable public-key use remains; migration is still required")
    else:
        gaps.append("cryptographic classification is unknown; validation is required")

    mismatches = [
        item["observed_algorithm"]
        for item in passing_evidence(use, "live_observation", assessment_date)
        if item.get("observed_algorithm") != use["algorithm"]
    ]
    if mismatches:
        gaps.append("live observation differs from claimed algorithm: " + ", ".join(mismatches))

    return {
        "use_id": use["use_id"],
        "function": use["function"],
        "algorithm": use["algorithm"],
        "classification": use["classification"],
        "deployment_state": use["deployment_state"],
        "pqc_operationally_observed": bool(live_matches),
        "verification": {
            kind: bool(passing_evidence(use, kind, assessment_date))
            for kind in REQUIRED_PQC_TESTS
        },
        "evidence_count": len(use["evidence"]),
        "gaps": gaps,
    }


def assess(data):
    if not isinstance(data, dict):
        raise AssessmentError("Top-level JSON value must be an object")
    reject_secret_fields(data)
    if require(data, "schema_version", "assessment") != SCHEMA_VERSION:
        raise AssessmentError(f"Unsupported schema_version; expected {SCHEMA_VERSION}")
    require(data, "organization", "assessment")
    require(data, "scope", "assessment")
    assessment_date = parse_date(require(data, "assessment_date", "assessment"), "assessment_date")
    systems = require(data, "systems", "assessment")
    if not isinstance(systems, list) or not systems:
        raise AssessmentError("assessment.systems must be a non-empty array")

    system_results = []
    seen_systems = set()
    seen_uses = set()
    classification_counts = Counter()

    for system in systems:
        if not isinstance(system, dict):
            raise AssessmentError("Every system must be an object")
        system_id = require(system, "system_id", "system")
        context = f"system {system_id}"
        if system_id in seen_systems:
            raise AssessmentError(f"Duplicate system_id '{system_id}'")
        seen_systems.add(system_id)
        for field in ("name", "owner", "environment"):
            require(system, field, context)
        if require(system, "criticality", context) not in CRITICALITY:
            raise AssessmentError(f"{context}: invalid criticality")
        if require(system, "data_lifetime", context) not in DATA_LIFETIMES:
            raise AssessmentError(f"{context}: invalid data_lifetime")
        uses = require(system, "uses", context)
        if not isinstance(uses, list) or not uses:
            raise AssessmentError(f"{context}: uses must be a non-empty array")

        use_results = []
        for use in uses:
            if not isinstance(use, dict):
                raise AssessmentError(f"{context}: every use must be an object")
            use_id = require(use, "use_id", context)
            use_context = f"{context}, use {use_id}"
            if use_id in seen_uses:
                raise AssessmentError(f"Duplicate use_id '{use_id}'")
            seen_uses.add(use_id)
            if require(use, "function", use_context) not in FUNCTIONS:
                raise AssessmentError(f"{use_context}: invalid function")
            for field in ("protocol", "algorithm", "target"):
                require(use, field, use_context)
            classification = require(use, "classification", use_context)
            if classification not in CLASSIFICATIONS:
                raise AssessmentError(f"{use_context}: invalid classification")
            if require(use, "deployment_state", use_context) not in DEPLOYMENT_STATES:
                raise AssessmentError(f"{use_context}: invalid deployment_state")
            evidence = require(use, "evidence", use_context)
            if not isinstance(evidence, list):
                raise AssessmentError(f"{use_context}: evidence must be an array")
            for index, item in enumerate(evidence):
                evidence_context = f"{use_context}, evidence[{index}]"
                if not isinstance(item, dict):
                    raise AssessmentError(f"{evidence_context}: expected an object")
                if require(item, "kind", evidence_context) not in EVIDENCE_KINDS:
                    raise AssessmentError(f"{evidence_context}: invalid kind")
                require(item, "source", evidence_context)
                parse_date(require(item, "observed_at", evidence_context), evidence_context)
                if require(item, "result", evidence_context) not in RESULTS:
                    raise AssessmentError(f"{evidence_context}: invalid result")
                if item.get("valid_until"):
                    parse_date(item["valid_until"], evidence_context)
                if item["kind"] == "live_observation":
                    require(item, "observed_algorithm", evidence_context)

            result = assess_use(use, assessment_date)
            classification_counts[classification] += 1
            use_results.append(result)

        all_pqc = all(use["classification"] in PQC_CLASSIFICATIONS for use in uses)
        all_observed = all(result["pqc_operationally_observed"] for result in use_results)
        all_verified = all(
            all(result["verification"].values()) for result in use_results
        )
        no_gaps = all(not result["gaps"] for result in use_results)
        system_results.append({
            "system_id": system_id,
            "name": system["name"],
            "environment": system["environment"],
            "all_recorded_uses_pqc_or_hybrid": all_pqc,
            "all_recorded_pqc_uses_operationally_observed": all_pqc and all_observed,
            "all_recorded_pqc_uses_test_complete": all_pqc and all_verified,
            "fully_post_quantum_for_recorded_scope": all_pqc and all_observed and all_verified and no_gaps,
            "uses": use_results,
        })

    gap_count = sum(
        len(use["gaps"])
        for system in system_results
        for use in system["uses"]
    )
    return {
        "schema_version": SCHEMA_VERSION,
        "organization": data["organization"],
        "assessment_date": data["assessment_date"],
        "scope": data["scope"],
        "assessment_only": True,
        "summary": {
            "systems": len(system_results),
            "cryptographic_uses": len(seen_uses),
            "classifications": dict(sorted(classification_counts.items())),
            "systems_fully_post_quantum_for_recorded_scope": sum(
                system["fully_post_quantum_for_recorded_scope"] for system in system_results
            ),
            "open_gaps": gap_count,
        },
        "systems": system_results,
        "limitations": [
            "Only supplied records are assessed; inventory completeness is not independently proven.",
            "Operational observation and test evidence do not establish legal or regulatory compliance.",
            "Hybrid and post-quantum functions are reported separately; no organization-wide security guarantee is made.",
            "Evidence without valid_until has no automated expiry check; apply the organization's freshness policy.",
        ],
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("assessment", type=Path, help="Assessment JSON file")
    parser.add_argument("--output", type=Path, help="Write the JSON report to this path")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit 1 when migration, evidence, or verification gaps remain",
    )
    args = parser.parse_args(argv)

    try:
        with args.assessment.open(encoding="utf-8") as handle:
            data = json.load(handle)
        report = assess(data)
    except (OSError, json.JSONDecodeError, AssessmentError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2

    rendered = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        try:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(rendered, encoding="utf-8")
        except OSError as error:
            print(f"error: cannot write report: {error}", file=sys.stderr)
            return 2
    else:
        print(rendered, end="")

    if args.strict and report["summary"]["open_gaps"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Observe one authorized TLS 1.3 hybrid connection with OpenSSL 3.5+."""

import argparse
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

SUPPORTED_GROUPS = (
    "X25519MLKEM768",
    "SecP256r1MLKEM768",
    "SecP384r1MLKEM1024",
)
HOSTNAME = re.compile(r"^(?=.{1,253}$)[A-Za-z0-9](?:[A-Za-z0-9.-]*[A-Za-z0-9])?$")


def openssl_version_supported(version_output):
    match = re.match(r"^OpenSSL\s+(\d+)\.(\d+)(?:\.(\d+))?\b", version_output.strip())
    if not match:
        return False
    major, minor = int(match.group(1)), int(match.group(2))
    return (major, minor) >= (3, 5)


def build_command(openssl, hostname, port, group):
    return [
        openssl,
        "s_client",
        "-connect", f"{hostname}:{port}",
        "-servername", hostname,
        "-tls1_3",
        "-groups", group,
        "-verify_return_error",
        "-verify_hostname", hostname,
        "-brief",
        "-no-interactive",
    ]


def parse_output(output):
    patterns = {
        "protocol_version": r"^Protocol version:\s*(\S+)\s*$",
        "cipher_suite": r"^Ciphersuite:\s*(\S+)\s*$",
        "negotiated_group": r"^Negotiated TLS1\.3 group:\s*(\S+)\s*$",
        "certificate_verification": r"^Verification:\s*(.+?)\s*$",
        "verified_hostname": r"^Verified peername:\s*(.+?)\s*$",
    }
    parsed = {}
    for field, pattern in patterns.items():
        match = re.search(pattern, output, re.MULTILINE)
        parsed[field] = match.group(1) if match else None
    return parsed


def run_command(command, timeout):
    return subprocess.run(
        command,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        timeout=timeout,
        check=False,
    )


def probe(hostname, port, group, openssl, timeout):
    report = {
        "schema_version": "1.0",
        "evidence_kind": "live_observation",
        "target": {"hostname": hostname, "port": port},
        "expected_group": group,
        "observed_at": datetime.now(timezone.utc).isoformat(),
        "result": "fail",
        "scope": "One TLS connection from this client and network path; no other systems are covered",
    }
    try:
        version_result = run_command([openssl, "version"], min(timeout, 10))
    except FileNotFoundError:
        report["error_category"] = "openssl_not_found"
        return report
    except (OSError, subprocess.TimeoutExpired):
        report["error_category"] = "openssl_version_failed"
        return report

    version = version_result.stdout.strip()
    report["openssl_version"] = version
    if version_result.returncode != 0 or not openssl_version_supported(version):
        report["error_category"] = "openssl_3_5_or_later_required"
        return report

    try:
        result = run_command(build_command(openssl, hostname, port, group), timeout)
    except subprocess.TimeoutExpired:
        report["error_category"] = "handshake_timeout"
        return report
    except OSError:
        report["error_category"] = "handshake_execution_failed"
        return report

    report.update(parse_output(result.stdout))
    report["openssl_return_code"] = result.returncode

    required_fields = (
        "protocol_version",
        "negotiated_group",
        "certificate_verification",
        "verified_hostname",
    )
    if any(report.get(field) is None for field in required_fields):
        report["error_category"] = "evidence_parse_failed"
        return report

    checks = {
        "tls_1_3": report["protocol_version"] == "TLSv1.3",
        "expected_group": report["negotiated_group"] == group,
        "certificate_valid": report["certificate_verification"] == "OK",
        "hostname_valid": report["verified_hostname"] == hostname,
        "clean_exit": result.returncode == 0,
    }
    report["checks"] = checks
    if all(checks.values()):
        report["result"] = "pass"
        report["observed_algorithm"] = report["negotiated_group"]
    else:
        report["error_category"] = "policy_or_authentication_mismatch"
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="Use only on an endpoint you own or are explicitly authorized to test.",
    )
    parser.add_argument("hostname", help="DNS hostname; not an address range or URL")
    parser.add_argument("--port", type=int, default=443)
    parser.add_argument("--group", choices=SUPPORTED_GROUPS, default="X25519MLKEM768")
    parser.add_argument("--openssl", default="openssl", help="OpenSSL 3.5+ executable path")
    parser.add_argument("--timeout", type=int, default=20, help="Connection timeout in seconds")
    parser.add_argument("--output", type=Path, help="Write sanitized JSON evidence to this path")
    args = parser.parse_args(argv)

    if not HOSTNAME.match(args.hostname) or ".." in args.hostname:
        parser.error("hostname must be a valid DNS hostname without a scheme, path, or whitespace")
    if not 1 <= args.port <= 65535:
        parser.error("port must be between 1 and 65535")
    if not 1 <= args.timeout <= 120:
        parser.error("timeout must be between 1 and 120 seconds")

    report = probe(args.hostname, args.port, args.group, args.openssl, args.timeout)
    report["authentication_and_protocol_note"] = (
        "This observation covers key establishment and the authentication result only; "
        "inspect the certificate signature algorithms separately."
    )
    rendered = json.dumps(report, indent=2) + "\n"
    if args.output:
        try:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(rendered, encoding="utf-8")
        except OSError as error:
            print(f"error: cannot write evidence: {error}", file=sys.stderr)
            return 2
    else:
        print(rendered, end="")
    return 0 if report["result"] == "pass" else 1


if __name__ == "__main__":
    sys.exit(main())

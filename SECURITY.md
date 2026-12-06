# Security and responsible disclosure

This repository contains guidance and test tooling, not a cryptographic implementation. It must never be used to collect or publish secret cryptographic material.

## Report a problem

Use GitHub’s private vulnerability-reporting or security-advisory channel for this repository when available. If it is not enabled, contact the repository owner through their GitHub profile without including secret values or a sensitive cryptographic inventory.

Report:

- unsafe test behavior or missing safety controls;
- incorrect cryptographic claims or obsolete standard references;
- evidence records that could expose secrets;
- probe or readiness-tool validation errors;
- inaccurate or inaccessible visual labels.

Do not open a public issue containing private keys, tokens, passwords, shared/session secrets, decrypted traffic, or sensitive customer/system details. If secret material was committed, identify only its location; do not reproduce the value.

## Testing boundary

The TLS probe makes one connection to one explicitly named endpoint. Use it only on systems you own or are explicitly authorized to test. Downgrade, malformed-input, replay, load, and recovery tests belong in an authorized isolated environment with a rollback plan. Obtain additional safety approval for OT and other availability-sensitive environments.

## Assurance boundary

Passing repository tests demonstrates the tools’ tested behavior only. It does not validate a cryptographic algorithm, certify a module, prove a live deployment, or establish compliance.

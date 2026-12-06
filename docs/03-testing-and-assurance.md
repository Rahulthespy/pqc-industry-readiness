# Testing, red-team validation, and continuous self-testing

The objective is not to prove that a quantum computer can break the old system. It is to demonstrate that the migrated system uses the intended final-standard algorithms, rejects unauthorized behavior, interoperates safely, and continues to produce current evidence.

![PQC validation flow](../assets/pqc-validation-flow.jpg)

## 1. Authorization and evidence safety

Before testing:

- name the system owner, written authorization, scope, environment, time window, and rollback owner;
- reproduce production configuration in a staging environment wherever possible;
- prohibit address-range/port scanning and any endpoint not explicitly in scope;
- use one read-only handshake for observation unless the test plan authorizes more;
- keep downgrade, malformed-input, replay, stress, and availability tests in an isolated authorized lab;
- obtain additional safety approval for OT, medical, industrial, or other availability-sensitive systems;
- never collect private keys, secret shared values, session keys, tokens, passwords, or decrypted application data;
- store only public algorithm names, public-key/certificate identifiers, versions, timestamps, and test outcomes;
- keep organization-specific inventories confidential because they reveal cryptographic weaknesses.

A vendor statement is `stated` evidence. Configuration/source review is `code` evidence. A running negotiation is `live` evidence. None should be mislabeled as another.

## 2. The five assurance layers

| Layer | Question | Minimum methods | Passing evidence |
| --- | --- | --- | --- |
| Algorithm conformance | Does the implementation compute the final standard correctly? | Final-standard known-answer tests (KATs), ACVP/CAVP evidence as applicable, key consistency tests | Reproducible vector results tied to implementation and version |
| Protocol correctness | Does the protocol encode, negotiate, and combine algorithms as specified? | Protocol test vectors, transcript/message inspection, strict parser tests | Exact standard identifiers and correct success/failure behavior |
| Integration and interoperability | Do real clients, servers, middleboxes, HSMs, KMS, PKI, and stored formats work together? | Version matrix, legacy peers, resumption, failover, backup/restore, size/latency tests | Test matrix with environment, versions, and outcomes |
| Security and downgrade resistance | Can an attacker or misconfiguration cause an unapproved classical-only or malformed path? | Authorized downgrade/fallback, mutation, truncation, replay/state, and policy-bypass tests | Expected rejection or an explicitly approved, logged fallback |
| Operational assurance | Is the approved state still in use after deployment and change? | Startup/periodic self-tests, synthetic transactions, runtime inventory, drift alerts | Fresh signed/integrity-protected evidence and actionable alerts |

Passing one layer does not pass the others. In particular, a KAT does not prove that a live service negotiates PQC, and a live hybrid handshake does not prove that the cryptographic module is validated.

## 3. Algorithm and module validation

### Known-answer and consistency tests

For each exact implementation and parameter set:

1. obtain vectors from the final standard, the relevant IETF profile, or the NIST ACVP ecosystem;
2. test key generation, encapsulation/decapsulation or sign/verify as applicable;
3. exercise deterministic vectors and randomized round trips;
4. reject modified ciphertexts, signatures, public keys, encodings, and parameter combinations;
5. test import/export and seed/expanded-key consistency where the format supports both;
6. verify failure behavior and ensure logs contain no secret values;
7. retain vector source, test harness version, library/provider version, result digest, and timestamp.

The [NIST ACVP-Server project](https://github.com/usnistgov/ACVP-Server) includes the protocol/server resources and generated test-vector material. Use the algorithm registration and revision appropriate to the implementation; do not treat a random vector file as evidence for a different parameter set or a pre-standard algorithm.

For X.509 private-key formats, [RFC 9881](https://www.rfc-editor.org/rfc/rfc9881.html) and [RFC 9935](https://www.rfc-editor.org/rfc/rfc9935.html) include consistency-testing guidance and examples. For KEM behavior and combination, follow [NIST SP 800-227](https://csrc.nist.gov/pubs/sp/800/227/final).

### Algorithm validation is not module validation

Where FIPS 140-3 or another validated-module requirement applies:

- check the exact module name, version, operating environment, approved mode, algorithm, and certificate scope;
- use the [CMVP validated-modules records](https://csrc.nist.gov/projects/cryptographic-module-validation-program/validated-modules), not a vendor screenshot alone;
- confirm that the deployed configuration matches the validated security policy;
- retain required pre-operational and conditional self-test evidence;
- do not claim that an ACVP algorithm certificate alone validates the whole product or deployment.

[FIPS 140-3 documentation](https://csrc.nist.gov/projects/cryptographic-module-validation-program/fips-140-3-standards) explains the CMVP, ISO/IEC 19790 and ISO/IEC 24759 relationship, derived tests, security-policy requirements, and independent laboratory process.

### Specialized review

Side-channel resistance, fault injection, constant-time behavior, random-number-generator health, and hardware security require specialist methods. Ordinary functional tests cannot certify these properties.

## 4. Test matrix

Use stable identifiers so results can be linked to inventory records and releases.

| ID | Test | Expected result |
| --- | --- | --- |
| CONF-01 | Run final-standard KATs for every selected parameter set | Exact expected outputs; no skipped cases silently counted as passes |
| CONF-02 | Mutate ciphertext/signature/public key and encodings | Rejection or specified implicit rejection behavior; no crash or secret disclosure |
| CONF-03 | Import/export supported key formats and restore lab keys | Correct consistency checks; no one-time-key reuse for stateful signatures |
| PROT-01 | Negotiate TLS 1.3 with one RFC 10024 group | Expected hybrid group and valid certificate/hostname authentication |
| PROT-02 | Negotiate SSH using one RFC 10042 method | Expected method; host/user authentication recorded separately |
| PROT-03 | Verify ML-DSA JOSE/COSE or X.509 objects | Exact registered identifiers, keys, chain/policy, and strict parsing |
| NEG-01 | Offer classical-only groups/algorithms | Allowed only if policy explicitly permits; event logged and attributable |
| NEG-02 | Attempt to remove the PQ component or force an older protocol | Handshake/verification fails when hybrid/PQ-only is required |
| NEG-03 | Supply truncated, oversized, malformed, or wrong-parameter inputs | Safe rejection within time/memory budget; no undefined behavior |
| NEG-04 | Reuse/resume sessions across changed policy | No bypass of the current approved cryptographic policy |
| STATE-01 | Clone/restore/cluster a stateful LMS/XMSS signer in a lab | State mechanism prevents one-time-key reuse; unsafe operation is blocked |
| INT-01 | Exercise the agreed client/server/library/proxy matrix | Every supported combination meets policy or has a documented exception |
| INT-02 | Test legacy readers, archived data, delayed verification, and offline devices | No unreadable data or bypass; migration order remains valid |
| PERF-01 | Measure handshake, object size, latency, CPU, memory, storage, and throughput | Within approved budgets at representative scale |
| OPS-01 | Restart the service and run startup self-tests | Failure enters the defined safe state and alerts the owner |
| OPS-02 | Change provider/version/configuration in staging | Drift detected; new evidence bound to the changed version |
| OPS-03 | Revoke test access to a required evidence source | Stale/unknown state reported rather than assumed healthy |

Record `not applicable` with a reason; never silently omit a failed or unsupported case.

## 5. Observe TLS 1.3 hybrid key establishment

OpenSSL 3.5 added ML-KEM and hybrid ECDH/PQ TLS group support. See the [OpenSSL group API history](https://www.openssl.org/docs/manmaster/man3/SSL_get_shared_group.html) and [`openssl list`](https://docs.openssl.org/3.5/man1/openssl-list/).

### Inventory local capability

```bash
openssl version
openssl list -providers
openssl list -kem-algorithms
openssl list -signature-algorithms
openssl list -all-tls-groups -tls1_3
```

Capability output proves local availability only. It says nothing about the peer or the next connection.

### One authenticated observation

```bash
openssl s_client \
  -connect api.example.com:443 \
  -servername api.example.com \
  -tls1_3 \
  -groups X25519MLKEM768 \
  -verify_return_error \
  -verify_hostname api.example.com \
  -brief -no-interactive </dev/null
```

Expected diagnostic fields include TLS 1.3, the negotiated group, successful verification, and the verified hostname. The exact formatting can vary; fail closed if the evidence cannot be parsed.

The repository wrapper performs this single-endpoint check and emits sanitized JSON:

```bash
python3 tools/tls_pqc_probe.py api.example.com \
  --group X25519MLKEM768 \
  --output evidence/tls-api-example.json
```

Use `SecP256r1MLKEM768` or `SecP384r1MLKEM1024` only when the approved policy and both peers support them. OpenSSL also has implementation-specific options and later vulnerability fixes; test the pinned version and review its current security guidance rather than assuming every 3.5 build behaves identically.

### Inspect authentication separately

Use the product’s certificate inspection and validation path to record:

- leaf/public-key signature algorithm;
- issuer signature algorithms through the chain;
- trust-anchor distribution and version;
- hostname, validity, chain, revocation/status, and policy results;
- client authentication where used.

Do not use `-keylogfile` for this repository’s evidence collection: it exports TLS secrets and is unnecessary for identifying the negotiated group.

### Negative and fallback tests

In an authorized lab, run separate connection attempts with:

- a classical-only group list;
- the hybrid component removed from the client offer;
- TLS limited to 1.2 where policy requires TLS 1.3;
- an obsolete pre-standard Kyber group identifier;
- altered preference/order or a proxy that reproduces suspected fallback.

Evaluate each against policy. During migration, a classical fallback may be intentionally allowed; that is an exception to measure, not an automatic test harness failure. For a hybrid/PQ-only policy, any classical success is a failure.

## 6. Red-team validation workflow

1. **Threat-model the migration claim.** Identify key establishment, authentication, signing, stored data, and trust anchors separately.
2. **Collect stated and code evidence.** Record vendor claims, source/configuration, dependencies, versions, and expected policy.
3. **Observe one live transaction.** Capture only public protocol metadata and certificate/verification results.
4. **Reproduce independently.** Use a second client/library or independent tester where practical.
5. **Attempt authorized negative paths.** Classical-only, downgrade, wrong algorithm, malformed input, replay/resumption, and state restoration as applicable.
6. **Test operational change.** Restart, restore, deploy an updated provider, expire evidence, and simulate loss of telemetry.
7. **Map results to the inventory.** Every unexpected classical path becomes an owned finding with severity, evidence, remediation, and expiry.
8. **Retest after correction.** A red-team screenshot without a reproducible record and remediation link is incomplete.

### What red-team evidence can and cannot say

A successful observation supports: “At this time, from this client and network path, this endpoint negotiated the named group and passed this authentication check.”

It does not prove:

- every cluster node or client uses PQC;
- the certificate chain is post-quantum;
- all stored data has migrated;
- the implementation is free of side channels;
- the module is FIPS 140-3 validated;
- the organization is compliant with any law or framework.

## 7. Continuous self-testing mechanism

Implement self-tests as a versioned service or library with four planes.

### A. Startup tests

- loaded providers and library versions match the approved build manifest;
- required algorithm names and protocol profiles are available;
- configured allow-lists and fallback policy match approved policy;
- final-standard KATs and module-required pre-operational tests pass;
- key/certificates pass public consistency and chain checks without printing secret material;
- monitoring and evidence storage are available.

Failure behavior must be defined: stop startup, disable only the affected function, or enter an explicitly approved degraded mode. Silent classical fallback is not an acceptable self-test response.

### B. Periodic runtime tests

- run lightweight synthetic hybrid negotiations or signature verifications at an approved rate;
- check negotiated algorithm and authentication result against current policy;
- compare observed state with the inventory/CBOM and approved build;
- test evidence freshness and alert delivery;
- avoid load or unsafe mutation tests in production.

### C. CI/CD tests

- KATs and negative vectors for every changed implementation;
- cross-provider/client interoperability matrix;
- strict parser and wrong-parameter tests;
- packet/object size and performance budgets;
- static checks for prohibited pre-standard or unapproved identifiers;
- signed build provenance and a reviewed algorithm inventory diff;
- no bypass or skip without a labelled, approved reason.

### D. Independent and recovery tests

- periodic red-team reproduction on representative paths;
- restore from backup and disaster-recovery tests;
- explicit LMS/XMSS state-safety tests in isolated clones;
- emergency algorithm-disable/change exercise using approved crypto-agility controls;
- annual or trigger-based standards/vendor/validation review.

### Minimal evidence record

```json
{
  "schema_version": "1.0",
  "test_id": "PROT-01",
  "asset_id": "example-api-key-establishment",
  "environment": "staging",
  "result": "pass",
  "expected_algorithm": "X25519MLKEM768",
  "observed_algorithm": "X25519MLKEM768",
  "protocol": "TLS 1.3",
  "client_version": "record the exact client/library version",
  "server_version": "record the exact server/library version or unknown",
  "authentication_result": "pass",
  "observed_at": "2026-12-06T00:00:00Z",
  "evidence_source": "sanitized tool output or approved evidence store",
  "tester": "named person or controlled automation identity",
  "notes": "Fictional structure only; replace with real observations"
}
```

Do not place secret inputs or raw decrypted traffic in this record. Protect record integrity and bind it to the exact release/configuration.

## 8. Exit criteria for an operational PQC claim

A use may be labelled **operationally observed** only when:

- the exact expected final-standard algorithm or standardized hybrid is observed;
- authentication/verification succeeds;
- evidence is current and tied to the running version and environment;
- all in-scope negative tests meet policy;
- no unapproved fallback is observed;
- continuous self-tests, alert ownership, and evidence-expiry handling work;
- remaining classical dependencies are separately listed.

A system may be labelled **fully post-quantum for the assessed scope** only when every in-scope public-key function meets its approved target and no sole dependence on quantum-vulnerable public-key cryptography remains. State exclusions and evidence dates even then.

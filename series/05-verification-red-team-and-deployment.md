# Part 05 — Verify, red-team, and deploy

**Stage outcome:** reproducible proof that the exact implementation conforms to its selected standards, the running system uses the approved profile, adverse paths behave as intended, and deployment can be operated and recovered safely.

![Stage 5 verification and deployment flow](../assets/series/stage-05-verification.svg)

## What this stage means

Verification answers different questions at different layers. A known-answer test can show algorithm behavior; it cannot prove that a public endpoint negotiates PQC. A live hybrid handshake can show negotiated key establishment; it cannot prove correct implementation, post-quantum certificate signatures, or module validation.

The final claim must therefore combine algorithm, protocol, integration, security, and operational evidence.

## Inputs

- approved target profiles and build/configuration from Part 04;
- written authorization, scope, environment, test window, and rollback owner;
- final-standard vectors and protocol references;
- client/server/library/middlebox interoperability matrix;
- capacity, failure, recovery, and fallback requirements;
- controlled evidence store and independent tester/reviewer;
- deployment canary and monitoring plan.

## Process flow

```mermaid
flowchart LR
    A[Final-standard KATs and consistency tests] --> B[Protocol and interoperability tests]
    B --> C[Negative, downgrade, and recovery tests]
    C --> D[Independent reproduction]
    D --> E[Canary with live observation]
    E --> F{All release gates pass?}
    F -- No --> G[Fix, record, and retest]
    G --> A
    F -- Yes --> H[Approved operational deployment]
```

## Step 1 — establish the test safety case

Before testing:

- name the owner, written authorization, exact endpoints, and allowed methods;
- reproduce production configuration in an isolated staging environment;
- prohibit address-range/port scanning and unrelated endpoints;
- use one read-only handshake for live observation unless more is authorized;
- keep downgrade, malformed-input, replay, load, and availability tests in an authorized lab;
- obtain safety approval for OT, medical, industrial, or other availability-sensitive systems;
- prohibit private keys, shared/session secrets, passwords, tokens, decrypted payloads, and sensitive inventories in test artifacts;
- define stop conditions, rollback, evidence handling, and incident escalation.

A vendor document is `stated` evidence; source/configuration is `code`; running observation is `live`; a reproducible test is `tested`. Do not interchange them.

## Step 2 — prove algorithm and format conformance

For each exact implementation and parameter set:

1. obtain final-standard or relevant NIST ACVP vectors and record their source/revision;
2. run key generation, encapsulation/decapsulation, or sign/verify as applicable;
3. include deterministic known answers and randomized round trips;
4. reject modified ciphertexts, signatures, keys, encodings, and parameter mismatches according to the standard;
5. test import/export and seed/expanded-key consistency where supported;
6. test protocol-specific length, validity, and failure rules;
7. ensure errors and logs reveal no secret values;
8. bind results to implementation, provider, version, test harness, and timestamp.

The [NIST ACVP-Server project](https://github.com/usnistgov/ACVP-Server) provides validation protocol resources and test-vector material. Use the correct registration and revision; a vector for another parameter set or pre-standard algorithm is not evidence.

### Distinguish validation claims

| Evidence | What it establishes | What it does not establish |
| --- | --- | --- |
| Local KAT pass | The tested implementation matched the tested vectors | Live deployment, all failure modes, or module validation |
| ACVP algorithm evidence | Algorithm testing within its recorded scope | Product-wide or deployment compliance |
| FIPS 140-3/CMVP record | Module validation within the exact certificate/security-policy scope | That every product feature or configuration is approved |
| Independent security review | Scoped reviewer findings and assurance | Mathematical proof or absence of every implementation flaw |

Check the exact module/version/environment/mode in [CMVP records](https://csrc.nist.gov/projects/cryptographic-module-validation-program/validated-modules) when required. Side-channel, fault, RNG, and hardware assurance require specialist methods.

## Step 3 — test protocol and interoperability behavior

Build a matrix covering:

- every supported client and server version;
- direct and proxied/load-balanced paths;
- TLS 1.3 groups or SSH methods selected by policy;
- certificate chains, hostname/identity checks, CRL/status, and client authentication;
- session resumption and changed policy;
- legacy readers, archived data, offline devices, and delayed verification;
- HSM/KMS/PKI, service mesh, API gateway, and cloud paths;
- backup, restore, failover, and disaster recovery.

For JOSE/COSE and X.509, inspect exact registered identifiers, key types, strict parsing, chain/policy behavior, and wrong-algorithm rejection. For ML-KEM certificates, confirm the protocol actually supports the intended role rather than assuming TLS compatibility.

Record `pass`, `fail`, or `not applicable` with a reason. Never silently skip an unsupported or failed combination.

## Step 4 — run authorized red-team tests

| Test | Method within authorized scope | Expected result |
| --- | --- | --- |
| Classical-only offer | Offer only classical groups/algorithms in the lab | Rejected when PQC/hybrid-only is required; otherwise logged as an approved fallback |
| Downgrade/stripping | Remove the PQ offer/component or alter preference | No unapproved classical-only success |
| Older protocol | Force a protocol version outside policy | Rejection without silent downgrade |
| Pre-standard identifier | Attempt obsolete Kyber/Dilithium-era identifiers | Rejection; no confusion with final ML-KEM/ML-DSA |
| Wrong parameter/key type | Mismatch algorithm, key, curve/group, or certificate role | Strict rejection |
| Malformed/truncated input | Mutate keys, ciphertexts, signatures, messages, and lengths | Specified safe behavior, no crash/secret leak/resource breach |
| Session/resumption bypass | Resume across a policy change or test stale tickets where applicable | Current policy remains enforced |
| Signature stripping | Remove one component where every component is required | Verification fails |
| State restoration | Clone/restore a stateful LMS/XMSS signer in isolated lab conditions | Unsafe one-time-key reuse is prevented |
| Recovery/rollback | Restore service through approved recovery paths | No unapproved return to classical-only behavior |
| Capacity | Exercise agreed size/rate/concurrency limits in the lab | Within budgets; controlled failure without unsafe fallback |

The purpose is to test policy and implementation, not to create a new cryptographic construction or disrupt production.

## Step 5 — observe the live TLS claim

OpenSSL 3.5 added ML-KEM and hybrid ECDH/PQ TLS group support. The repository wrapper makes one authenticated connection to one explicitly named endpoint:

```bash
python3 tools/tls_pqc_probe.py api.example.com \
  --group X25519MLKEM768 \
  --output evidence/tls-api-example.json
```

A passing record shows that the named client/network path negotiated the expected TLS 1.3 group and passed certificate/hostname validation at that time. It does **not** establish:

- every node or client negotiates the same group;
- the certificate chain uses post-quantum signatures;
- archived data or other protocols migrated;
- the cryptographic module is validated;
- the system complies with a legal framework.

Inspect and verify certificate signature algorithms separately. Do not use TLS key-logging or export session secrets for this evidence.

## Step 6 — deploy through controlled canaries

A canary is a small, observable deployment population used to detect problems before wider release.

1. Confirm the exact approved build and configuration.
2. Select representative clients, regions, and dependencies without hiding known incompatible cases.
3. Deploy with startup self-tests and live observation active.
4. Measure negotiation/signature success, fallback, errors, size, latency, memory, and availability.
5. Compare actual evidence with the approved inventory and test matrix.
6. Exercise alert delivery and the recovery owner.
7. Roll back on predefined criteria without enabling unauthorized classical behavior.
8. Expand only after independent review of the canary evidence.

A “successful deployment” means visible to the intended users and operating within policy—not merely merged code or a running container.

## Worked fictional example

In the fictional Example Industries staging pilot:

- final-standard KATs pass for the selected ML-KEM implementation;
- the TLS test client observes `X25519MLKEM768` and valid certificate/hostname authentication;
- a classical-only lab attempt succeeds because the migration policy still permits a dated compatibility exception, generating an open fallback finding;
- the certificate chain remains ECDSA and stays in the migration backlog;
- an obsolete pre-standard group is rejected;
- one legacy proxy fails interoperability, so the canary does not expand until that path is fixed or explicitly isolated.

The correct report is “hybrid key establishment verified on the tested staging path; authentication migration and fallback remediation remain open.” It is not “the API is fully post-quantum.”

## Minimum evidence record

Use the [test matrix](../templates/test-matrix.csv) and include:

- test ID and linked inventory/use ID;
- environment, authorization, and exact versions;
- expected and observed algorithm/protocol;
- authentication result and test evidence reference;
- tester, timestamp, evidence expiry, and independent review;
- failure/exception, remediation owner, and retest result;
- confirmation that no secret values are included.

## Common failures

- treating one successful handshake as organization-wide proof;
- treating a KAT or ACVP result as module or deployment validation;
- testing only success paths and not fallback/downgrade;
- hiding an intentional classical fallback instead of recording it as an exception;
- using decrypted traffic or private keys as test evidence;
- counting skipped tests as passes;
- deploying broadly after a canary that excluded difficult clients;
- marking the stage complete before independent retest and live evidence.

## Stage exit checklist

- [ ] Final-standard KATs and format/consistency tests pass for every selected implementation.
- [ ] Required ACVP/CMVP evidence matches the exact scope where applicable.
- [ ] Interoperability, capacity, negative, downgrade, recovery, and state-safety tests meet policy.
- [ ] Independent testers reproduced high-risk evidence.
- [ ] Live key establishment and authentication results are recorded separately.
- [ ] Canary evidence covers representative real paths and all release gates.
- [ ] Rollback works without unauthorized downgrade.
- [ ] Remaining failures, fallbacks, and classical dependencies have owners and deadlines.
- [ ] Runtime self-tests and evidence refresh are active before broad deployment.

**Next:** [Part 06 — Assure and retire](06-operational-assurance-and-retirement.md).

# PQC readiness framework

This framework measures evidence and migration outcomes, not marketing claims or the number of algorithms renamed in a spreadsheet. It combines the staged migration approach in [ETSI TR 103 619](https://www.etsi.org/deliver/etsi_tr/103600_103699/103619/01.01.01_60/tr_103619v010101p.pdf), the inventory and roadmap approach in the [CISA/NSA/NIST quantum-readiness factsheet](https://www.cisa.gov/resources-tools/resources/quantum-readiness-migration-post-quantum-cryptography), and the milestone approach in [NCSC guidance](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines).

## 1. Assess at the cryptographic-use level

A system is not one inventory row. One TLS service can contain at least:

- hybrid or classical **key establishment**;
- classical or post-quantum **server authentication**;
- optional **client authentication**;
- signed firmware and software updates;
- signing for tokens, logs, backups, or stored objects.

Record each function separately. A system is not fully post-quantum when only one of these functions has migrated.

For every distinct use, capture:

| Field | Why it matters |
| --- | --- |
| Business service, system, owner, environment | Accountability and blast radius |
| Cryptographic function | Key exchange, public-key encryption, signature, or another use |
| Protocol, library, product, and version | Determines available standard profiles |
| Algorithm, parameter set, key size, and key identifier | Exact technical state; never record private material |
| Data or signature lifetime | Urgency and migration window |
| Exposure and reachability | Whether ciphertext can be harvested and who relies on the key |
| Trust anchors and relying parties | What fails if a signature key becomes forgeable |
| Default versus optional configuration | Real deployment priority |
| Vendor and dependency ownership | Who can change it |
| Evidence type, source, and observation time | What is known versus merely claimed |
| Migration target, blocker, and deadline | Actionable plan |
| Rollback and retirement criteria | Safe operations and eventual classical removal |

Use the [inventory template](../templates/crypto-inventory.csv), then represent the approved inventory as a [CycloneDX CBOM](https://cyclonedx.org/capabilities/cbom/) where useful. A scanner match is a candidate for review, not proof of a running configuration.

## 2. Use evidence labels consistently

| Label | Meaning | What it can support |
| --- | --- | --- |
| `stated` | Vendor document, contract, internal runbook, or interview | A claim requiring verification |
| `code` | Source, dependency, build, or configuration review | Intended or built-in behavior |
| `live` | Read-only observation of the running system | Negotiated or verified behavior at that time |
| `tested` | Reproducible KAT, negative, interoperability, or performance result | Specific test scope and version |
| `independently_verified` | A reviewer or team other than the implementer reproduced the result | Stronger assurance within the tested scope |

Every record needs a timestamp and scope. A passing test on version A does not establish the state of version B or a different cluster.

## 3. Apply six gated readiness levels

![Readiness gates](../assets/pqc-readiness-gates.jpg)

| Level | Name | Required evidence to enter | Blocking examples |
| --- | --- | --- | --- |
| 0 | Ad hoc | No reliable scope or ownership | Unknown public-key dependencies; no accountable owner |
| 1 | Governed | Executive sponsor, migration lead, scope, risk policy, funding path, and vendor engagement owner | Policy exists but no owner or budget; regulated scope not identified |
| 2 | Discovered | Coverage-assessed inventory, data/signature lifetimes, trust dependencies, suppliers, and explicit unknowns | Unscanned legacy estate; hidden HSM/KMS dependency; vendor roadmap treated as live evidence |
| 3 | Designed | Prioritized roadmap, approved algorithm/protocol profiles, crypto-agility design, capacity budgets, migration sequence, rollback, and retirement criteria | Bespoke hybrid; unsupported parameter set; no reader/writer sequencing; no size/latency testing plan |
| 4 | Verified | Final-standard KATs, negative tests, interoperability, performance, failure handling, and independent review for high-risk uses | Only a vendor demo; fallback not tested; final ML-KEM confused with Kyber; certificate path untested |
| 5 | Operational | Approved deployment with live evidence, continuous self-tests, drift alerts, ownership, exception tracking, and periodic reassessment | Enabled but not negotiated; stale evidence; silent classical fallback; no retirement metric |

### Gate rule

**The organization or system receives the highest level for which every required gate is satisfied. Do not average away a failed gate.**

A large enterprise can report both:

- **portfolio coverage:** how many in-scope systems have sufficient evidence; and
- **highest verified level per system:** the actual gate reached.

Unknown coverage must remain visible. “80% ready” is not meaningful if the unscanned 20% includes the root CA, signing service, or main customer traffic.

## 4. Prioritize by function, exposure, lifetime, and trust

Do not rank by algorithm name alone. RSA-4096 and P-521 remain quantum-vulnerable, but their migration order still depends on the business use.

### High priority

- classical-only key establishment or public-key encryption on the default path for important or long-lived data, especially where outsiders can record ciphertext;
- long-lived signing keys and trust anchors pinned across many systems, such as a private root, firmware root, identity signing root, or release-signing key;
- systems whose replacement or coordination time exceeds the available migration window.

### Medium priority

- secondary or non-default classical-only transport;
- hybrid-preferred configurations that still permit classical fallback;
- signatures and credentials with months or years of required trust;
- software/package verification and third-party signing dependencies.

### Lower priority, not zero priority

- short-lived authentication and signatures with limited trust reach;
- optional non-default classical-only settings;
- migration tooling and key-generation paths with limited exposure.

### Unknown

If the data, trust reach, live configuration, or vendor dependency is unknown, record `needs_validation`, assign an owner, and state the exact evidence required. Do not convert missing evidence into either “safe” or “critical.”

### Harvest now, decrypt later

Confidentiality uses can be exposed before a cryptographically relevant quantum computer exists: an adversary can record ciphertext now and attempt decryption later. Signatures do not reveal recorded plaintext in this way; their future risk is forgery for as long as relying parties trust the vulnerable key. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) discusses both the confidentiality threat and the urgency of signature migration.

## 5. Build a decision record per system

Each system decision should name one of these strategies:

- **Enable standardized hybrid:** the installed protocol/library supports it and policy allows it.
- **Add PQC alongside classical:** useful for signatures and versioned formats during coordinated migration.
- **Replace with PQC:** suitable for a closed system whose peers and stored formats can change together.
- **Upgrade or re-platform:** a dependency, runtime, HSM, KMS, or appliance must change first.
- **Retire:** the service will be decommissioned before its risk window becomes unacceptable.
- **Wait for ecosystem:** name the exact missing standard, implementation, validation, or peer support and how it will be monitored.
- **Accept risk:** an authorized business decision with an expiry date, not the default engineering recommendation.

A larger classical key is never the PQC target. If used as a temporary stopgap for another reason, label it as such and keep the PQC migration item open.

## 6. Define measurable outcomes

Useful indicators include:

- percentage of known in-scope systems with a named owner;
- inventory coverage and the number of unresolved discovery gaps;
- percentage of public-key uses with current evidence rather than stale claims;
- default-path confidentiality uses still classical-only;
- long-lived trust anchors still classical-only;
- clients and servers observed negotiating each approved hybrid group;
- explicit classical fallback rate, broken down by legacy compatibility need;
- signature producers and verifiers migrated, tracked separately;
- known-answer, negative, interoperability, and performance pass rates by version;
- vendors with dated, testable PQC commitments;
- expired exceptions and systems without rollback criteria;
- mean time to detect and correct cryptographic configuration drift.

Do not use a raw count of migrated algorithms as the primary success metric. One root of trust can matter more than hundreds of isolated call sites.

## 7. A practical first 90 days

### Days 1–15: govern

- appoint the accountable executive and migration lead;
- agree scope, risk definitions, evidence rules, and regulatory jurisdictions;
- create a cross-functional group covering security, architecture, engineering, infrastructure, OT where relevant, procurement, legal/compliance, and business owners;
- approve a no-secret-handling rule for inventories and tests.

### Days 16–45: discover

- combine top-down service mapping with bottom-up code, dependency, configuration, certificate, and live-protocol discovery;
- include cloud, KMS/HSM, PKI, identity, build/release, backups, partner connections, network devices, endpoints, OT/IoT, and suppliers;
- classify each use by function and record data/signature lifetimes;
- issue the vendor questionnaire and track unanswered items as unknown.

### Days 46–60: prioritize and design

- rank confidentiality exposure and widely trusted signing roots;
- select standard algorithm and protocol profiles per use case;
- set size, latency, memory, packet, and hardware budgets;
- choose migration strategies and reader/writer order;
- define rollback, classical retirement, and exception expiry.

### Days 61–90: prove the method

- build an isolated pilot for one representative high-priority use;
- run final-standard KATs, negative tests, interoperability, and capacity tests;
- perform live negotiation/signature verification and an authorized downgrade test;
- automate evidence collection and self-tests;
- publish the roadmap with named owners, dates, dependencies, and unresolved gaps.

The pilot is complete only when the organization can reproduce its evidence and explain every remaining classical dependency.

## 8. Assessment output

Use the [readiness scorecard](../templates/readiness-scorecard.md) and run the [evidence reporter](../tools/readiness_check.py). The report should always include:

1. scope and excluded/inaccessible areas;
2. assessment date and evidence freshness;
3. current gate per system and portfolio coverage;
4. high-priority confidentiality and trust-root gaps;
5. classical key exchange and signature dependencies shown separately;
6. vendor blockers and named validation owners;
7. funded next actions, deadlines, rollback, and retirement criteria;
8. a statement that the result is a point-in-time readiness assessment, not a security or compliance guarantee.

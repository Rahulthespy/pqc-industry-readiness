# Part 06 — Assure continuously and retire classical-only paths

**Stage outcome:** the approved PQC state remains observable after deployment, changes and failures produce actionable evidence, exceptions expire, and classical-only operation is retired only when relying-party evidence supports it.

![Stage 6 operational assurance flow](../assets/series/stage-06-assurance.svg)

## What this stage means

PQC readiness is not a one-time migration screenshot. Libraries, firmware, certificates, configuration, peers, vendors, standards, and threats change. Operational assurance detects drift and stale evidence; classical retirement removes the remaining sole dependence on quantum-vulnerable public-key cryptography when it is safe to do so.

[NIST CSWP 39upd1](https://csrc.nist.gov/pubs/cswp/39/upd1/considerations-for-achieving-crypto-agility/final) supports the continuing ability to adapt cryptography while preserving security and operations. [NCSC guidance](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines) calls for metrics, iterative testing, and a principled end to traditional-algorithm support.

## Inputs

- deployed approved profiles and build/configuration manifest;
- inventory/CBOM, trust map, and evidence records;
- startup/runtime test capability and monitoring owners;
- classical fallback and exception register;
- incident, recovery, supplier, and change-management processes;
- retirement criteria and legacy-use requirements for already protected information.

## Process flow

```mermaid
flowchart LR
    A[Startup and build self-tests] --> B[Runtime observation and synthetic checks]
    B --> C[Compare with approved inventory and policy]
    C --> D{Drift, failure, or stale evidence?}
    D -- Yes --> E[Alert, contain, correct, and retest]
    E --> B
    D -- No --> F[Measure remaining classical use]
    F --> G{Retirement criteria met?}
    G -- No --> H[Resolve peers and exceptions]
    H --> B
    G -- Yes --> I[Approve and verify classical retirement]
    I --> J[Reassess after change]
    J --> B
```

## Step 1 — run startup and build self-tests

At service startup or controlled build/release:

- enumerate loaded cryptographic providers and exact versions;
- confirm required algorithm names and standardized protocol profiles;
- compare allow-lists, fallback, and approved mode with policy;
- run final-standard known-answer and required module pre-operational tests;
- run public key/certificate consistency and chain checks without revealing private material;
- verify monitoring, evidence storage, and alert delivery;
- bind the result to the exact build, configuration, environment, and timestamp.

Define failure behavior: stop, disable only the affected function, or enter an explicitly approved degraded mode. Silent classical fallback is not an acceptable response to a failed PQC self-test.

CI/CD should repeat KATs, negative vectors, interoperability, strict parsing, object/packet budgets, and inventory diffs. A skipped test needs a reason and approval; it is not a pass.

## Step 2 — observe runtime behavior safely

At an approved rate:

- make lightweight synthetic hybrid negotiations or signature-verification checks;
- record expected and observed algorithm, protocol, environment, and authentication result;
- compare runtime state with the approved inventory/CBOM and build manifest;
- measure approved classical fallback by client, peer, region, and exception;
- check evidence expiry and telemetry health;
- monitor size, latency, errors, memory, and capacity against approved budgets.

Do not run mutation, downgrade, replay, or load tests against production under the label of “self-testing.” Those belong in the authorized lab or a separately approved exercise.

## Step 3 — make evidence freshness explicit

Every critical observation needs:

- `observed_at` and, where required, `valid_until`;
- exact system/version/configuration scope;
- evidence source and integrity protection;
- an owner who responds to stale or failed evidence;
- a reassessment trigger after relevant change.

Evidence can become stale because time expires, but also because a provider, trust anchor, firmware, proxy, peer, or policy changes. A previous pass must not silently inherit onto a new release.

The repository’s readiness checker supports explicit `valid_until` dates. Where a record has no expiry, apply the organization’s freshness policy; absence of an automated expiry warning does not make evidence permanently valid.

## Step 4 — respond to drift and failure

An actionable alert should identify:

- system and cryptographic function;
- expected and observed profile;
- affected environment and relying parties;
- first/last observed time and current extent;
- approved exception, if any;
- containment owner and safe action;
- required retest and evidence refresh.

Example responses include correcting configuration, containing an affected path, pausing a rollout, or invoking an approved incident process. Key deletion/rotation, production changes, and trust-anchor actions remain human-approved operational decisions.

Run emergency exercises for an algorithm/implementation defect, supplier compromise, or evidence-system outage. Crypto-agility should permit an approved algorithm/profile change without inventing cryptography under pressure.

## Step 5 — measure and reduce classical dependence

Track separately:

- clients and servers negotiating hybrid/PQC key establishment;
- certificate chains and signatures still classical;
- producers/writers and readers/verifiers migrated;
- stored data and archives still requiring legacy decryption/verification;
- fallback events linked to an approved exception;
- external peers and non-upgradeable devices;
- expired exceptions and unresolved evidence gaps.

Do not infer retirement readiness from a single date or a high percentage. One remaining organization-wide root or critical archived reader can block completion.

## Step 6 — retire classical-only operation by evidence

Retirement requires:

1. all intended readers, writers, verifiers, and relying parties support the target profile;
2. live evidence covers representative production paths and versions;
3. approved fallback is unused or remaining use has an authorized resolution;
4. archived/delayed verification and legacy-use behavior is preserved where required;
5. rollback, recovery, and emergency procedures do not reintroduce unauthorized classical operation;
6. business, technical, security, and risk owners approve the change;
7. monitoring verifies the result after retirement.

Distinguish **disallowing new classical protection** from **legacy-use processing of already protected information**. A controlled ability to decrypt old ciphertext or verify old signatures may remain necessary without permitting new vulnerable protection.

When no sole dependence on quantum-vulnerable public-key cryptography remains for the assessed scope, report exactly that scope and evidence date. Do not claim universal or permanent security.

## Step 7 — re-enter earlier stages on triggers

Reassess when:

- a new system, vendor, certificate authority, root, protocol, or dependency enters scope;
- a library/provider/firmware or configuration changes;
- a relevant standard, erratum, or national profile changes;
- a vulnerability or incident affects an algorithm or implementation;
- discovery finds an unknown or unexpected classical path;
- evidence expires or telemetry disappears;
- business data lifetime, trust reach, or regulatory scope changes.

Return to governance for policy/ownership changes, discovery for new uses, prioritization for changed exposure, design for new profiles, or verification for implementation changes. Readiness is a loop.

## Worked fictional example

After its fictional canary, Example Industries monitors `EX-API-KEX` for the expected hybrid group and separately tracks the ECDSA certificate chain. A staged provider update changes the available group list; the startup policy check detects the difference before deployment and blocks promotion.

The remaining classical fallback falls to only one named legacy partner with an expiry. The organization does not disable classical support until that partner’s updated client is observed and the risk owner approves. Meanwhile, the firmware root remains a separate open workstream, so Example Industries does not claim organization-wide PQC completion.

All events and outcomes in this example are fictional.

## Operational metrics

- current evidence coverage by high-priority system and function;
- startup, KAT, synthetic negotiation, and verification pass rates;
- drift detection and correction time;
- observed hybrid/PQC use by approved profile;
- classical fallback by exception and relying party;
- stale/missing evidence and telemetry outages;
- expired exceptions and supplier milestones;
- recovery/rollback test success;
- remaining classical trust anchors and default-path confidentiality uses;
- time to perform an approved emergency profile change.

Metrics support decisions; they do not replace a failed gate with an average score.

## Common failures

- self-tests that check only whether an algorithm name exists;
- silent classical fallback after a PQC failure;
- evidence with no version, scope, timestamp, or owner;
- monitoring only internet TLS while signing and recovery paths drift;
- running disruptive red-team actions as routine production health checks;
- retiring classical support while offline readers or archived data still require it;
- retaining legacy verification without restricting new classical protection;
- declaring permanent completion without a reassessment trigger.

## Stage exit checklist

- [ ] Startup, build, runtime, and independent assurance are active and owned.
- [ ] Evidence is integrity-protected, scoped, timestamped, and refreshed after change.
- [ ] Failed tests and missing telemetry produce actionable alerts.
- [ ] Classical fallback is measured and linked to an exception with expiry.
- [ ] Recovery and emergency profile changes are exercised safely.
- [ ] Retirement is approved only after relying-party, archive, and rollback evidence is complete.
- [ ] New classical protection and legacy-use processing are distinguished.
- [ ] The organization reports the exact assessed scope, remaining gaps, and evidence date.

## Series completion

Return to the [series index](README.md) or use the [readiness scorecard](../templates/readiness-scorecard.md) to record the highest fully satisfied gate. For the detailed assurance reference, see the repository’s [testing and assurance guide](../docs/03-testing-and-assurance.md).

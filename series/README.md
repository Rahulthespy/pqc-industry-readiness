# PQC Readiness: the six-stage implementation series

This series turns the main guide into a practical learning and delivery path. Each part explains what the stage means, who must act, how to perform the work, which evidence to retain, how to test it, and when the stage is complete.

**Reference date:** 6 December 2026.  
**Examples:** all organizations, systems, and results in the series are fictional and labelled as examples.  
**Boundary:** this is comprehensive general education, not a claim to cover every proprietary protocol or a substitute for legal, cryptographic, safety, or module-validation review.

## Series map

| Part | Stage | The question it answers | Required outcome |
| --- | --- | --- | --- |
| [01](01-governance-and-strategy.md) | Govern and set strategy | Who owns the migration, what is in scope, and which rules apply? | Accountable ownership, approved scope, policy, funding, and evidence rules |
| [02](02-cryptographic-discovery-and-cbom.md) | Discover and inventory | Where does public-key cryptography actually exist? | Coverage-assessed inventory/CBOM with functions, dependencies, evidence, and explicit unknowns |
| [03](03-risk-prioritization-and-roadmapping.md) | Prioritize and roadmap | What must move first, and what can safely wait? | Ranked, dated migration backlog with dependencies and exception ownership |
| [04](04-architecture-and-implementation.md) | Design and implement | Which standards, protocol profiles, and architecture should each use adopt? | Approved designs, working implementations, capacity evidence, and safe migration sequencing |
| [05](05-verification-red-team-and-deployment.md) | Verify, red-team, and deploy | Is PQC implemented correctly and really used without unauthorized fallback? | Reproducible tests, live evidence, independent validation, and controlled release |
| [06](06-operational-assurance-and-retirement.md) | Assure and retire | How do we keep the migrated state healthy and eventually remove classical-only paths? | Continuous self-tests, drift detection, evidence refresh, and evidence-based classical retirement |

## End-to-end flow

```mermaid
flowchart LR
    A[01 Govern<br/>owner, scope, policy] --> B[02 Discover<br/>inventory and evidence]
    B --> C[03 Prioritize<br/>risk and dependencies]
    C --> D[04 Design<br/>standards and architecture]
    D --> E[05 Verify and deploy<br/>tests and live evidence]
    E --> F[06 Assure<br/>monitor, refresh, retire]
    F -. standards, incidents, new systems .-> A
    F -. newly discovered uses .-> B
```

## How to use the series

1. **Read sequentially if starting a program.** Later stages depend on earlier evidence.
2. **Work per system and cryptographic function.** Do not give an entire organization one undifferentiated “PQC complete” label.
3. **Produce the stage deliverable.** Reading without an owned artifact does not advance readiness.
4. **Pass the exit checks before moving on.** If a later stage exposes a gap, return to the earlier stage and update its records.
5. **Use the main repository templates.** Each part links to the relevant scorecard, inventory, migration, test, or vendor artifact.
6. **Repeat after material change.** New products, protocol versions, trust anchors, vendors, incidents, or standards can reopen a gate.

## Role-based reading paths

- **Executives, risk owners, and compliance:** Parts 01, 03, and 06; then the assurance sections of Part 05.
- **Asset owners, engineers, and architects:** Parts 02, 04, and 05; use Part 03 for prioritization.
- **PKI/KMS/HSM teams:** Part 02 for discovery, Part 04 for trust and key operations, and Parts 05–06 for state and recovery.
- **Authorized red teams:** Part 02 for evidence rules, Part 04 for intended profiles, Part 05 for adversarial testing, and Part 06 for continuous verification.
- **Procurement and vendor managers:** Parts 01–03 and the supplier sections throughout Parts 04–06.

## The running fictional example

The series follows **Example Industries**, a fictional organization with:

- an internet-facing API carrying data with a long confidentiality lifetime;
- TLS 1.3 key establishment that it intends to migrate to `X25519MLKEM768`;
- an ECDSA server-certificate chain that remains a separate migration item;
- a firmware-signing root trusted by many devices;
- cloud, HSM/KMS, partner, and legacy-device dependencies.

The example demonstrates reasoning and evidence only. It is not a real test result or a recommended profile for every organization.

## Stage gate rule

Readiness is gated. A later successful activity cannot compensate for missing ownership, incomplete discovery, an unapproved design, or absent operational evidence. Track both portfolio coverage and the highest fully satisfied gate per system using the [readiness scorecard](../templates/readiness-scorecard.md).

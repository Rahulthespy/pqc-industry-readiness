# Part 03 — Prioritize and roadmap

**Stage outcome:** a ranked, dated migration portfolio that protects the most exposed confidentiality and trust dependencies first while respecting operational and supplier constraints.

![Stage 3 prioritization flow](../assets/series/stage-03-prioritization.svg)

## What this stage means

PQC migration is not a race to rename every RSA or elliptic-curve reference. Prioritization starts with the cryptographic function, the information or trust at stake, the default/live path, and how long coordinated change will take.

[NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) emphasizes harvest-now-decrypt-later for confidentiality and also the urgency of signatures because of their trust lifetime and coordination complexity. The safest roadmap addresses both without claiming to know when a cryptographically relevant quantum computer will exist.

## Inputs

- the owned inventory and coverage ledger from Part 02;
- business criticality, data/signature lifetimes, exposure, and trust maps;
- current live versus stated/code evidence;
- product roadmaps, replacement cycles, contracts, and regulatory dates;
- operational change windows, safety constraints, and available funding;
- known migration blockers and external dependencies.

## Process flow

```mermaid
flowchart LR
    A[Classify function] --> B[Assess exposure and lifetime]
    B --> C[Map trust blast radius]
    C --> D[Estimate migration and coordination time]
    D --> E[Rank confirmed risks and unknowns]
    E --> F[Build dated migration waves]
    F --> G[Approve exceptions and retirement triggers]
```

## Step 1 — separate confidentiality from signatures

### Confidentiality uses

Ask:

- Can an outsider record the traffic or obtain the ciphertext?
- Does the vulnerable public-key operation protect the default path for important data?
- How long must the information remain confidential?
- Does a backup, third-party store, partner link, or breach make ciphertext available?
- Can the organization migrate before the remaining confidentiality lifetime expires?

Key exchange, public-key encryption, and asymmetric wrapping can have harvest-now-decrypt-later exposure. The fact that a connection uses AES after key establishment does not remove a vulnerable RSA/ECC key-establishment dependency.

### Signature and authentication uses

Ask:

- How long must signatures remain trusted?
- How many systems, customers, devices, or partners trust the key or root?
- Can relying parties receive a new trust anchor and verification update?
- Are archived objects or offline devices verified long after creation?
- What happens if the signing root becomes forgeable?

Recorded signatures do not expose plaintext in the same way as recorded ciphertext. Their future risk is forgery and continued trust in the vulnerable key.

## Step 2 — apply severity bands, not algorithm fear

### High

Keep this band small:

- classical-only key exchange or public-key encryption on the default path for the system’s important traffic or stored data;
- secrets encrypted only to a classical public key on an exposed default path;
- long-lived signing keys and trust anchors pinned across many parties, such as organization-wide identity, private root CA, release-signing, or firmware roots.

### Medium

- high-type confidentiality uses that occur only in non-default or particular deployments;
- hybrid-preferred transport that still permits classical fallback;
- secondary classical-only links such as internal databases, directories, clusters, or partner connections;
- signatures/certificates requiring months or years of trust;
- download, update, and supply-chain verification dependencies.

### Low

- short-lived authentication and signatures with limited reach;
- optional non-default classical-only settings;
- missing PQC options without evidence of a high-impact default path.

### Informational

Already hybrid or post-quantum uses, with evidence and remaining tests recorded. “Informational” does not mean “assured.”

### Needs validation

Unknown facts remain visible with a specific check and owner. Do not rank an unknown above confirmed high risk simply because it is unknown, and do not call it safe.

## Step 3 — raise priority for trust blast radius

Follow each key or trust root to its relying parties:

- `single system`: one isolated service;
- `multiple systems`: several services or repositories rely on it;
- `organization wide`: most of the estate trusts it;
- `unknown`: record the exact trust-store/verifier evidence required.

A low-severity use can become medium when several systems share the key; a medium use can become high when trust is organization-wide. Document what falls next and what remains isolated under separate keys or trust stores.

Do not count twenty independent services with separate keys as one organization-wide root. Their aggregation may matter operationally, but their cryptographic blast radius is different.

## Step 4 — account for migration time

NIST IR 8547 discusses Mosca’s planning idea: if **X** is the required security lifetime, **Y** is migration time, and **Z** is the time before a cryptographically relevant quantum computer, action is urgent when **X + Y** exceeds **Z**.

Use this as a planning warning, not as a reason to invent Z. Where Z is uncertain, prioritize long X and long Y:

- data that must stay confidential for years;
- trust anchors that are difficult to replace;
- field devices requiring physical service;
- multi-vendor or cross-border coordination;
- formal module validation and procurement lead time;
- archived data and delayed verification.

## Step 5 — choose a strategy per distinct use

| Strategy | Appropriate condition | Required caution |
| --- | --- | --- |
| Enable standardized hybrid | Installed protocol/library supports an approved option | Observe actual negotiation; test fallback |
| Add PQC alongside classical | Readers/verifiers and formats support staged coexistence | Version formats; define when every component is required |
| Replace with PQC | Closed system can coordinate all parties and stored data | Test cutover and rollback |
| Upgrade dependency | New runtime/library/appliance supplies the approved profile | Pin and test the exact version |
| Re-platform | Existing system cannot support required size, performance, or key operations | Migrate trust and operations, not only application code |
| Retire | Service can be withdrawn within the risk window | Set and verify a decommissioning date |
| Wait for ecosystem | A specific standard, implementation, validation, or peer is missing | Name the trigger and review cadence |
| Accept risk | Authorized business decision | Record scope, compensating controls, approver, and expiry |

A bigger RSA key or larger classical curve is not a PQC migration target. If used for a separate classical-security reason, label it a stopgap and keep the PQC item open.

## Step 6 — build migration waves

### Wave 0 — remove uncertainty

- close inventory and ownership gaps;
- obtain supplier evidence;
- observe default paths;
- confirm data/signature lifetimes;
- identify systems that cannot migrate.

### Wave 1 — reduce the highest exposure

- default-path, recordable confidentiality with long data lifetime;
- organization-wide and long-lived trust roots;
- systems with the longest migration/procurement time;
- crypto-agility and evidence foundations needed by later waves.

### Wave 2 — migrate dependent and external paths

- secondary transport, partner links, internal identity, and supply-chain verification;
- verifiers/readers before producers/writers;
- parallel PKI or signature formats where approved;
- capacity and interoperability remediation.

### Wave 3 — complete and retire

- remaining legacy systems and exceptions;
- classical fallback reduction and removal;
- archived-data/legacy-use policy;
- independent reassessment and evidence refresh.

The [NCSC timeline](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines) provides external 2028/2031/2035 milestones. Internal waves should be earlier where risk and migration time require them.

## Worked fictional example

Example Industries ranks its fictional records as follows:

- `EX-API-KEX`: **high** because classical-only key establishment protects default public traffic carrying long-lifetime data. Enabling a standardized hybrid becomes Wave 1.
- `EX-FW-ROOT`: **high** because many devices pin the same long-lived firmware root. Verifier updates and state-safe design begin in Wave 1 even if deployment takes longer.
- `EX-API-AUTH`: **medium** before blast-radius review; the certificate is shorter-lived than the firmware root but requires coordinated PKI migration. Its deadline is explicit and not hidden by the hybrid key-exchange work.
- `EX-API-PARTNER`: **needs validation** until the vendor provides an exact supported profile and the actual path is observed.
- `EX-ARCHIVE`: **needs validation** until data lifetime, ciphertext exposure, and wrapping method are established.

The example roadmap has two high-priority workstreams with different technical solutions. It does not declare the API complete after its key exchange changes.

## Test the roadmap before executing it

Run a tabletop exercise:

1. Select one high-priority service and follow every dependency.
2. Attempt to schedule readers, writers, trust stores, vendors, and archived-data access.
3. Inject a supplier delay, failed interoperability test, and rollback event.
4. Verify that the plan preserves service and does not authorize silent classical fallback.
5. Record missing owners, impossible dates, and newly discovered dependencies.

## Evidence to retain

- ranking rationale for every high/medium record;
- data/signature lifetime and trust-blast-radius evidence;
- migration-time and supplier assumptions;
- strategy decision per use;
- dated waves, dependencies, owners, and funding;
- exceptions with approver, expiry, and reassessment trigger;
- roadmap tabletop results and corrective actions.

## Common failures

- rating every algorithm occurrence high;
- prioritizing confidentiality while ignoring organization-wide signing roots;
- averaging risks into a percentage that hides an incomplete gate;
- scheduling signers before verifiers or new roots before trust distribution;
- accepting vendor promises without dates or evidence;
- treating risk acceptance as the default engineering strategy.

## Stage exit checklist

- [ ] Confidentiality and signature risks are ranked separately.
- [ ] Severity includes default path, lifetime, exposure, and trust reach.
- [ ] Unknowns are visible and owned.
- [ ] Each use has a strategy, target, deadline, and named dependency owner.
- [ ] Migration waves account for replacement time and external coordination.
- [ ] Every exception has an expiry and retirement/reassessment trigger.
- [ ] A tabletop exercise has challenged the sequence and rollback plan.

**Next:** [Part 04 — Design and implement](04-architecture-and-implementation.md).

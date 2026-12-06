# Part 01 — Govern and set strategy

**Stage outcome:** a funded, accountable migration program with an approved scope, risk policy, regulatory filter, supplier approach, and evidence rules.

![Stage 1 governance flow](../assets/series/stage-01-governance.svg)

## What this stage means

PQC migration crosses business ownership, infrastructure, applications, identity, PKI, procurement, partners, and long-lived devices. A technical team can enable a library feature, but it cannot alone accept business risk, change a vendor contract, replace field hardware, or retire a trust anchor.

This stage establishes the authority and operating model before technical discovery accelerates. It follows the governance emphasis in [ETSI TR 103 619](https://www.etsi.org/deliver/etsi_tr/103600_103699/103619/01.01.01_60/tr_103619v010101p.pdf), the roadmap approach in the [CISA/NSA/NIST factsheet](https://www.cisa.gov/resources-tools/resources/quantum-readiness-migration-post-quantum-cryptography), and the planning milestones in [NCSC guidance](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines).

## Inputs

- business services and accountable owners;
- known regulatory jurisdictions, contracts, and customer commitments;
- existing asset, risk, change, procurement, and incident processes;
- current technology refresh and business-continuity plans;
- available funding, staffing, and specialist support;
- known suppliers and critical dependencies.

Missing inputs become named discovery actions. Do not wait for perfect information before appointing ownership.

## Process flow

```mermaid
flowchart LR
    A[Executive sponsor] --> B[Migration lead and working group]
    B --> C[Scope and regulatory filter]
    C --> D[Risk, evidence, and fallback policy]
    D --> E[Funding, milestones, and supplier plan]
    E --> F[Approved program charter]
```

## Step 1 — appoint authority and delivery roles

Assign one accountable executive and one migration lead. Build a working group with the following responsibilities:

| Role | Required decision or work |
| --- | --- |
| Executive risk owner | Approve risk appetite, funding, deadlines, and exceptions |
| Migration lead | Maintain scope, roadmap, dependencies, metrics, and escalations |
| Business/service owners | Supply data value, confidentiality/signature lifetime, operational constraints, and acceptance |
| Security and cryptographic architects | Approve standards, parameter sets, protocol profiles, and review requirements |
| Engineering/operations | Implement, deploy, observe, recover, and produce evidence |
| PKI/KMS/HSM owners | Control trust anchors, key lifecycle, module policy, and relying-party coordination |
| Procurement/vendor management | Obtain dated supplier commitments, test evidence, and lifecycle support |
| Legal/compliance | Determine applicable obligations and record requirements |
| Independent reviewer/red team | Reproduce critical evidence and challenge implementation claims |

The implementer and independent reviewer should not be recorded as the same activity even if one team performs both.

## Step 2 — define the scope by service and ownership

Cover five areas:

1. **Products and applications:** custom software, APIs, identity, signing, stored data, and customer-facing services.
2. **Build and release:** code/package/container signing, CI identities, update systems, and verification roots.
3. **Infrastructure:** TLS, SSH, VPN, PKI, cloud, KMS/HSM, service mesh, network devices, backups, and disaster recovery.
4. **Corporate systems:** endpoints, collaboration, document/email protection, device management, and administrative access.
5. **Suppliers and external dependencies:** SaaS, managed services, partners, support channels, OT/IoT, and offline/field devices.

For each area, record `in scope`, `out of scope`, `blocked`, or `needs validation`, with an owner and reason. An invisible area is not a covered area.

## Step 3 — apply the jurisdiction and assurance filter

Determine which rules actually apply before choosing deadlines or parameter sets:

- [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) describes NIST’s transition approach and separately scoped U.S. federal dates; it is not a universal industry law.
- [NCSC milestones](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines) call for discovery and an initial plan by 2028, highest-priority migration and a refined roadmap by 2031, and completion by 2035.
- [EU Recommendation 2024/1101](https://eur-lex.europa.eu/eli/reco/2024/1101/oj/eng) concerns coordinated Member State roadmaps for public administration and critical infrastructure.
- National-security profiles, procurement clauses, customer contracts, and FIPS 140-3 requirements apply only within their actual scope.

Legal/compliance owns the obligation mapping; architecture owns the technical profile. Neither should assume the other’s decision.

## Step 4 — approve policy before implementation

The initial policy should answer:

- Which final standards and protocol profiles are permitted?
- Are standardized hybrids preferred, required, optional, or prohibited for each use and jurisdiction?
- Which module-validation and independent-review requirements apply?
- How are data and signature lifetimes assigned?
- What live evidence is required before claiming operational PQC?
- When is classical fallback permitted, who approves it, and how is it measured?
- What is the maximum evidence lifetime before refresh?
- What triggers an emergency algorithm change?
- What secret material must never enter tickets, inventories, logs, or test artifacts?

Adopt two non-negotiable engineering rules: **never invent a hybrid combiner**, and **never treat a larger classical key as the PQC target**.

## Step 5 — fund time, dependencies, and evidence

Budget for more than algorithm integration:

- discovery and dependency cleanup;
- library, appliance, HSM/KMS, and hardware upgrades;
- PKI and trust-store migration;
- partner coordination and interoperability labs;
- larger keys, signatures, packets, storage, and bandwidth;
- independent testing, module validation where required, and red-team work;
- operational monitoring, recovery, training, and documentation;
- replacement of systems that cannot migrate safely.

Set organizational milestones, then derive system deadlines from risk and replacement time. Do not predict a quantum-computer arrival date to justify inaction.

## Worked fictional example

Example Industries appoints its chief information security officer as executive sponsor and a platform-security lead as migration lead. The initial scope names its public API, firmware-signing service, PKI/HSM dependencies, build system, partner connections, and managed devices. OT is marked `needs validation` until a device owner is assigned.

Its policy requires final NIST algorithms and standardized protocol profiles, live evidence for operational claims, no secret values in assessment artifacts, and an expiry date for every classical fallback. The firmware root receives an early architecture review because devices cannot all be replaced quickly. These are fictional planning decisions, not evidence of migration.

## Evidence to retain

- approved program charter and role assignments;
- scope map with inaccessible areas and owners;
- jurisdiction/contract/assurance decision record;
- algorithm, evidence, fallback, and exception policies;
- funding and milestone plan;
- supplier engagement plan;
- risk acceptance and escalation route;
- evidence repository location and access controls.

## Common failures

- assigning the program to “security” without a named accountable person;
- restricting scope to internet TLS and forgetting signing roots, archives, vendors, and OT;
- copying national-security parameter requirements into an unrelated industry;
- setting a completion percentage before inventory coverage is known;
- allowing fallback without an owner, expiry, or retirement metric;
- treating a procurement roadmap as proof of deployed PQC.

## Stage exit checklist

- [ ] Accountable executive and migration lead are named.
- [ ] Every major area has an owner and scope status.
- [ ] Applicable jurisdictions and assurance requirements are recorded.
- [ ] Risk, evidence, fallback, exception, and secret-handling rules are approved.
- [ ] Funding and initial milestones cover discovery, testing, operations, and replacement.
- [ ] Suppliers and external partners have an engagement owner.
- [ ] The organization can explain what evidence would justify an operational PQC claim.

**Next:** [Part 02 — Discover and inventory](02-cryptographic-discovery-and-cbom.md).

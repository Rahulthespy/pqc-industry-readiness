# Governance and compliance crosswalk

PQC migration is a business and operational resilience program, not only a library upgrade. This crosswalk helps produce audit evidence; it does not claim legal compliance.

## 1. Accountability

| Role | Accountable activities |
| --- | --- |
| Executive risk owner | Approve risk appetite, funding, deadlines, exceptions, and residual risk |
| PQC migration lead | Maintain scope, roadmap, dependencies, metrics, and cross-functional delivery |
| Business/service owner | Supply data lifetimes, criticality, operational windows, and acceptance decisions |
| Cryptographic/security architecture | Approve standards, parameter sets, protocol profiles, crypto-agility, and review exceptions |
| Engineering and operations | Implement, test, deploy, observe, roll back, and maintain evidence |
| PKI/KMS/HSM owners | Manage trust anchors, key lifecycle, module policy, state safety, and relying-party coordination |
| Procurement/vendor management | Obtain dated supplier evidence, test commitments, lifecycle support, and contractual controls |
| Compliance/legal | Identify applicable jurisdictions, contracts, records requirements, and independent assurance needs |
| Red team/internal audit | Independently reproduce evidence and test policy gaps within written authorization |

A person or team can hold more than one role, but every role needs a named owner. Do not mark implementation review and independent verification as the same activity.

## 2. Evidence crosswalk

| Governance activity | NIST CSF 2.0 function | Illustrative ISO/IEC 27001:2022 Annex A alignment | PQC evidence |
| --- | --- | --- | --- |
| Set ownership, policy, risk criteria, and supplier expectations | GOVERN | 5.1 policies; 5.2 roles; supplier/cloud controls 5.19–5.23 | Signed charter, policy, RACI, budget, risk criteria, vendor requirements |
| Discover systems, data, cryptography, and dependencies | IDENTIFY | Asset and cryptography controls, including 8.24 | Inventory/CBOM, coverage ledger, data lifetimes, trust map, unknowns |
| Select approved algorithms and protect services | PROTECT | 8.24 cryptography; secure development/change controls | Architecture decisions, versioned profiles, test plans, release records |
| Observe algorithms and detect drift/fallback | DETECT | Logging, monitoring, and security-testing controls | Live observations, self-test events, alerts, exception expiry |
| Correct failures and handle cryptographic incidents | RESPOND | Incident planning and response controls | Runbooks, ownership, fallback/disable procedures, incident evidence |
| Restore service and trust safely | RECOVER | Continuity and recovery controls | Tested backup/restore, rollback, recovery validation, lessons learned |

The ISO mappings are illustrative and must be checked against the organization’s licensed standard, statement of applicability, and auditor expectations. CSF alignment is an organizational mapping, not a certification.

## 3. Regulatory and standards filter

For every system, answer:

1. Which countries, sectors, contracts, and customers apply?
2. Is NIST guidance voluntary, contractual, or mandatory for this system?
3. Does a national-security profile such as CNSA 2.0 apply? If not, do not copy its parameter requirements by assumption.
4. Is FIPS 140-3 validation required, and does the exact module/version/environment/mode meet it?
5. Do NCSC milestones, EU coordinated-roadmap activities, or national requirements apply?
6. Are archived data, signatures, or firmware required to remain usable beyond the migration window?
7. What independent audit or customer evidence is required?

Relevant primary references include:

- [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final): NIST transition approach and scoped federal dates;
- [NCSC migration timelines](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines): UK 2028/2031/2035 milestones;
- [EU Recommendation 2024/1101](https://eur-lex.europa.eu/eli/reco/2024/1101/oj/eng): coordinated Member State roadmap for public administration and critical infrastructure;
- [ETSI TR 103 619](https://www.etsi.org/deliver/etsi_tr/103600_103699/103619/01.01.01_60/tr_103619v010101p.pdf): inventory, migration planning, and execution;
- [CISA product categories](https://www.cisa.gov/resources-tools/resources/product-categories-technologies-use-post-quantum-cryptography-standards): current procurement categories and the warning that key-establishment migration can precede signatures/authentication.

Do not translate these into a generic statement that “the law requires ML-KEM by 2030.” Scope and jurisdiction matter.

## 4. Minimum audit pack

Keep organization-specific material in a controlled evidence store, not in this public repository.

- approved scope, exclusions, and inaccessible areas;
- current inventory/CBOM with evidence type and observation date;
- data/signature lifetime and trust-blast-radius rationale;
- algorithm/protocol selection decisions and standard references;
- supplier answers, contracts, roadmap dates, and unanswered items;
- KAT/ACVP evidence and CMVP certificate scope where applicable;
- interoperability, negative, downgrade, performance, recovery, and red-team results;
- release/configuration identifiers and approved-mode evidence;
- fallback rates, classical dependencies, exceptions, owners, and expiry;
- rollback and retirement approval;
- self-test history, alert handling, and independent review.

## 5. Exception record

Every exception should contain:

- system and exact cryptographic function;
- current algorithm, target, and reason migration cannot proceed;
- business and security impact, including data/signature lifetime and trust reach;
- compensating controls that actually reduce exposure;
- owner, approval authority, start date, expiry, and next review;
- vendor/dependency blocker and evidence that it remains valid;
- retirement or reassessment trigger.

An exception without expiry is an unowned risk, not a migration plan.

## 6. Reporting language

Use precise statements:

- “The delivered documentation states support for ML-KEM-768 in product version X.”
- “The reviewed staging configuration enables X25519MLKEM768.”
- “On 6 December 2026, the test client observed X25519MLKEM768 with valid certificate authentication on the named staging endpoint.”
- “The certificate chain remains ECDSA; authentication has not migrated.”
- “The system passed the listed tests within the stated scope; no compliance conclusion is implied.”

Avoid “quantum-proof,” “unbreakable,” “fully secure,” or “PQC certified” without a precise, valid certification scope.

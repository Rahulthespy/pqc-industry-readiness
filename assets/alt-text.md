# Visual assets and alternative text

The repository cover is an editable SVG with a rendered PNG for reliable GitHub display. The three overview JPG visuals were generated with Nano Banana Pro for this guide and reviewed for technical labels. The six series SVG infographics are generated locally by `tools/generate_series_infographics.py`, with embedded accessible titles/descriptions and automated label checks. All visuals are explanatory, not normative. The written guides and cited primary sources control if a diagram is ambiguous.

## `pqc-readiness-cover.png` and `pqc-readiness-cover.svg`

**Short alt text:** PQC Implementation and Readiness Guide for Industry: govern, discover, prioritize, design, verify, and assure.

**Long description:** A blue and teal cover shows a shield containing a lock beside the project title. The subtitle reads “Discover. Prioritize. Migrate. Verify. Assure.” Six numbered stage labels read Govern, Discover, Prioritize, Design, Verify, and Assure. The footer identifies NIST FIPS 203, 204, and 205, crypto-agility, and evidence at every gate. The SVG contains the same accessible title and description and serves as the editable source.

## `pqc-migration-lifecycle.jpg`

**Short alt text:** Six stages of the PQC migration lifecycle: govern, discover, prioritize, design, verify and deploy, and assure.

**Long description:** A six-step flow begins with accountable ownership, scope, and policy; proceeds to inventory, CBOM, and vendor discovery; prioritizes by data lifetime, exposure, and trust; designs with ML-KEM, ML-DSA, and crypto-agility; verifies and deploys using known-answer tests, interoperability, and canaries; and continuously assures through observation, self-tests, and improvement. The footer states: hybrid where standardized, readers before writers, and retire classical only after evidence.

## `pqc-readiness-gates.jpg`

**Short alt text:** Six readiness gates from ad hoc to operational, with evidence required at every gate.

**Long description:** Ascending gates run from level 0, ad hoc with unknown scope; level 1, governed with an accountable owner and policy; level 2, discovered with inventory and dependencies; level 3, designed with approved profiles and a migration plan; level 4, verified with known-answer, negative, and interoperability tests; to level 5, operational with live evidence and continuous self-tests. A gate passes only with evidence. Supported, enabled, negotiated, validated, and compliant are not equivalent. Hybrid key exchange can coexist with classical signatures and both must be reported.

## `pqc-validation-flow.jpg`

**Short alt text:** A validation flow separating TLS key establishment from certificate authentication, with authorized red-team tests.

**Long description:** A vendor claim and configuration lead to live observation and independent testing. A TLS 1.3 connection using X25519MLKEM768 is evaluated in two lanes: observe the negotiated hybrid group for key establishment, and inspect and verify the certificate signature for authentication. An authorized lab/red-team panel lists classical-only fallback, downgrade attempts, malformed or truncated input, and interoperability/load testing. A pass requires the expected algorithm, valid authentication, no unapproved fallback, and reproducible evidence. A warning notes that hybrid key exchange does not prove a post-quantum certificate.

## Series infographics

Each SVG has an embedded accessible title and description. The common layout is a five-step horizontal flow followed by a key-evidence panel, a stage-exit panel, and a short warning or principle.

### `series/stage-01-governance.svg`

**Short alt text:** Governance flows from executive sponsor to migration lead, scope and policy, funding and dates, then the evidence baseline.

**Long description:** Part 01 emphasizes authority and planning before migration. Key evidence includes the charter, owners, regulatory filter, risk policy, and supplier plan. The exit requires accountable ownership, approved scope, funded roadmap, and explicit evidence rules.

### `series/stage-02-discovery.svg`

**Short alt text:** Discovery flows across services and data, code and dependencies, runtime and certificates, vendors and OT, then coverage gaps.

**Long description:** Part 02 builds an owned inventory/CBOM with separated functions, current evidence, and explicit unknowns. A scanner match is a lead, not a live finding.

### `series/stage-03-prioritization.svg`

**Short alt text:** Prioritization flows from cryptographic function to exposure, data or signature lifetime, trust blast radius, and a ranked backlog.

**Long description:** Part 03 ranks confidentiality and signatures separately. Evidence includes default paths, harvest-now-decrypt-later exposure, relying parties, supplier blockers, and deadlines. The exit is a dated migration roadmap with owners, exceptions, and retirement triggers.

### `series/stage-04-architecture.svg`

**Short alt text:** Architecture flows from a FIPS profile to protocol selection, crypto-agility, size and performance, then readers before writers.

**Long description:** Part 04 uses final standards and standardized hybrids, never an invented combiner. Evidence includes exact versions, key/trust design, capacity budgets, rollback, and a build manifest.

### `series/stage-05-verification.svg`

**Short alt text:** Verification flows from final-standard known-answer tests to interoperability and capacity, negative and downgrade tests, a controlled canary, then live evidence.

**Long description:** Part 05 requires reproducible tests, independent review, and live evidence for the deployed scope. Hybrid key exchange does not prove post-quantum authentication.

### `series/stage-06-assurance.svg`

**Short alt text:** Operational assurance flows from startup self-tests to runtime observation, drift alerts, exception expiry, and classical retirement.

**Long description:** Part 06 maintains fresh evidence, alert ownership, fallback metrics, recovery tests, and approvals. Evidence expires; retest after every material change. Classical retirement requires evidence and approval.

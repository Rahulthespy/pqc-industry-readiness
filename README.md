# PQC Implementation & Readiness Guide for Industry

A source-linked, implementation-focused framework for post-quantum cryptography (PQC): cryptographic discovery, risk-based migration, interoperability, red-team validation, and continuous self-testing.

**Reference date:** 6 December 2026  
**Audience:** industry risk owners, security architects, engineers, procurement teams, auditors, and authorized red teams.  
**Status:** general guidance and reusable tooling. It is not an assessment of any organization, a compliance certificate, or a substitute for protocol-specific cryptographic review.

![Six stages of the PQC migration lifecycle: govern, discover, prioritize, design, verify and deploy, and assure.](assets/pqc-migration-lifecycle.jpg)

## Six-part PQC readiness series

**[Start the complete stage-by-stage series](series/README.md).** Each part includes detailed steps, an editable process flow, a matching infographic, evidence requirements, common failures, a worked fictional example, and stage-exit checks.

| Part | Stage | Deliverable |
| --- | --- | --- |
| [01](series/01-governance-and-strategy.md) | Govern and set strategy | Ownership, scope, policy, funding, and regulatory filter |
| [02](series/02-cryptographic-discovery-and-cbom.md) | Discover and inventory | Coverage-assessed inventory/CBOM and explicit unknowns |
| [03](series/03-risk-prioritization-and-roadmapping.md) | Prioritize and roadmap | Ranked, dated migration waves and exception ownership |
| [04](series/04-architecture-and-implementation.md) | Design and implement | Standards-based profiles, crypto-agility, and safe sequencing |
| [05](series/05-verification-red-team-and-deployment.md) | Verify, red-team, and deploy | KATs, interoperability, adverse tests, canaries, and live evidence |
| [06](series/06-operational-assurance-and-retirement.md) | Assure and retire | Continuous self-tests, drift response, and classical retirement |

## The central rule

**PQC support is not PQC deployment, and PQC deployment is not PQC assurance.**

A system can advertise a post-quantum algorithm but still negotiate classical key exchange, retain a classical certificate chain, accept an unapproved fallback, or run an unvalidated implementation. Record and test each cryptographic function separately.

| Claim | Minimum evidence |
| --- | --- |
| “The product supports PQC” | Current vendor documentation naming the exact algorithm, parameter set, protocol, and product version |
| “PQC is enabled” | Reviewed configuration plus the library/provider and product version |
| “PQC is in use” | Live observation of the negotiated algorithm or a successful verification operation |
| “The implementation is correct” | Final-standard known-answer tests, negative tests, and interoperability evidence |
| “The deployment meets our policy” | All applicable evidence, an approved exception process, and continuous drift detection |

## Start here

| Need | Resource |
| --- | --- |
| Assess organizational readiness | [Readiness framework](docs/01-readiness-framework.md) and [scorecard](templates/readiness-scorecard.md) |
| Plan and implement migration | [Implementation guide](docs/02-implementation-guide.md) and [migration plan](templates/migration-plan.md) |
| Prove that PQC is actually used | [Testing, red-team, and self-testing guide](docs/03-testing-and-assurance.md) |
| Adapt the framework to a sector | [Industry playbooks](docs/04-industry-playbooks.md) |
| Establish governance and audit evidence | [Governance and compliance crosswalk](docs/05-governance-and-compliance.md) |
| Create a cryptographic inventory | [Inventory template](templates/crypto-inventory.csv) |
| Assess suppliers | [Vendor questionnaire](templates/vendor-questionnaire.md) |
| Verify primary sources | [References and research notes](docs/references.md) |
| Check what was and was not tested | [Validation status](docs/validation-status.md) |

![Six readiness gates from ad hoc to operational, with evidence required at every gate.](assets/pqc-readiness-gates.jpg)

## Standards baseline

The core standards are final and ready for implementation. Protocol and vendor support must still be checked for the exact product version and use case.

| Function or activity | Primary reference | Practical use |
| --- | --- | --- |
| Key establishment | [NIST FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) | ML-KEM-512, ML-KEM-768, ML-KEM-1024 |
| General-purpose signatures | [NIST FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) | ML-DSA-44, ML-DSA-65, ML-DSA-87 |
| Stateless hash-based signatures | [NIST FIPS 205](https://csrc.nist.gov/pubs/fips/205/final) | SLH-DSA parameter sets; assess size and performance |
| Stateful firmware/software signatures | [NIST SP 800-208](https://csrc.nist.gov/pubs/sp/800/208/final) | LMS/XMSS only with robust state management |
| Secure KEM use | [NIST SP 800-227](https://csrc.nist.gov/pubs/sp/800/227/final) | KEM implementation and combination guidance |
| Crypto-agility | [NIST CSWP 39upd1](https://csrc.nist.gov/pubs/cswp/39/upd1/considerations-for-achieving-crypto-agility/final) | Replace algorithms without disrupting security or operations |
| TLS 1.3 hybrid key exchange | [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html) | X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024 |
| SSH hybrid key exchange | [RFC 10042](https://www.rfc-editor.org/rfc/rfc10042.html) | Standard ML-KEM/ECDH hybrid method names |
| ML-DSA in JOSE/COSE | [RFC 9964](https://www.rfc-editor.org/rfc/rfc9964.html) | ML-DSA algorithm identifiers and AKP keys |
| ML-DSA in X.509 | [RFC 9881](https://www.rfc-editor.org/rfc/rfc9881.html) | ML-DSA certificates and CRLs |
| ML-KEM in X.509 | [RFC 9935](https://www.rfc-editor.org/rfc/rfc9935.html) | ML-KEM public-key identifiers and private-key formats |

**Do not substitute pre-standard Kyber or Dilithium for final ML-KEM or ML-DSA.** They are not interchangeable. Use only a hybrid construction defined by the applicable protocol or a reviewed cryptographic standard—never a bespoke combiner.

### Dates that matter

These dates have different scopes; none should be presented as a universal industry law.

- [NIST IR 8547, final, October 2026](https://csrc.nist.gov/pubs/ir/8547/final): NIST will deprecate quantum-vulnerable public-key cryptography after **2030** and disallow it under NIST standards and guidelines after **2035**. Specified high-risk U.S. federal systems have earlier requirements: PQC key establishment by **31 December 2030** and digital signatures by **31 December 2031**. Read the report for the exact scope.
- [UK NCSC migration timelines](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines): complete discovery and an initial plan by **2028**, complete highest-priority migrations and refine the full roadmap by **2031**, and complete migration by **2035**.
- [EU Recommendation 2024/1101](https://eur-lex.europa.eu/eli/reco/2024/1101/oj/eng): coordinates Member State roadmaps for public administration and critical infrastructure, including cross-border interoperability.

Every organization still needs its own risk-based deadlines. Long data lifetimes, recorded-ciphertext exposure, long-lived trust anchors, slow hardware replacement, and external dependencies can require earlier action.

## Runnable checks

The tools use only the Python standard library. They never request private keys, passwords, session keys, or decrypted traffic.

### 1. Readiness evidence reporter

```bash
python3 tools/readiness_check.py examples/readiness-assessment.json
```

The fictional example deliberately shows a common partial migration: hybrid TLS key establishment is observed, while certificate authentication remains classical. The system is therefore **not fully post-quantum**.

Add `--strict` in CI to return a failure when operational or migration gaps remain:

```bash
python3 tools/readiness_check.py path/to/assessment.json --strict
```

### 2. Single-endpoint TLS 1.3 hybrid probe

Requires **OpenSSL 3.5 or later** and explicit authorization to test the endpoint. The command performs one connection, verifies the certificate and hostname, and records only connection metadata.

```bash
python3 tools/tls_pqc_probe.py api.example.com \
  --group X25519MLKEM768 \
  --output evidence/tls-api-example.json
```

The probe fails if the expected group is not negotiated, TLS 1.3 is not used, authentication fails, or the output cannot be parsed. It does not scan networks, test downgrade behavior, or prove that certificate signatures are post-quantum.

### Run repository tests

```bash
python3 -m unittest discover -s tests -v
```

## Continuous self-testing

A credible self-test service should:

1. enumerate the loaded cryptographic providers and available algorithm names;
2. run final-standard known-answer and pairwise consistency tests appropriate to the module;
3. execute a synthetic negotiation or signature-verification check against the expected profile;
4. test rejection of malformed inputs and unapproved algorithms in an authorized test environment;
5. compare runtime evidence with the approved inventory and configuration;
6. emit signed or integrity-protected, timestamped results without secret material; and
7. alert on drift, stale evidence, or a failed test.

Self-tests demonstrate expected behavior at a point in time. They do not prove mathematical security, eliminate implementation side channels, or replace independent validation.

![A validation flow separating TLS key establishment from certificate authentication, with authorized red-team tests.](assets/pqc-validation-flow.jpg)

## Responsible testing

- Test only systems you own or are explicitly authorized to assess.
- Prefer a staging environment that reproduces production configuration.
- Do not run downgrade, malformed-input, replay, load, or availability tests on production or safety-critical OT without written authorization and a safety/rollback plan.
- Never publish private keys, secret shared values, tokens, decrypted traffic, or a sensitive organization-specific cryptographic inventory.
- Treat scanner output and vendor statements as leads or claims—not findings about a live system.

## Repository layout

```text
assets/       Overview images, editable series infographics, and accessibility text
series/       Six detailed stage guides with flows, examples, and exit checks
docs/         Implementation, readiness, assurance, sector, and governance guides
examples/     Clearly labelled fictional assessment data
templates/    Inventory, scorecard, migration, vendor, and evidence templates
tools/        Dependency-free readiness and TLS evidence tools
tests/        Unit and local integration tests
.github/      Continuous validation workflow
```

## Contributing and responsible disclosure

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md). Technical changes should cite primary standards, distinguish final standards from drafts, and include tests for tooling changes.

## License and citation

Documentation and original visual assets are released under [CC BY 4.0](LICENSES/CC-BY-4.0.txt); software is released under the [MIT License](LICENSES/MIT.txt). See [CITATION.cff](CITATION.cff).

The three overview JPGs were generated with **Nano Banana Pro** and reviewed for technical labels. The six series infographics are accessible, editable SVGs generated by `tools/generate_series_infographics.py`. All diagrams are explanatory, not normative; the cited standards and protocol specifications govern.

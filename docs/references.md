# References and research notes

Primary sources were reviewed for this guide on **6 December 2026**. Final standards, informational guidance, and drafts are labelled separately. Product/library support changes faster than algorithm standards; always check the exact installed version and current security advisories.

## NIST algorithm and implementation standards

| Source | Status used here | What it supports in this guide |
| --- | --- | --- |
| [FIPS 203 — ML-KEM](https://csrc.nist.gov/pubs/fips/203/final) | Final, 13 August 2024; official page carries a 17 November 2025 planning note/errata reference | ML-KEM function and three parameter sets; implementation update tracking |
| [FIPS 204 — ML-DSA](https://csrc.nist.gov/pubs/fips/204/final) | Final, 13 August 2024; official page carries planning notes/errata references | General-purpose ML-DSA signatures and update tracking |
| [FIPS 205 — SLH-DSA](https://csrc.nist.gov/pubs/fips/205/final) | Final, 13 August 2024 | Stateless hash-based signatures |
| [SP 800-208](https://csrc.nist.gov/pubs/sp/800/208/final) | Final | LMS/XMSS for suitable software/firmware uses and the importance of state management |
| [SP 800-227 — Recommendations for KEMs](https://csrc.nist.gov/pubs/sp/800/227/final) | Final, September 2025 | Secure KEM implementation, use, and combination |
| [CSWP 39upd1 — Considerations for Achieving Crypto Agility](https://csrc.nist.gov/pubs/cswp/39/upd1/considerations-for-achieving-crypto-agility/final) | Final, December 2025; updated 29 June 2026 | Crypto-agility definition and architectural practices |
| [NIST PQC project](https://csrc.nist.gov/projects/post-quantum-cryptography) | Current project page | Readiness to use the principal standards; Falcon/FN-DSA and HQC remain in ongoing standardization |
| [NIST PQC FAQ](https://csrc.nist.gov/projects/post-quantum-cryptography/faqs) | Current guidance | Symmetric cryptography context; no assumption that AES must simply be replaced by PQC |

## Migration and readiness guidance

| Source | Status used here | What it supports |
| --- | --- | --- |
| [NIST IR 8547 — Transition to PQC Standards](https://csrc.nist.gov/pubs/ir/8547/final) ([PDF](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)) | Final, October 2026 | Function-specific migration, HNDL, hybrid coexistence, NIST deprecation after 2030/disallowance after 2035, and separately scoped accelerated U.S. federal deadlines |
| [NCSC — Timelines for migration to PQC](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines) | Government guidance published 20 March 2025 | 2028/2031/2035 milestones, discovery, dependency mapping, parallel PKI, testing, sector and OT considerations |
| [CISA/NSA/NIST — Quantum-Readiness](https://www.cisa.gov/resources-tools/resources/quantum-readiness-migration-post-quantum-cryptography) | Joint factsheet, August 2023 | Roadmaps, useful inventories, supply-chain engagement, and vendor responsibilities |
| [CISA/ASD ACSC/NSA — Questions to Ask Your Vendors](https://www.cisa.gov/resources-tools/resources/post-quantum-questions-ask-your-vendors) | Current joint guidance page, November 2026 | Structured assessment of vendor transparency and migration readiness |
| [CISA — Product Categories Using PQC Standards](https://www.cisa.gov/resources-tools/resources/product-categories-technologies-use-post-quantum-cryptography-standards) | Current procurement guidance page, January 2026 | Available product categories and the warning that many are not fully quantum resistant because signatures/authentication can remain classical |
| [CISA — Automated Cryptographic Discovery and Inventory Strategy](https://www.cisa.gov/resources-tools/resources/strategy-migrating-automated-post-quantum-cryptography-discovery-and-inventory-tools) | Current strategy page, November 2026 | Automated discovery/inventory context; its stated FCEB assessment purpose is not generalized into an industry mandate |
| [ETSI TR 103 619](https://www.etsi.org/deliver/etsi_tr/103600_103699/103619/01.01.01_60/tr_103619v010101p.pdf) | Technical report, July 2020 | Three stages: inventory, migration planning, execution; trust, supplier, and business-process considerations |
| [EU Recommendation 2024/1101](https://eur-lex.europa.eu/eli/reco/2024/1101/oj/eng) | Official Journal recommendation, 11 April 2024 | Coordinated Member State roadmaps and cross-border interoperability |
| [NIST SP 1800-38 practice-guide page](https://www.nccoe.nist.gov/publications/practice-guide/migration-post-quantum-cryptography-nist-sp-1800-38-practice-guide) | Searchable NCCoE page still identifies preliminary draft material | Listed for project context only; no claim in this guide depends on treating a draft as final |

## Protocol standards and engineering guidance

| Source | Status used here | What it supports |
| --- | --- | --- |
| [RFC 10024 — PQ/T Hybrids for TLS 1.3](https://www.rfc-editor.org/rfc/rfc10024.html) | Standards Track, August 2026 | Three final-standard ML-KEM/ECDHE hybrid groups; TLS 1.3 use; obsolete pre-standard Kyber code points |
| [RFC 9954 — Hybrid Key Exchange in TLS 1.3](https://www.rfc-editor.org/rfc/rfc9954.html) | Standards Track framework | Hybrid TLS design context; not a licence to invent a different combiner |
| [RFC 10042 — PQ SSH](https://www.rfc-editor.org/rfc/rfc10042.html) | Informational, August 2026 | Three ML-KEM/ECDH SSH method names and protocol behavior |
| [RFC 9370 — Multiple Key Exchanges in IKEv2](https://www.rfc-editor.org/rfc/rfc9370.html) | Standards Track | IKEv2 multiple-key-exchange framework |
| [RFC 9964 — ML-DSA for JOSE and COSE](https://www.rfc-editor.org/rfc/rfc9964.html) | Standards Track, May 2026 | ML-DSA identifiers, AKP keys, and exact size examples |
| [RFC 9881 — ML-DSA in Certificates](https://www.rfc-editor.org/rfc/rfc9881.html) | Standards Track, October 2025 | ML-DSA X.509 certificates/CRLs and private-key consistency testing; ML-DSA is not Dilithium |
| [RFC 9935 — ML-KEM in Certificates](https://www.rfc-editor.org/rfc/rfc9935.html) | Standards Track, March 2026 | ML-KEM X.509 identifiers/formats and consistency testing; ML-KEM is not Kyber; TLS role caution |
| [RFC 9958 — PQC for Engineers](https://www.rfc-editor.org/rfc/rfc9958.html) | Informational, June 2026 | Engineering impacts, KEM/signature properties, size/performance, and migration context |
| [OpenSSH PQC page](https://www.openssh.com/pq.html) | Current implementation guidance | OpenSSH-specific support is version-dependent and separate from the RFC profile |

## Testing and validation

| Source | Status used here | What it supports |
| --- | --- | --- |
| [NIST ACVP-Server](https://github.com/usnistgov/ACVP-Server) | Official NIST project repository | Automated Cryptographic Validation Protocol resources, test-vector generation/validation material, and implementation-version linkage |
| [NIST CMVP — FIPS 140-3 standards](https://csrc.nist.gov/projects/cryptographic-module-validation-program/fips-140-3-standards) | Official program guidance | CMVP authority, independent laboratories, ISO/IEC 19790 and 24759 relationship, derived tests and security-policy requirements |
| [NIST CMVP validated modules](https://csrc.nist.gov/projects/cryptographic-module-validation-program/validated-modules) | Official validation records | Verify exact module, version, environment, algorithm, and approved-mode scope |
| [CycloneDX CBOM](https://cyclonedx.org/capabilities/cbom/) and [1.6 JSON schema](https://cyclonedx.org/docs/1.6/json/) | Current format documentation | Cryptographic inventory representation; an inventory is evidence, not proof of live behavior |
| [OpenSSL 3.5 ML-KEM provider documentation](https://docs.openssl.org/3.5/man7/EVP_PKEY-ML-KEM/) | Official versioned documentation | ML-KEM availability in OpenSSL 3.5 default/FIPS providers and consistency-test options |
| [OpenSSL group API history](https://www.openssl.org/docs/manmaster/man3/SSL_get_shared_group.html) | Official API documentation | ML-KEM and hybrid ECDH/PQ group support added in OpenSSL 3.5 |
| [OpenSSL 3.5 `s_client`](https://docs.openssl.org/3.5/man1/openssl-s_client/) and [`list`](https://docs.openssl.org/3.5/man1/openssl-list/) | Official versioned command documentation | Single-endpoint TLS observation, certificate/hostname verification, provider and algorithm inventory |
| [NSA CNSA 2.0 algorithm guidance](https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF) | Official national-security guidance | Referenced only where that profile applies; not treated as a universal industry profile |

## Research boundaries

- No organization’s live systems were assessed for this publication.
- No vendor product was certified, endorsed, or declared vulnerable.
- No private keys, tokens, passwords, session secrets, or decrypted traffic were used.
- The readiness levels and test identifiers are this repository’s original framework, not a NIST/ISO certification scheme.
- The ISO/IEC 27001 mapping is illustrative; users must consult the applicable licensed standard and their auditor.
- Draft algorithm/protocol work is excluded from the production baseline unless explicitly identified and independently approved.
- The included TLS wrapper was tested locally with simulated OpenSSL output. A real PQC endpoint was not contacted during repository preparation; users must validate it in their own authorized environment.

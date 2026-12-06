# Part 04 — Design and implement

**Stage outcome:** an approved, standards-based target profile and a working implementation that preserves security, interoperability, operations, and future crypto-agility.

![Stage 4 architecture and implementation flow](../assets/series/stage-04-architecture.svg)

## What this stage means

Implementation is not a find-and-replace of algorithm names. ML-KEM establishes shared secrets; ML-DSA and SLH-DSA provide signatures; protocols, certificates, key management, and stored formats determine how those primitives can safely be used.

This stage converts the prioritized roadmap into exact standards, versions, configuration, code, trust operations, capacity budgets, and migration sequencing.

## Inputs

- ranked inventory and migration waves from Part 03;
- applicable policy, jurisdiction, and module-validation requirements;
- installed protocol/library/product versions and vendor evidence;
- reader/writer, trust, data-format, and external dependencies;
- size, latency, memory, throughput, availability, and recovery requirements;
- approved test and evidence environments.

## Process flow

```mermaid
flowchart LR
    A[Select final algorithm and parameter policy] --> B[Select standardized protocol profile]
    B --> C[Design crypto-agile interfaces and policy]
    C --> D[Engineer size, performance, keys, and trust]
    D --> E[Upgrade readers and verifiers first]
    E --> F[Introduce approved hybrid or PQC]
    F --> G[Package versioned build and evidence]
```

## Step 1 — choose the primitive by function

| Need | Final standard | Options | Design responsibility |
| --- | --- | --- | --- |
| Key establishment | [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) | ML-KEM-512, ML-KEM-768, ML-KEM-1024 | Select parameter set through policy and protocol profile; follow [SP 800-227](https://csrc.nist.gov/pubs/sp/800/227/final) |
| General signatures | [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) | ML-DSA-44, ML-DSA-65, ML-DSA-87 | Match policy, ecosystem, object size, and assurance needs |
| Stateless hash-based signatures | [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final) | SLH-DSA parameter sets | Test signature size and operational cost |
| Stateful software/firmware signatures | [SP 800-208](https://csrc.nist.gov/pubs/sp/800/208/final) | LMS/XMSS and variants | Guarantee one-time-key state safety across every operational event |

NIST’s [PQC project](https://csrc.nist.gov/projects/post-quantum-cryptography) says the principal standards can and should be used. It continues work on Falcon/FN-DSA and HQC; do not describe those ongoing efforts as final FIPS standards unless their status changes.

Check the official FIPS pages for planning notes and errata. Final ML-KEM is not the earlier Kyber submission, and final ML-DSA is not Dilithium.

## Step 2 — choose the protocol profile, not only the primitive

| Use | Standard reference | Implementation checkpoint |
| --- | --- | --- |
| TLS 1.3 hybrid key exchange | [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html) | `X25519MLKEM768`, `SecP256r1MLKEM768`, or `SecP384r1MLKEM1024`; observe actual negotiation |
| SSH hybrid key exchange | [RFC 10042](https://www.rfc-editor.org/rfc/rfc10042.html) | Exact ML-KEM/ECDH method name; host/user signature migration remains separate |
| IKEv2 multiple key exchange | [RFC 9370](https://www.rfc-editor.org/rfc/rfc9370.html) | Confirm equipment/profile support; do not infer PQC from IKEv2 alone |
| JOSE/COSE signatures | [RFC 9964](https://www.rfc-editor.org/rfc/rfc9964.html) | Exact ML-DSA algorithm and `AKP` key representation; strict allow-lists |
| ML-DSA X.509 certificates/CRLs | [RFC 9881](https://www.rfc-editor.org/rfc/rfc9881.html) | Correct identifiers, chain behavior, and private-key consistency checks |
| ML-KEM X.509 keys | [RFC 9935](https://www.rfc-editor.org/rfc/rfc9935.html) | Correct role and format; not automatically a TLS authentication-certificate replacement |

A standardized hybrid is defined by the relevant protocol or reviewed cryptographic standard. Do not concatenate secrets, invent a key derivation, or create a custom composite signature unless an applicable standard and expert-reviewed profile explicitly define that construction.

## Step 3 — design crypto-agility

[NIST CSWP 39upd1](https://csrc.nist.gov/pubs/cswp/39/upd1/considerations-for-achieving-crypto-agility/final) describes crypto-agility as replacing/adapting algorithms while preserving security and ongoing operations.

Implement five controlled layers:

1. **Policy:** approved algorithms, parameters, protocols, fallback, validation, exceptions, and expiry.
2. **Providers:** maintained libraries/modules with exact versions, approved mode where required, and no application-authored primitives.
3. **Protocols/formats:** versioned identifiers, strict parsing, negotiated capabilities, and standardized hybrid/parallel behavior.
4. **Applications:** algorithm-independent interfaces and capacity handling rather than scattered hard-coded suites.
5. **Evidence:** build manifests, runtime observations, tests, validation scope, and configuration drift.

Crypto-agility is not “accept any algorithm.” It is the ability to move between explicitly approved profiles through controlled change.

## Step 4 — design hybrid and coexistence semantics

For hybrid key establishment, verify that the protocol derives security from the defined combination. A successful connection does not reveal whether both components operated correctly unless the protocol and tests establish that behavior.

For dual or composite signatures, define whether:

- any one valid component is sufficient;
- every component is required;
- legacy readers accept only the classical part;
- new verifiers require the PQC part;
- stripping one component causes rejection when policy requires both.

Do not assume “two signatures” means quantum-safe authentication. The verifier’s policy and standardized construction decide the result.

Classical and PQC systems can also coexist without being a hybrid transaction. Parallel certificate chains or distinct algorithm profiles are different from a combined cryptographic operation; record them accurately.

## Step 5 — migrate PKI, keys, and trust deliberately

For PKI:

- create and distribute new PQC trust anchors according to an approved ceremony/policy;
- update CAs, issuance, revocation/status, and relying-party validation;
- consider parallel classical/PQC chains where supported;
- inventory every trust store, cached root, offline verifier, and firmware root;
- expire or revoke classical trust only after approved migration evidence;
- test archived signatures and delayed verification.

For KMS/HSM and key operations:

- verify exact firmware/module/version and algorithm scope;
- test import/export formats and pairwise consistency with lab keys;
- retain only public identifiers and metadata in inventory/evidence;
- review random-number generation and side-channel controls through provider/specialist guidance;
- keep production key rotation, deletion, and ceremonies as human-approved operational actions.

For LMS/XMSS, one-time-key reuse is a critical safety failure. Test signing-state allocation, persistence, concurrency, clustering, backup, restore, failover, and disaster recovery in isolated lab conditions. An unsafe clone or restore must be blocked.

## Step 6 — engineer for size and operational limits

PQC keys, ciphertexts, and signatures can be larger than classical equivalents. RFC 9964 lists an ML-DSA-65 public key of 1,952 bytes and signature of 3,309 bytes; use those as budgeting examples, not performance predictions.

Measure the complete path:

- TLS/SSH handshake size and latency;
- packet fragmentation, MTU, proxies, firewalls, and load balancers;
- certificate/CRL, token, header, cookie, DNS, QR-code, and database limits;
- HSM/KMS throughput and object limits;
- constrained-device CPU, memory, energy, storage, and update bandwidth;
- cache, session resumption, connection pooling, and retry storms;
- malformed-input handling and resource exhaustion under authorized lab tests.

Set measurable budgets before deployment. A correct algorithm that breaks readers or exceeds a safety/availability budget is not a successful migration.

## Step 7 — implement readers before writers

A safe general sequence is:

1. inventory readers, writers, stored objects, offline parties, and external peers;
2. upgrade readers/verifiers with strict version and algorithm handling;
3. distribute trust anchors and prove verification;
4. introduce standardized hybrid or parallel PQC;
5. switch producers/writers under version control;
6. observe live use and legacy fallback;
7. resolve exceptions and remaining peers;
8. disable classical-only operation only after approval and evidence;
9. retain narrowly defined legacy-use processing for already protected information where needed.

Test rollback so it restores service without silently weakening the approved policy. Do not first introduce PQC and remove classical support in the same change unless an authorized closed-system plan explicitly requires that cutover.

## Step 8 — bind evidence to the exact build

Record:

- algorithm/parameter and protocol profile;
- source and configuration change references;
- library/provider, firmware, appliance, and dependency versions;
- module certificate and approved-mode scope where applicable;
- object/packet/performance measurements;
- KAT, negative, interoperability, and recovery test status;
- known remaining classical functions and fallback behavior;
- deployment, rollback, monitoring, and evidence-refresh instructions.

A vendor’s “supports PQC” statement remains stated evidence until the delivered configuration is independently observed and tested.

## Worked fictional example

Example Industries approves a fictional TLS pilot using `X25519MLKEM768` because its selected TLS 1.3 profile and both test peers support RFC 10024. The design separately records that the ECDSA certificate chain has not migrated.

For the firmware root, architects do **not** choose LMS/XMSS merely because it is standardized. They first require a state-safety design for manufacturing, update servers, backup, and recovery. If that cannot be guaranteed, they evaluate an approved ML-DSA profile and ecosystem support instead.

Before writers change, the fictional team upgrades API clients and firmware verifiers, sets packet/object budgets, tests old-reader behavior, and defines fallback logging. These are design examples, not real deployment results.

## Common failures

- substituting Kyber/Dilithium for final ML-KEM/ML-DSA;
- enabling a hybrid group while forgetting certificate/signature migration;
- creating a bespoke hybrid combiner or signature wrapper;
- putting an ML-KEM certificate into an unsupported TLS role;
- choosing LMS/XMSS without provable state controls;
- changing signers before verifiers and archived readers;
- discovering packet, token, HSM, or memory limits after production rollout;
- recording algorithm availability as a validated module or live deployment.

## Stage exit checklist

- [ ] Every target is final, approved, and appropriate to the function and protocol.
- [ ] Exact product/library/module versions and validation scope are recorded.
- [ ] Hybrid, parallel, dual-signature, and coexistence semantics are unambiguous.
- [ ] Key, trust, state, backup, recovery, and rollback behavior is designed and tested in the lab.
- [ ] Size, latency, memory, storage, and throughput meet approved budgets.
- [ ] Readers/verifiers and trust stores are migrated before dependent writers.
- [ ] Classical fallback, exceptions, and retirement criteria are configured and observable.
- [ ] The build is packaged with reproducible test and configuration evidence.

**Next:** [Part 05 — Verify, red-team, and deploy](05-verification-red-team-and-deployment.md).

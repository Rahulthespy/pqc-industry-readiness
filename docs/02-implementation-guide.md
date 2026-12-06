# PQC implementation guide

This guide turns readiness findings into an implementable migration. Use final algorithm standards, final or explicitly approved protocol profiles, maintained cryptographic libraries, and a staged deployment plan.

## 1. Select the primitive by function

| Need | Standard option | Selection cautions |
| --- | --- | --- |
| Establish a shared secret | **ML-KEM** — [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) | Choose ML-KEM-512/768/1024 through organizational policy and the protocol profile. Follow [SP 800-227](https://csrc.nist.gov/pubs/sp/800/227/final) for secure KEM use. |
| General digital signatures | **ML-DSA** — [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) | Select ML-DSA-44/65/87 by policy, ecosystem support, capacity, and assurance needs. |
| Stateless hash-based signatures | **SLH-DSA** — [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final) | Conservative hash-based option; test larger/slower signature operations and format limits. |
| Firmware/software signatures with controlled state | **LMS/XMSS** — [SP 800-208](https://csrc.nist.gov/pubs/sp/800/208/final) | Never reuse a one-time signature key. Backup, restore, clustering, and failover need explicit state controls. |

NIST states that these principal standards can and should be put into use. Falcon/FN-DSA and HQC remain part of ongoing standardization on the [NIST PQC project page](https://csrc.nist.gov/projects/post-quantum-cryptography); do not represent them as final FIPS standards unless that status changes.

FIPS 203 and FIPS 204 have planning notes/errata on their official pages. Track those updates and the exact library version used. Final-standard ML-KEM and ML-DSA must not be confused with the earlier Kyber and Dilithium submissions.

## 2. Use standardized protocol profiles

### TLS 1.3

[RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html) defines:

- `X25519MLKEM768`;
- `SecP256r1MLKEM768`;
- `SecP384r1MLKEM1024`.

These are TLS 1.3 hybrid groups. Enabling TLS 1.3 alone is not enough; observe the group actually negotiated. Do not use obsolete experimental Kyber code points as evidence of final-standard ML-KEM.

**Key establishment and authentication remain separate.** A hybrid group can protect session confidentiality while the server certificate and chain still use RSA or ECDSA. Record both results.

Regulated deployments must check approved-mode and module-validation requirements for the selected group and implementation. An algorithm appearing in a library does not by itself establish FIPS 140-3 module validation.

### SSH

[RFC 10042](https://www.rfc-editor.org/rfc/rfc10042.html) defines the informational PQ/T hybrid methods:

- `mlkem768x25519-sha256`;
- `mlkem768nistp256-sha256`;
- `mlkem1024nistp384-sha384`.

Verify both client and server support and the negotiated method. SSH key exchange migration does not automatically migrate host-key or user-key signatures.

### JOSE and COSE

[RFC 9964](https://www.rfc-editor.org/rfc/rfc9964.html) specifies ML-DSA for JOSE/COSE and the `AKP` key type. Use the exact registered algorithm and key representations, strict algorithm allow-lists, and versioned verification behavior. Update verifiers before requiring producers to sign only with PQC.

### X.509 and PKI

- [RFC 9881](https://www.rfc-editor.org/rfc/rfc9881.html): ML-DSA in X.509 certificates and CRLs.
- [RFC 9935](https://www.rfc-editor.org/rfc/rfc9935.html): ML-KEM key identifiers and private-key formats in X.509.

An ML-KEM certificate is not automatically a drop-in replacement for a TLS authentication certificate; RFC 9935 explicitly notes that TLS use would require significant protocol changes. Choose the protocol-standardized role rather than inferring it from the presence of an X.509 identifier.

For an enterprise PKI, plan new PQC trust anchors, CA and end-entity issuance, revocation/status services, trust-store distribution, and every relying party. Parallel classical and PQC chains are often easier to stage than an unreviewed custom hybrid certificate design. The [NCSC migration guidance](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines) discusses parallel PKI operation and the need to complete certificate migration before authentication is quantum-secure.

### Stored data and archives

Separate symmetric data encryption from asymmetric key wrapping or transport. Shor’s algorithm does not apply to AES or hashes; [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) does not expect a transition away from existing symmetric standards as part of PQC. Where an RSA/ECC key wraps a data-encryption key, inventory and migrate that asymmetric dependency using a supported standard profile. Preserve access to archived data, coordinate readers before writers, and never design a bespoke hybrid wrapper.

Email, document, and application-specific formats require their own current standardized profiles and ecosystem support. Do not assume that an ML-KEM or ML-DSA implementation alone makes S/MIME, OpenPGP, a token format, or a proprietary protocol ready.

### IPsec/IKEv2

Use the standardized multiple-key-exchange approach in [RFC 9370](https://www.rfc-editor.org/rfc/rfc9370.html) where supported by the equipment and required profile. Validate the exact implementation rather than assuming that an IKEv2 upgrade implies PQC support.

## 3. Build crypto-agility into the architecture

[NIST CSWP 39upd1](https://csrc.nist.gov/pubs/cswp/39/upd1/considerations-for-achieving-crypto-agility/final) defines crypto-agility as the capability to replace and adapt cryptographic algorithms while preserving security and ongoing operations.

A practical architecture has:

1. **A cryptographic policy layer** — approved algorithms, parameter sets, protocol versions, fallback rules, evidence requirements, and exception expiry.
2. **A provider/library layer** — maintained implementations, explicit version inventory, approved-mode configuration where required, and no application-authored primitives.
3. **A protocol/format layer** — versioned identifiers, strict parsing, dual-signature or parallel-chain support only where specified, and negotiated capability discovery.
4. **An application layer** — algorithm-independent interfaces, no scattered hard-coded suites, and explicit handling of larger keys, ciphertexts, and signatures.
5. **An evidence layer** — runtime observations, test results, build attestations, module-validation references, drift detection, and exception status.

Crypto-agility does not mean accepting every algorithm. It means changing between **approved** algorithms through controlled configuration and tested interfaces.

## 4. Engineer for size, performance, and failure

PQC changes more than an algorithm string. Test:

- handshake and packet sizes, fragmentation, MTU behavior, proxies, firewalls, and middleboxes;
- certificate, CRL, token, header, cookie, DNS, QR-code, and database field limits;
- key generation, encapsulation/decapsulation, signing, and verification latency;
- memory, CPU, storage, bandwidth, and energy on constrained devices;
- HSM/KMS firmware, slot, object, and throughput limits;
- caches, resumption, connection pooling, and load-balancer behavior;
- malformed/truncated input rejection and error handling;
- rollback and recovery without silently weakening policy.

For scale, RFC 9964 records an ML-DSA-65 public key of **1,952 bytes** and a signature of **3,309 bytes**. These are examples for budgeting, not universal performance predictions. Measure the complete protocol and product path.

## 5. Sequence migration without breaking relying parties

Use this order unless a controlled environment supports a coordinated cutover:

1. **Discover readers and writers.** Include stored data, delayed verification, offline devices, external partners, and archived signatures.
2. **Upgrade verifiers/readers first.** They must recognize the new version and reject malformed or unauthorized algorithms.
3. **Introduce standardized hybrid or parallel PQC.** Preserve classical interoperability only for an approved migration window.
4. **Switch producers/writers.** Use versioned formats and monitor failures.
5. **Observe the running estate.** Identify peers that still negotiate or require classical-only behavior.
6. **Close exceptions or migrate remaining peers.** Assign each fallback to an owner and expiry.
7. **Disable classical-only operation by policy.** Do this only after evidence shows it is safe and authorized.
8. **Retain legacy verification only where required.** “Legacy use” for already protected data is distinct from continuing to create new vulnerable protection.

Never remove the classical component in the same change that first introduces PQC unless the human-approved plan explicitly requires a coordinated closed-system cutover and rollback has been tested.

## 6. Migrate key and trust operations safely

- Record key ownership, purpose, identifier, algorithm, parameter set, lifetime, and relying parties—never private key material.
- Use maintained libraries, HSMs, KMS services, and validated modules appropriate to the required assurance level.
- Test key import/export formats and consistency checks using only lab keys.
- Protect random-number generation and side-channel resistance through provider guidance and specialized review.
- For LMS/XMSS, test state persistence, backup, restore, clustering, disaster recovery, and rollback so that one-time keys cannot be reused.
- Protect the migration control plane itself: policy changes, trust-store distribution, signing-key ceremonies, and evidence integrity.
- Keep key rotation, deletion, production changes, and vendor actions as explicit human-approved operational tasks.

## 7. Procure for verifiable readiness

Use [CISA’s 2026 vendor-readiness guidance](https://www.cisa.gov/resources-tools/resources/post-quantum-questions-ask-your-vendors) and the [vendor questionnaire](../templates/vendor-questionnaire.md). Require suppliers to state:

- exact standardized algorithms, parameter sets, protocol profiles, and product versions;
- whether capability is roadmap, supported, enabled by default, or observed in the delivered configuration;
- final-standard identifiers rather than only “Kyber” or “Dilithium”;
- KAT/ACVP evidence, CMVP certificate number and scope where applicable, and independent security review;
- behavior when a peer does not support PQC and controls for fallback;
- key management, HSM/KMS, firmware, and update dependencies;
- size/performance measurements and constraints;
- CBOM/SBOM and vulnerability-response support;
- migration dates, end-of-life commitments, test access, and evidence update cadence.

[CISA’s product-category list](https://www.cisa.gov/resources-tools/resources/product-categories-technologies-use-post-quantum-cryptography-standards) identifies widely available PQC-capable categories, but cautions that many have mainly migrated key establishment and are **not fully quantum resistant** because signatures/authentication may remain classical. Procurement should therefore require function-level evidence.

## 8. Release gates

A production release is ready only when:

- [ ] The target algorithms and protocol profiles are final and approved for this use.
- [ ] All dependencies and external peers are named, with no unowned blocker.
- [ ] Final-standard KATs and required validation evidence pass for the exact version.
- [ ] Interoperability, malformed-input, fallback, capacity, and failure tests pass.
- [ ] Authentication and key establishment results are both recorded.
- [ ] The approved configuration is observable at runtime.
- [ ] Logs contain no private keys, secret shared values, tokens, or decrypted payloads.
- [ ] Rollback and recovery are tested without creating an unapproved downgrade path.
- [ ] Classical fallback and retirement dates are approved and monitored.
- [ ] Continuous self-tests and evidence refresh are operational.

Proceed to the [testing and assurance guide](03-testing-and-assurance.md) for the concrete validation plan.

# Part 02 — Discover and inventory

**Stage outcome:** a coverage-assessed, owned inventory of public-key uses, their dependencies and lifetimes, with evidence labels and explicit unknowns.

![Stage 2 discovery flow](../assets/series/stage-02-discovery.svg)

## What this stage means

A cryptographic inventory is not a list of product names or scanner matches. It records distinct cryptographic functions, where their evidence exists, who controls them, what data or trust depends on them, and how confidently the organization knows their current state.

A CBOM is a **Cryptographic Bill of Materials**: a structured representation of cryptographic assets. [CycloneDX supports CBOM](https://cyclonedx.org/capabilities/cbom/), but the format does not establish discovery coverage or live behavior.

## Inputs

- approved scope and owners from Part 01;
- service maps, asset inventories, network diagrams, and data classifications;
- source repositories, dependency manifests, build and deployment configuration;
- certificate, PKI, KMS/HSM, cloud, identity, and vendor records;
- approved read-only observation methods;
- inventory template and controlled evidence store.

## Process flow

```mermaid
flowchart LR
    A[Services and data] --> B[Code, dependencies, and configuration]
    B --> C[Certificates, protocols, and runtime observation]
    C --> D[Vendors, partners, OT, and archives]
    D --> E[Classify function and evidence]
    E --> F[Coverage review and owned unknowns]
```

## Step 1 — discover top-down and bottom-up

**Top-down discovery** begins with business services and follows data, identity, trust, and supplier dependencies. It prevents an inventory made only of convenient source repositories.

**Bottom-up discovery** examines code, dependencies, configuration, certificates, protocols, and running systems. It finds cryptography that architecture documents omitted.

Use both. Reconcile them into one record per distinct fact rather than counting every call site as a separate risk.

## Step 2 — search every cryptographic plane

| Plane | Places to inspect | Commonly missed dependencies |
| --- | --- | --- |
| Application | Source, libraries, token/document formats, encryption/wrapping, SDKs | Wrapped keys, indirect library calls, archived readers |
| Transport | TLS, SSH, VPN, service mesh, API gateways, proxies, load balancers | Key exchange versus certificate signatures; internal links |
| Identity | SAML/OIDC/JWT where applicable, device credentials, federation, directory | Shared signing roots and cached verifier keys |
| PKI/key operations | Roots, intermediates, leaf certificates, CRL/status, HSM/KMS, trust stores | Firmware or appliance firmware controlling the real operation |
| Build and release | Code/package/container signing, provenance, update verification | Third-party signers and offline verifiers |
| Data lifecycle | Backups, archives, object stores, partner transfers, disaster recovery | Delayed verification and old decryption/wrapping formats |
| External estate | SaaS, managed services, support access, partners, OT/IoT | Vendor-controlled algorithms and non-upgradeable devices |

Do not open private keys or secret stores. Record public identifiers, algorithm, parameter set, purpose, location, owner, and public fingerprint where needed.

## Step 3 — classify each function before judging risk

| Function | Examples | Quantum-risk reasoning |
| --- | --- | --- |
| Key exchange | TLS, SSH, IKEv2, messaging | Recorded traffic can face harvest-now-decrypt-later exposure |
| Public-key encryption | RSA-OAEP, ECDH-based encryption, secure email | Recorded ciphertext can face future decryption |
| Asymmetric wrapping at rest | Envelope encryption, backups, sealed secrets | Exposure depends on whether ciphertext can leave control and data lifetime |
| Signature | Certificates, tokens, firmware, packages, documents, commits | Future forgery for as long as relying parties trust the vulnerable key |
| Symmetric/hash | AES, SHA-2, HMAC | Not broken by Shor’s algorithm; assess under separate symmetric/hash policy |

A single TLS connection normally requires separate key-establishment and authentication records. Do not merge them because they share a hostname.

Quantum-vulnerable families include RSA, ECDSA, ECDH, EdDSA, X25519, X448, finite-field Diffie-Hellman, DSA, and ElGamal. Key size or a larger curve does not change that classification.

## Step 4 — label evidence honestly

- **Stated:** a vendor page, contract, internal document, or interview.
- **Code:** source, dependency, build, or configuration review.
- **Live:** a read-only observation of the running system.
- **Tested:** reproducible KAT, negative, interoperability, performance, or recovery results.
- **Independently verified:** someone other than the implementer reproduced the scoped result.

Record evidence source, timestamp, version, environment, and expiry. “No evidence found” is not evidence of absence. An inaccessible component is `needs validation` or `blocked`.

Live observation must remain read-only and scoped: known endpoints only, no address-range/port scanning, no authentication guessing, no secret export, and no load. One handshake is enough for an observation; adversarial behavior belongs in the authorized test stage.

## Step 5 — create useful inventory records

For each distinct use, record:

- service/system, environment, owner, and criticality;
- function, protocol, algorithm, parameter set/key size, and product/library version;
- public key/certificate identifier and trust anchor where applicable;
- data and signature lifetimes;
- exposure, reachability, default/optional status, and relying parties;
- control owner and supplier/dependency;
- evidence kind, source, observation date, and observed algorithm;
- migration target, blocker, priority, deadline, rollback, and retirement criteria.

Use the [cryptographic inventory template](../templates/crypto-inventory.csv). Convert the reviewed inventory to CBOM when tooling or exchange requirements justify it; do not publish a sensitive organization-specific inventory in this public repository.

## Step 6 — measure discovery coverage

Maintain a coverage ledger for every repository, system group, corporate area, and supplier group:

| Status | Meaning |
| --- | --- |
| Covered | Named methods were completed and evidence reviewed |
| Partial | Some named sources or dependencies remain unchecked |
| Blocked | Access is unavailable; the exact blocker and owner are recorded |
| Out of scope | An approved scope decision, not an accidental omission |
| Needs validation | A fact or claim requires a specific check |

Review gaps by asking: where could cryptography exist that none of my methods can see? Include imported appliances, unmanaged partner endpoints, archived data, offline devices, and recovery environments.

## Worked fictional example

Example Industries’ public API initially appears as “TLS 1.3 enabled.” Discovery splits it into:

1. `EX-API-KEX`: intended `X25519MLKEM768` hybrid key establishment, supported by configuration but not yet observed;
2. `EX-API-AUTH`: an ECDSA P-256 server-certificate chain observed in the staging environment;
3. `EX-API-PARTNER`: a partner connection whose vendor supplies only a stated roadmap;
4. `EX-FW-ROOT`: a long-lived firmware-signing root trusted by many devices;
5. `EX-ARCHIVE`: backups whose asymmetric wrapping method needs validation.

The fictional inventory therefore has three different kinds of uncertainty: configured but not live, stated but not tested, and unknown. None is marked “PQC ready.”

## Common failures

- reporting scanner matches as confirmed live findings;
- listing only internet-facing TLS and omitting signing and stored-data dependencies;
- calling hybrid key exchange “fully post-quantum TLS” while certificates remain classical;
- recording symmetric AES or HMAC as vulnerable to Shor’s algorithm;
- keeping duplicate records for every library call rather than one distinct fact;
- dropping inaccessible systems instead of recording coverage gaps;
- storing private keys or decrypted traffic as inventory evidence.

## Stage exit checklist

- [ ] Top-down service mapping and bottom-up technical discovery are reconciled.
- [ ] Each public-key use has a function, owner, version, lifetime, and evidence label.
- [ ] Key establishment and signatures/authentication are separate records.
- [ ] Trust anchors, relying parties, vendors, archives, recovery, and external systems are considered.
- [ ] Coverage is measured; every unknown has a named check and owner.
- [ ] No secret material is present in the inventory or evidence artifacts.
- [ ] Existing hybrid/PQC uses are recorded as progress, not assumed correct without tests.

**Next:** [Part 03 — Prioritize and roadmap](03-risk-prioritization-and-roadmapping.md).

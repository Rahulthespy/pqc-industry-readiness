# Industry playbooks

The standards are shared, but exposure, replacement cycles, safety, and dependencies differ. These playbooks prioritize discovery and assurance; they do not claim that a particular regulation mandates a particular algorithm.

## Financial services and insurance

**Priority assets**

- customer/partner TLS and API connections carrying long-lived sensitive data;
- HSMs, KMS, PKI, identity and transaction-signing services;
- payment and interbank links, managed file transfer, archives, and backups;
- code, document, and transaction verification with long trust lifetimes.

**Implementation focus**

- map shared HSM/KMS and service-provider dependencies before changing applications;
- test partner interoperability and the order of verifier/signer migration;
- separate key establishment from signature authentication in every evidence record;
- include archived records and delayed verification, not only live traffic.

**Red-team focus**

- classical fallback at API gateways, service meshes, and partner connections;
- certificate-chain and trust-store inconsistencies across regions;
- signature-policy bypass through old token/key formats;
- restore and disaster-recovery paths that reintroduce old providers or keys.

## Healthcare, pharmaceuticals, and medical devices

**Priority assets**

- health and research records with long confidentiality lifetimes;
- connected medical devices and their update/verification roots;
- laboratory, partner, cloud, and remote-support links;
- device firmware and safety-critical command channels.

**Implementation focus**

- inventory embedded components and vendor-controlled update paths;
- budget constrained memory, power, packet sizes, and field replacement;
- protect availability and patient safety during testing;
- coordinate new roots and verification updates before new signature requirements.

**Red-team focus**

- perform active tests only in approved clinical/engineering labs;
- test malformed inputs and recovery without risking a live device or patient service;
- verify that maintenance and recovery modes do not bypass signature policy;
- track devices that cannot be upgraded as replacement or risk-acceptance decisions.

## Telecommunications and network operators

**Priority assets**

- core, transport, management, and customer-facing network protocols;
- routers, base stations, VPNs, orchestration, and network-function update systems;
- long-lived hardware roots and multi-vendor interoperability;
- wholesale, roaming, and partner connections.

**Implementation focus**

- use protocol-specific profiles and multi-vendor test beds;
- measure larger handshakes and signatures across network paths and middleboxes;
- coordinate firmware, network management, and hardware refresh cycles;
- maintain clear support matrices for each software and hardware version.

**Red-team focus**

- downgrade and preference manipulation between different vendors;
- fragmentation, MTU, proxy, and load-balancer behavior;
- management-plane separation and classical fallback;
- update and rollback channels, including offline network segments.

## Industrial control systems, OT, and manufacturing

**Priority assets**

- remote access and IT/OT boundary connections;
- engineering workstations, historians, control-system management, and update services;
- field devices, sensors, proprietary protocols, and embedded trust anchors;
- safety and integrity functions where authenticity matters more than confidentiality.

**Implementation focus**

- map zones, dependencies, physical access, maintenance windows, and non-upgradeable devices;
- align migration with planned maintenance/replacement rather than forcing unsafe changes;
- modernize protocols and key management where legacy protocols cannot support PQC;
- use gateways or isolation only as explicitly reviewed risk controls, not as proof that the device itself migrated.

**Red-team focus**

- no active downgrade, replay, fuzzing, or load testing on live control networks without written authorization and a safety plan;
- reproduce vendor equipment in a lab and include fail-safe behavior;
- test restore/failover and stale trust stores;
- report uncertainty where proprietary cryptography cannot be observed.

The [NCSC migration guidance](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines) specifically highlights OT/ICS constraints, physical access, proprietary protocols, integrity, and long replacement cycles.

## Government, defense supply chain, and regulated infrastructure

**Priority assets**

- high-value/high-impact and cross-border services;
- national or enterprise PKI, identity, secure communications, and archives;
- procurement and supplier chains with long service lives;
- systems subject to formal cryptographic policy or national-security profiles.

**Implementation focus**

- identify the exact jurisdiction, system categorization, acquisition rules, and approved algorithm profile;
- use [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) for its stated NIST/federal transition scope;
- where applicable, use the current [NSA CNSA 2.0 guidance](https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF) rather than substituting a general industry parameter choice;
- track [EU coordinated-roadmap activity](https://eur-lex.europa.eu/eli/reco/2024/1101/oj/eng) and national implementations where relevant.

**Red-team focus**

- approved-mode and module-certificate scope, not just algorithm availability;
- cross-agency/cross-border interoperability and trust distribution;
- supplier evidence authenticity and reproducibility;
- accelerated deadline exceptions and unsupported-system replacement.

## Cloud, SaaS, and digital services

**Priority assets**

- tenant-facing TLS, internal service mesh, APIs, and control-plane connections;
- KMS/HSM, identity, token, container, package, and release signing;
- customer backups, archives, and long-lived encrypted objects;
- managed-service and customer-managed key configurations.

**Implementation focus**

- distinguish provider responsibility from tenant responsibility;
- expose current negotiated-algorithm and authentication evidence to customers;
- test multi-region/version skew, load balancers, SDKs, and resumption;
- track managed-service updates as claims until independently observed in the tenant’s actual path.

**Red-team focus**

- region, cluster, SDK, and tenant configuration drift;
- old SDK/token formats and fallback;
- control-plane and signing dependencies omitted from external TLS tests;
- restore and rollback paths that silently revert cryptographic policy.

## Automotive, IoT, and connected products

**Priority assets**

- firmware update and secure-boot roots;
- backend, mobile, diagnostic, and partner connections;
- constrained devices with long field lives or difficult physical servicing;
- manufacturing provisioning and trust-store injection.

**Implementation focus**

- upgrade verifiers and backend infrastructure before requiring new device signatures;
- measure memory, energy, bandwidth, storage, and update-image size on actual hardware;
- consider LMS/XMSS only where one-time-key state can survive manufacturing, update, backup, and recovery safely;
- plan for devices that cannot be updated and document their end-of-life controls.

**Red-team focus**

- cloned/restored device state and rollback protection;
- manufacturing and service-mode verification bypass;
- malformed update packages and partial downloads;
- interoperability between old devices and migrated backends.

## Software, package, and document ecosystems

**Priority assets**

- code, package, container, firmware, document, and release signing;
- build identities, provenance, timestamping, and verification tools;
- archived signatures and offline/air-gapped verifiers;
- third-party signing services and trusted roots.

**Implementation focus**

- map who verifies, when, and with which version before changing signers;
- use versioned formats and ML-DSA profiles where standardized, such as [RFC 9964](https://www.rfc-editor.org/rfc/rfc9964.html) for JOSE/COSE;
- maintain legacy verification for already signed objects only under a documented policy;
- distribute new trust anchors before requiring new signatures.

**Red-team focus**

- wrong-algorithm and key-type acceptance;
- stripping one component of a dual-signature construction where all components are required;
- old verifier behavior and archived-object availability;
- build/restore paths that revert to classical signing roots.

## Cross-sector minimum

Regardless of sector:

- maintain an owned, current cryptographic inventory;
- distinguish key establishment, authentication, and signatures;
- use final-standard algorithms and protocol-defined hybrids;
- measure operational impact on real infrastructure;
- authorize and isolate adversarial testing;
- monitor classical fallback and evidence freshness;
- retain no secret material in assessment artifacts;
- assign every unknown and exception to an owner and expiry.

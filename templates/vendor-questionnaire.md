# Supplier PQC readiness questionnaire

Use with the current [CISA/ASD ACSC/NSA vendor-readiness guidance](https://www.cisa.gov/resources-tools/resources/post-quantum-questions-ask-your-vendors). Record the product, exact version, environment, respondent, response date, and evidence for every answer.

## Product and inventory

1. Which cryptographic functions does the product perform: key establishment, public-key encryption, authentication, signing, firmware/software verification, or another use?
2. Which algorithms, parameter sets, protocol profiles, libraries, HSMs/KMS, trust anchors, and external services implement each function?
3. Can you provide a current CBOM/SBOM and dependency/version map? Which components are not covered?
4. Which cryptography is controlled by you, the customer, or a third party?

## Standards and delivery status

5. Do you support final ML-KEM (FIPS 203), ML-DSA (FIPS 204), and SLH-DSA (FIPS 205) where applicable? Name every exact parameter set and protocol profile.
6. Are any advertised implementations based on pre-standard Kyber, Dilithium, experimental code points, or Internet-Drafts? Identify them explicitly.
7. For each capability, is it roadmap, preview, supported, enabled by default, or observed in the delivered configuration? Provide evidence.
8. Which TLS 1.3, SSH, IKEv2, JOSE/COSE, X.509, firmware, or other profiles are implemented? Cite exact RFCs/standards and versions.
9. Are key establishment and certificate/signature authentication both migrated? If not, which classical dependencies remain?

## Testing and assurance

10. Provide final-standard KAT/ACVP evidence tied to the exact implementation and parameter set.
11. Provide CMVP certificate number, module/version/environment, approved-mode instructions, and algorithm scope where FIPS 140-3 applies.
12. Describe negative, malformed-input, downgrade, interoperability, performance, recovery, and side-channel/security review testing. Provide reproducible evidence.
13. Which clients, peers, middleboxes, hardware, and prior versions have been tested? Which combinations remain unsupported?
14. How are self-tests run at startup, after update, and during operation? What happens on failure? Can a failure silently enable classical fallback?

## Migration and operations

15. What is the migration sequence for verifiers, signers, trust anchors, stored data, offline devices, and external partners?
16. What classical fallback remains, how is it controlled/logged, and when will it be disabled?
17. How are rollback, backup/restore, clustering, failover, and disaster recovery handled without weakening policy?
18. If LMS/XMSS is used, how is one-time-key state protected across all operational events?
19. What are measured key, ciphertext, signature, certificate, packet, CPU, memory, storage, and latency impacts?
20. How are configuration drift, algorithm inventory changes, evidence expiry, and vulnerabilities reported?

## Commercial and lifecycle commitments

21. Provide dated migration milestones and the support/end-of-life policy for each affected product and hardware generation.
22. Which capabilities require new hardware, licenses, firmware, professional services, or customer downtime?
23. Will you provide a test environment and independent verification access? Under what conditions?
24. How and how often will evidence be refreshed after releases or standards changes?
25. Who is the accountable technical contact, and how are PQC security defects disclosed and remediated?

## Assessment result

- Evidence accepted / missing:
- Demonstration required:
- Contractual milestone required:
- Unresolved classical dependencies:
- Risk owner and exception expiry:
- Next verification date:

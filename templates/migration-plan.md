# PQC migration plan

## 1. System and ownership

- Business service and system:
- Environments and locations:
- Business owner / technical owner / risk approver:
- Assessment date and target completion:
- Applicable jurisdictions, contracts, and required validation:
- Scope, exclusions, and inaccessible dependencies:

## 2. Current-state inventory

Link the controlled inventory/CBOM and evidence records. Do not include private keys or secret values.

| Use ID | Function and protocol | Current algorithm/parameters | Data/signature lifetime | Exposure and trust reach | Product/library/version | Evidence/date |
| --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |

## 3. Target profile

| Use ID | Target standard and parameter set | Standardized hybrid or parallel approach | Approved fallback | Validation requirement |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |

- Policy and architecture decision records:
- Crypto-agility changes:
- Key/KMS/HSM/PKI changes:
- Trust-anchor distribution plan:
- Data-format/version changes:
- Size, latency, memory, storage, and throughput budgets:

## 4. Dependency sequence

1. Readers/verifiers to upgrade:
2. Trust stores and relying parties to update:
3. Producers/writers to migrate:
4. External partners/vendors and agreed dates:
5. Stored/archived data and delayed verification:
6. Legacy devices or protocols requiring replacement/isolation:

State why the order is safe and who approved it.

## 5. Verification plan

| Test ID | Environment and version | Method/vector source | Expected result | Evidence owner | Result/link |
| --- | --- | --- | --- | --- | --- |
| CONF-01 |  | Final-standard KATs |  |  |  |
| CONF-02 |  | Malformed/mutated input |  |  |  |
| PROT-01 |  | Live protocol/profile observation |  |  |  |
| NEG-01 |  | Classical-only/fallback attempt |  |  |  |
| NEG-02 |  | Downgrade attempt in authorized lab |  |  |  |
| INT-01 |  | Interoperability matrix |  |  |  |
| PERF-01 |  | Capacity/performance |  |  |  |
| OPS-01 |  | Startup and continuous self-tests |  |  |  |
| STATE-01 |  | LMS/XMSS state safety, if applicable |  |  |  |

Written authorization, test window, and rollback owner for red-team testing:

## 6. Deployment and rollback

- Pilot/canary population:
- Deployment steps and approvers:
- Live observation and success metrics:
- Alert thresholds and response owner:
- Rollback trigger and tested procedure:
- Method to prevent rollback becoming an unapproved downgrade:
- Business continuity/safety controls:

## 7. Classical retirement

- Fallback allowed during migration and why:
- Clients/partners still requiring classical support:
- Fallback measurement and reporting:
- Exception owner and expiry:
- Criteria to disable classical-only operation:
- Legacy-use access to already protected information:
- Final verification and approval:

## 8. Continuous assurance

- Startup and runtime self-tests:
- Evidence freshness/expiry:
- Inventory/CBOM update trigger:
- Provider/version and advisory review:
- Independent retest frequency or trigger:
- Next roadmap review:

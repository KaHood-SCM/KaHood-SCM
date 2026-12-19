# CR-003 — Impact Analysis: Online Payment Gateway Integration

## 1. Change Request Information

| Field | Details |
|---|---|
| Project | KaHood Tracker |
| CR ID | CR-003 |
| Change category | High-risk system enhancement |
| Proposed requester | System / Security Architect |
| Affected baseline | `v1.0.0-prod` |
| Target release | Future release — proposed for deferral from v1.1.0 |
| Priority | Low for the current release |
| Overall risk | High |
| Approval authority | Configuration Control Board (CCB) |
| Document status | Draft — pending evaluation and decision |
| Related GitHub issue | https://github.com/KaHood-SCM/KaHood-SCM/issues/25 |

## 2. Description and Justification

**Description:** Integrate an external online payment gateway into KaHood to allow customers to pay for their orders digitally. The proposed system would verify transaction outcomes through the payment provider and update the corresponding order payment status.

**Justification:** The enhancement could improve customer convenience, reduce manual payment verification and streamline order processing by providing an integrated payment mechanism.

**Proposed scope:** Payment initiation, provider integration, verified transaction status and handling of successful, pending, cancelled or failed payments. Specific providers, charges, refund procedures and operational requirements have not yet been selected.

## 3. Affected Configuration Items (CIs)

| Potentially affected CI | Expected change if approved | Responsible role |
|---|---|---|
| Software Requirements Specification (SRS) | Introduce payment processing, transaction verification, security and failure-handling requirements. | PM |
| Software Design Description (SDD) | Define payment workflow, external API integration and payment status handling. | Architect |
| System architecture diagram | Show the connection to the external payment service and trust boundaries. | Architect |
| Entity Relationship Diagram (ERD) | Review payment transaction entities, order relationships and status attributes. | Architect |
| UML use case diagram | Add customer payment and payment verification use cases. | Architect |
| Order management / checkout source code | Integrate payment initiation, verified status updates and failure handling. | Lead Developer |
| KH-DB-001 — Database schema and scripts | Add payment references and transaction/status records if required; preserve order history. | Lead Developer |
| Application configuration and dependencies | Manage gateway credentials, environment settings and integration dependencies securely. | Lead Developer / CM |
| KH-TST-001 — Test cases | Add sandbox integration, authorization, transaction consistency and error-handling tests. | QA Lead |
| KH-TST-002 — Test results | Record verification of the future payment-enabled release if implemented. | QA Lead |
| KH-TST-003 — Regression log | Record regression testing of existing order and checkout functions if implemented. | QA Lead |
| Release notes | Describe payment support only if the feature is approved, implemented and verified. | CM |

Confirm all actual CI IDs and file paths against the team's CI Register. Because deferral is proposed, these CIs are **potentially affected rather than modified**.

## 4. Impact Analysis

| Dimension | Level | Assessment |
|---|---|---|
| Cost | High | Potential transaction fees, integration and maintenance costs, additional development resources and security verification. Actual provider fees and budget requirements are unknown until evaluated. |
| Time / Schedule | High | Requires provider selection, API integration, database and design changes, sandbox setup, security testing, failure handling and regression testing. Estimated 5–10 or more working days, depending on scope, provider onboarding and team capacity. |
| Technical / Security Risk | High | Incorrect payment verification, credential exposure, duplicate transactions, inconsistent order/payment records, external service outages and confidentiality risks could affect the integrity and reliability of the system. |
| Functionality | High | Changes the existing checkout and order-processing workflow. Introduces dependencies on a third-party service and requires consistent handling of payment and order states. |

## 5. Risk Assessment and Mitigation

| Risk | Rating | Mitigation required before reconsideration |
|---|---|---|
| False or unauthorized payment confirmation | High | Verify transaction status on the server with the provider; do not trust client-side status alone. |
| Duplicate transaction or inconsistent order state | High | Define transaction identifiers, idempotency, database consistency checks and reconciliation procedures. |
| Exposure of credentials or sensitive payment information | High | Use a suitable hosted payment flow, store secrets securely outside version control and conduct a security/privacy review. |
| Payment provider downtime or failed callbacks | High | Define timeout, retry, reconciliation and failure-handling procedures; test outages in a sandbox. |
| Schedule and budget overrun | High | Confirm the provider, resource allocation, acceptance criteria and schedule before authorization. |

KaHood's baseline release notes also identify unresolved store-deletion data integrity issues and outstanding confidentiality verification. These limitations increase the need for caution before extending the system to payment handling.

## 6. Alternatives and Reconsideration Criteria

- Retain the current approved checkout and payment process for v1.1.0.
- Prioritize approved defect corrections and lower-risk enhancements.
- Reassess gateway alternatives and costs in a future release.
- Reconsider only when the team has an agreed payment design, budget, sufficient schedule, secure credential handling, a sandbox environment, completed confidentiality checks and evidence of reliable database integrity.

## 7. Recommended Decision

**Proposed CCB decision: DEFER.**

Although the enhancement may offer long-term operational value, its technical complexity, security implications, external dependencies, cost uncertainty and additional testing requirements exceed the reasonable scope and resources of the current release.

If the CCB formally defers CR-003, retain the GitHub issue and record the decision, rationale and reconsideration criteria in the CSA board and Change Log. Do not create an implementation branch, modify the baseline CIs or include this feature in v1.1.0.

## 8. Formal CCB Decision Record

| Field | Record |
|---|---|
| Actual decision | Pending |
| CCB members and votes | [Record actual votes] |
| Decision rationale / remarks | [Record review comments] |
| Decision date | [Insert date] |
| Implementation PR | Not applicable if deferred |
| Target release | To be determined if reconsidered |

> Planning assumptions: the impact levels and effort estimate are preliminary. The proposed deferral is not an actual CCB decision. No payment provider has been selected, no cost has been incurred and no configuration item has been modified by this draft.

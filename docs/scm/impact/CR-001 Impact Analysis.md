# CR-001 — Impact Analysis: PDF Order Report Export

## 1. Change Request Information

| Field | Details |
|---|---|
| Project | KaHood Tracker |
| CR ID | CR-001 |
| Change category | New requirement |
| Requester | Project Manager |
| Affected baseline | `v1.0.0-prod` |
| Proposed target release | `v1.1.0` |
| Priority | Medium |
| Overall risk | Medium |
| Approval authority | Configuration Control Board (CCB) |
| Document status | Approved with Conditions — Implemented, Verified and Closed |
| Related GitHub issue | https://github.com/KaHood-SCM/KaHood-SCM/issues/23 |

## 2. Description and Justification

**Description:** Introduce PDF export functionality that enables authorized users to generate and download order reports directly from the existing KaHood order management interface.

**Justification:** The feature reduces manual preparation of order reports and provides a consistent format for printing, administrative review and record-keeping.

**Proposed scope:** Generate a readable PDF containing the selected orders and relevant order details. Retain the existing order management and tracking functions. Automated email delivery, payment integration and advanced analytics are outside the scope.

## 3. Affected Configuration Items (CIs)

| Potentially affected CI | Expected change | Responsible role |
|---|---|---|
| Software Requirements Specification (SRS) | Specify the new report export requirement and access restrictions. | PM |
| Software Design Description (SDD) | Describe the report generation component and interface. | Architect |
| System architecture diagram | Review whether the report generation component requires a diagram update. | Architect |
| Order management source code | Add the export control and PDF report generation logic. | Lead Developer |
| Application configuration and dependencies | Register and version any new PDF library and its configuration. | Lead Developer / CM |
| KH-TST-001 — Test cases | Add report generation, accuracy, authorization and failure-handling tests. | QA Lead |
| KH-TST-002 — Test results | Record verification results for the updated version without overwriting v1.0.0 evidence. | QA Lead |
| KH-TST-003 — Regression log | Record the regression tests performed after the change. | QA Lead |
| Release notes | Document the enhancement and known limitations in v1.1.0. | CM |

The database schema (KH-DB-001) is not expected to change if the report can use existing order data. Confirm the actual CI IDs and file paths against the team's CI Register before approval.

## 4. Impact Analysis

| Dimension | Level | Assessment |
|---|---|---|
| Cost | Low | Existing application and database resources can be reused. A compatible open-source PDF library may avoid licensing costs, but development, dependency evaluation and QA require staff effort. No external expenditure is established. |
| Time / Schedule | Medium | Estimated 1–2 working days for design, implementation, documentation, testing and review, subject to the selected library and report requirements. |
| Technical / Security Risk | Medium | Additional dependencies may introduce compatibility or maintenance problems. Report generation could expose order or customer information if authorization and store-level access restrictions are not enforced. Large reports may also affect response time. |
| Functionality | Medium | Adds a downloadable report while retaining existing order creation, management and tracking functionality. The report must accurately reflect the approved data selection and user permissions. |

## 5. Risk Assessment and Mitigation

| Risk | Rating | Proposed mitigation |
|---|---|---|
| Incompatible PDF library or PHP environment | Medium | Confirm supported PHP versions, pin the dependency version and test against the agreed reference environment. |
| Unauthorized access to order reports | High | Enforce authorization on the server, limit report data to permitted records, and verify confidentiality before release. |
| Inaccurate, missing or excessive report data | Medium | Compare generated PDFs with controlled sample orders; include only required fields. |
| Regression in existing order functions | Medium | Execute the existing order-management regression tests and check GitHub Actions results. |

## 6. Verification and Acceptance Criteria

- Authorized users can generate and download a valid, readable PDF order report.
- Report contents correspond to the selected order records and approved fields.
- Unauthorized users and users outside the permitted store scope cannot export restricted records.
- Empty results and generation failures are handled appropriately.
- Existing order management and tracking functions remain operational.
- Required GitHub Actions checks and relevant functional, authorization and regression tests pass.
- The SRS, SDD, CI Register, test evidence and change log are updated as applicable.


## 7. Recommended Decision

**Original proposed CCB decision: APPROVE, subject to review.**

The enhancement provides useful operational value with manageable effort and risk if the scope remains limited. Approval is conditional on dependency compatibility, server-side authorization checks, successful regression testing and completion of the affected documentation.

The originally proposed implementation branch was `feature/CR-001-pdf-export`.

Following CCB review and PM authorization, the actual implementation was carried out on `feature/23-order-pdf-export` and integrated into `develop` through PR #29.

The original recommendation is retained for historical traceability. The actual decision and implementation records are documented in Section 8.




## 8. Formal CCB Decision Record

| Field | Record |
|---|---|
| Actual decision | APPROVED WITH CONDITIONS |
| Decision date | 18 December 2026 |
| Approval authority | Configuration Control Board (CCB) |
| Configuration Manager | Approve with conditions |
| Lead Developer / Architect | Approve with Conditions |
| QA Lead | Approve with Conditions |
| Project Manager | Authorized implementation |
| Approval conditions | Dependency compatibility, report accuracy, server-side authorization, store isolation, CI Register updates and successful QA verification |
| Actual implementation branch | feature/23-order-pdf-export |
| Implementation PR | #29 |
| Implementation commit | 4ea19bb |
| Implementation merge | fe66e61 |
| Controlled QA PR | #30 |
| QA evidence commit | 8db0792 |
| QA integration merge | f7ea074 |
| Configuration audit | Completed; reconciliation actions recorded |
| Design reconciliation PR | #35 |
| Implementation status | Completed |
| Verification status | 8 Passed, 0 Failed, 0 Blocked |
| Target release | v1.1.0 |
| Formal closure | Closed |

### 8.1 Decision Evidence

- [Change Request and CCB Voting Record - Issue #23](https://github.com/KaHood-SCM/KaHood-SCM/issues/23)
- [PM Authorization](https://github.com/KaHood-SCM/KaHood-SCM/issues/23#issuecomment-7836313144)
- [Implementation PR #29](https://github.com/KaHood-SCM/KaHood-SCM/pull/29)
- [Controlled QA PR #30](https://github.com/KaHood-SCM/KaHood-SCM/pull/30)
- [Design Reconciliation PR #35](https://github.com/KaHood-SCM/KaHood-SCM/pull/35)

The original impact ratings and effort estimates are retained as planning assessments. They do not represent actual implementation costs or durations.

The original Product Baseline remains unchanged.


## 9. Post-Implementation Configuration Reconciliation

### 9.1 Actual Affected Configuration Items

| CI ID | Configuration Item | Previous Version | Updated Version | Status |
|---|---|---|---|---|
| KH-REQ-001 | SRS | 0.3 | 0.4 | Changed |
| KH-DES-001 | System Architecture | SDD 0.1 | SDD 0.4 | Changed through design reconciliation |
| KH-DES-003 | Use Case Diagram | 1.0 | 1.1 proposed | Changed through design reconciliation |
| KH-DES-004 | SDD | 0.1 | 0.4 draft | Changed |
| KH-SRC-003 | Order Management and Reports | 1.0 | 1.1 | Changed |
| KH-CFG-002 | GitHub Actions Workflow | 1.0 | 1.1 at CR-001 | Changed |
| KH-CFG-003 | PHP Dependencies | N/A | 1.0 | New |
| KH-TST-001 | Test Cases | 0.2 | 0.3 | Changed |
| KH-TST-002 | Test Results | 0.2 | CR-001 QA Results | Changed |
| KH-TST-003 | Regression Log | 0.2 | CR-001 Regression Update | Changed |

The CI versions reflect the CR-001 change and subsequent design reconciliation. Later changes introduced by CR-002 and CR-004 are recorded separately in the current CI Register.

The database schema and ERD data model remain unchanged.

### 9.2 Implementation Outcome

- Selected order PDF export was implemented under FR-027.
- Dompdf 3.1.6 was introduced as a controlled PHP dependency.
- Server-side authorization and store-level report restrictions were implemented.
- Existing order management and tracking functions were retained.
- No database schema modification was required.

### 9.3 Verification Outcome

| Test Case | Result |
|---|---|
| TC-027a - PDF content and accuracy | Pass |
| TC-027b - Authorization and store isolation | Pass |
| TC-027c - Input validation and limits | Pass |
| TC-027d - Dependency failure and recovery | Pass |
| TC-004 - Order checkout regression | Pass |
| TC-005 - Order status regression | Pass |
| TC-006 - Customer tracking regression | Pass |
| TC-016 - Store-specific order isolation | Pass |

Total: 8 Passed, 0 Failed, 0 Blocked.

Both GitHub Actions CI jobs passed for the tested implementation merge.

The QA verdict applies to the tested CR-001 scope and does not establish complete system verification.

### 9.4 Configuration Audit Reconciliation

The configuration audit identified missing design assets and inconsistencies between the original Design Baseline and the working design documentation.

PR #35 recovered the relevant design diagrams and reconciled the PDF export design references.

The recovered assets are recorded in the working configuration without modifying the original baseline tags.

CR-001 is closed. Final design acceptance remains subject to confirmation.

### 9.5 Supporting Configuration Records

- [CI Register](../../ci-register.md)
- [Requirements Traceability Matrix](../../requirements/traceability-matrix.md)
- [Configuration Status Accounting Report](../../csa/configuration-status-report.md)
- [CR-001 Controlled QA Report](../../qa/CR-001-controlled-qa.md)
- [CR-001 Developer Checks](../../qa/CR-001-developer-checks.md)
- [Regression Log](../../qa/Regression_Log.md)
- [Configuration Audit](../CR-001-configuration-audit.md)
- [Pipeline Evidence](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50277216570)

### 9.6 Closure Status

CR-001 has been approved, implemented and verified within the tested scope.

GitHub Issue #23 has been closed following implementation and verification, as confirmed by the Configuration Manager.

The final integrated regression tested revision `0341589` and was integrated through PR #39 (merge `42d8e9a`). The targeted release regression recorded 20 Passed, 2 Failed and 0 Blocked. The two pre-existing failures (TC-012 and TC-DR-005) remain pending PM disposition. CR closure does not constitute final release approval.

Evidence: [Issue #23](https://github.com/KaHood-SCM/KaHood-SCM/issues/23), [Final Integrated Regression Report](../../qa/Regression_v1.1.0.md), [PR #39](https://github.com/KaHood-SCM/KaHood-SCM/pull/39).

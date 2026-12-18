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
| Document status | Draft — pending evaluation and approval |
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

**Proposed CCB decision: APPROVE, subject to review.**

The enhancement provides useful operational value with manageable effort and risk if the scope remains limited. Approval should be conditional on dependency compatibility, server-side authorization checks, successful regression testing and completion of the affected documentation.

If approved, the Lead Developer should implement the feature on `feature/CR-001-pdf-export`, submit a pull request to `develop` referencing the actual CR issue, and obtain independent review and QA verification before release.

## 8. Formal CCB Decision Record

| Field | Record |
|---|---|
| Actual decision | Pending |
| CCB members and votes | [Record actual votes] |
| Approval conditions / remarks | [Record review comments] |
| Decision date | [Insert date] |
| Implementation PR | Pending |
| Verification and closure | Pending |

> Planning assumptions: impact levels, effort estimate and proposed approval are preliminary. They are not evidence of completed implementation, testing or an actual CCB vote. The original v1.0.0 baseline must remain unchanged.

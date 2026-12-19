
# Configuration Item (CI) Register

## KaHood Tracker System

| Document Information | Details |
|---|---|
| Project | KaHood-SCM |
| Document | Configuration Item Register |
| Version | 0.9 |
| Prepared By | Nur Izatul Wadiah Binti Tamin |
| Role | Configuration Manager (CM) |
| Last Updated | 19 December 2026 |
| Status | Reconciled - Pending PM Release Approval |

## 1. Purpose

This CI Register identifies and tracks the configuration items of the KaHood Tracker System throughout the software development and change control process.

It supports version control, requirement traceability, baseline management and Configuration Status Accounting (CSA).

## 2. CI Identification and Naming Convention

All configuration items shall follow the naming format:

KH-[TYPE]-[NNN]

- KH: KaHood Tracker System
- TYPE: Configuration item category
- NNN: Three-digit unique identification number

Example: KH-REQ-001

| Type | Description |
|---|---|
| REQ | Requirement Document |
| DES | Design Document |
| SRC | Source Code |
| DB | Database |
| CFG | Configuration File |
| DOC | Project and SCM Documentation |
| TST | Testing Document |

## 3. Versioning Convention

Each Configuration Item (CI) follows the MAJOR.MINOR versioning format.

- MAJOR: Significant approved changes.
- MINOR: Minor approved changes or draft revisions.

| Version | Description |
|---|---|
| 0.1 | Initial draft |
| 0.2 | Updated draft |
| 0.3 | Revised and consolidated draft |
| 1.0 | First approved baseline version |
| 1.1 | Minor approved change |
| 1.2 | Subsequent minor change |
| 2.0 | Major approved change |

CI versions assigned by the CM are separate from the Git release tags and existing document versions.

## 4. Baseline Records

| Baseline | Git Tag | Commit | Status |
|---|---|---|---|
| Requirement Baseline | v1.0.0-req | 49a0571 | Tagged |
| Design Baseline | v1.0.0-des | 3ff7bb3 | Tagged |
| Product Baseline | v1.0.0-prod | 76b0739 | Tagged |
| Updated Product Release | v1.1.0 | - | Pending Release Approval |

The original baseline tags and their contents are retained without modification.

The CI reconciliation covers develop through 42d8e9a, including the final integrated regression evidence merged through PR #39. The tested application revision was 0341589.

## 5. Configuration Item Register

| CI ID | CI Name | File / Path | Owner | Requirement Reference | Target Baseline | v1.0.0 | v1.1.0 (CR) | Status | Last Commit |
|---|---|---|---|---|---|---|---|---|---|
| KH-REQ-001 | Software Requirements Specification (SRS) | docs/requirements/srs.md | Ain | All requirements | REQ | 0.3 | 0.4 (CR-001 #23) | Changed | 4ea19bb |
| KH-DES-001 | System Architecture | docs/design/SDD.md Section 3, docs/design/component/, docs/design/deployment/ | Ain | All FR, NFR-005 | DES | SDD 0.1 | SDD 0.4 (#23, #24; design recovery) | Changed | feaa4de |
| KH-DES-002 | Entity Relationship Diagram (ERD) | docs/design/ERD.png | Naufal | DR-001 to DR-005 | DES | 1.0 | - | Baselined | 3ff7bb3 |
| KH-DES-003 | Use Case Diagram | docs/design/KaHood Use Case.png, docs/design/use-case/ | Aliff | Store, customer and developer use cases including FR-027 | DES | 1.0 | 1.1 proposed (CR-001 #23) | Changed | feaa4de |
| KH-DES-004 | Software Design Document (SDD) | docs/design/SDD.md, docs/design/class-diagram/, docs/design/activity/, docs/design/sequence/ | Ain | All FR, NFR and DR | DES | 0.1 | 0.4 draft (CR-001, CR-002, CR-004) | Changed | 5b6350c |
| KH-SRC-001 | Customer Menu and Homepage | public/index.php, public/menu.php, public/store_menu.php | Naufal | FR-003, FR-021, FR-025, NFR-002, NFR-003, NFR-004 | PROD | 1.0 | - | Baselined | 5f52542 |
| KH-SRC-002 | Store Administrator Authentication | public/admin/login.php, public/admin/login_act.php, public/admin/logout.php, app/admin_core/validation.php | Naufal | FR-001, FR-002, FR-011, NFR-001, NFR-008 | PROD | 1.0 | 1.1 (CR-002 #24) | Changed | 65faac9 |
| KH-SRC-003 | Order Management, Cart, Checkout and Reports | public/admin/order_new.php, public/admin/order_update*.php, public/admin/order_tracker.php, public/admin/order_cart*.php, public/admin/order_checkout*.php, public/admin/order_success.php, public/admin/order_report.php, app/admin_core/order_*.php | Naufal | FR-004, FR-005, FR-013, FR-014, FR-015, FR-016, FR-022, FR-024, FR-026, FR-027, NFR-006, NFR-007 | PROD | 1.0 | 1.1 (CR-001 #23) | Changed | 4ea19bb |
| KH-SRC-004 | Order Tracking, Cancellation and Feedback | public/tracking.php, public/tracking_cancel.php, public/tracking_star.php, public/insert.php, public/insert_autofill.php | Naufal | FR-006, FR-007, FR-018, FR-020, FR-021, FR-023, FR-024, NFR-002 | PROD | 1.0 | 1.1 (CR-004 #26) | Changed | 273097d |
| KH-SRC-005 | Menu, Category and Store Profile Management | public/admin/profile_menu.php, public/admin/profile.php, public/admin/profile_about_update_act.php and related files | Naufal | FR-008, FR-017, FR-025, FR-026 | PROD | 1.0 | - | Baselined | 5f52542 |
| KH-SRC-006 | System Administration | public/dev/, app/dev_core/ | Naufal | FR-010, FR-012, FR-019, NFR-001, NFR-008 | PROD | 1.0 | - | Baselined | 5f52542 |
| KH-DB-001 | Database Schema and Historical Test Data | database/schema.sql, database/seed.sql | Naufal | DR-001 to DR-006, NFR-005, NFR-006 | PROD | 1.0 | - | Baselined | 0e5df5e |
| KH-CFG-001 | Database and Environment Configuration | database/connect.example.php, .env.example | Naufal | DR-006, NFR-005, NFR-008 | PROD | 1.0 | - | Baselined | 5f52542 |
| KH-CFG-002 | GitHub Actions Workflow | .github/workflows/ci.yml | Aliff | Supporting verification | PROD | 1.0 | 1.2 (CR-001 #23, CR-002 #24) | Changed | ef5ee58 |
| KH-CFG-003 | PHP Dependencies | composer.json, composer.lock | Naufal | FR-027 | PROD | N/A | 1.0 (CR-001 #23, Dompdf 3.1.6) | New | 4ea19bb |
| KH-DOC-001 | SCM Documents and Templates | docs/policies/change-control-policy.md, .github/ISSUE_TEMPLATE/change_request.yml, .github/pull_request_template.md | Izatul | SCM Change Control | REQ | 1.0 | - | Baselined | See Section 6 |
| KH-TST-001 | Test Plan and Test Cases | tests/Test_Cases.md, tests/functional/performance.py, tests/functional/order_report.py, tests/functional/cashier_login.py, tests/functional/tracking.py | Aliff | Active FR, NFR and DR | PROD | 0.2 | Test Cases 0.3 and updated test scripts (CR-001, CR-002, CR-004) | Changed | 6b57d36 |
| KH-TST-002 | Test Results | docs/qa/Test_Results_v1.0.0.md, docs/qa/CR-001-controlled-qa.md, docs/qa/CR-001-developer-checks.md, docs/qa/CR-002-controlled-qa.md, docs/qa/CR-002-developer-checks.md, docs/qa/CR-004-controlled-qa.md, docs/qa/Regression_v1.1.0.md, evidence/qa/ | Aliff | All applicable test cases | PROD | 0.2 | 0.3 — Integrated regression on 0341589: 20 passed, 2 baseline failures | Changed | 03f372d |
| KH-TST-003 | Regression Log | docs/qa/Regression_Log.md | Aliff | Changed and dependent cases | PROD | 0.2 | 0.3 — Added v1.1.0 integrated run (log v0.6) | Changed | 03f372d |

### 5.1 CI Status Summary

| Status | Total |
|---|---:|
| Baselined (Unchanged) | 7 |
| Changed | 11 |
| New | 1 |
| Total | 19 |

The status summary represents the current configuration accounting snapshot. Final approval of the updated configuration remains pending.

### 5.2 Change Request Traceability

| CR ID | GitHub Issue | Description | Main Affected CIs | Status |
|---|---|---|---|---|
| CR-001 | #23 | Selected Order PDF Export | KH-REQ-001, KH-DES-001, KH-DES-003, KH-DES-004, KH-SRC-003, KH-CFG-002, KH-CFG-003, KH-TST-001, KH-TST-002, KH-TST-003 | Implemented, Verified and Closed |
| CR-002 | #24 | Cashier Login Defect | KH-SRC-002, KH-DES-001, KH-DES-004, KH-CFG-002, KH-TST-001, KH-TST-002, KH-TST-003 | Implemented, Verified and Closed |
| CR-003 | #25 | Online Payment Gateway | No implemented CI changes | Deferred - Closed without implementation |
| CR-004 | #26 | Order Tracking Query Optimization | KH-SRC-004, KH-DES-004, KH-TST-001, KH-TST-002, KH-TST-003 | Implemented, Verified and Closed |

The design changes associated with CR-001 and CR-002 include recovery of previously missing design assets. These assets were not present in the original Design Baseline.

### 5.3 Assignment and Tracker CR Mapping

| Repository CR | GitHub Issue | Assignment Part B CR |
|---|---|---|
| CR-001 | #23 | CR-002 - PDF Export |
| CR-002 | #24 | CR-001 - Cashier Login Defect |
| CR-003 | #25 | CR-004 - Online Payment Gateway |
| CR-004 | #26 | CR-003 - Performance Optimization |

Repository CR identifiers are retained to preserve consistency with GitHub issues, pull requests and QA evidence.

## 6. SCM Documents and Templates Commit Records

KH-DOC-001 contains multiple related SCM files.

| File | Previously Verified Commit |
|---|---|
| docs/policies/change-control-policy.md | cad5db4 |
| .github/ISSUE_TEMPLATE/change_request.yml | 759d2f2 |
| .github/pull_request_template.md | 759d2f2 |

### 6.1 Additional CI Commit Records

For configuration items containing multiple related files, the following commit records support detailed traceability.

| CI ID | File or Component | Commit |
|---|---|---|
| KH-DES-001 | Component and deployment diagrams | feaa4de |
| KH-DES-003 | Updated use case diagram | feaa4de |
| KH-DES-004 | Cashier login design revision | 6e44503 |
| KH-DES-004 | Reconciled sequence diagrams | 81f56f4 |
| KH-DES-004 | Tracking optimization design | c6c08c4 |
| KH-DES-004 | Latest integrated SDD revision | 5b6350c |
| KH-SRC-002 | Cashier login handler | 65faac9 |
| KH-SRC-002 | Authentication validation | 65faac9 |
| KH-SRC-004 | Tracking query optimization | 273097d |
| KH-CFG-002 | PDF export workflow update | 4ea19bb |
| KH-CFG-002 | Authentication verification workflow | ef5ee58 |
| KH-TST-001 | Test Cases and cashier login test | ef5ee58 |
| KH-TST-001 | Tracking functional test | 6b57d36 |
| KH-TST-002 | CR-001 controlled QA | 8db0792 |
| KH-TST-002 | CR-002 controlled QA | 65aa53e |
| KH-TST-002 | CR-004 controlled QA | 24bf2c3 |
| KH-TST-003 | CR-004 regression log | 24bf2c3 |
| KH-TST-002 | v1.1.0 integrated results and evidence | 03f372d |
| KH-TST-003 | v1.1.0 integrated regression log | 03f372d |

The Last Commit column in Section 5 records the latest relevant revision for each grouped CI. Earlier related commits are retained for change traceability.

## 7. Configuration Item Status

| Status | Description |
|---|---|
| Draft | Item is planned, under development or awaiting formal baseline approval. |
| Baselined | Item belongs to an established baseline and has no recorded change in the current release scope. |
| Changed | Existing baseline item has been modified through an approved change or documented design reconciliation. |
| New | New item introduced through an approved Change Request. |

A Changed or New status does not automatically indicate formal release approval or CR closure.

## 8. CI Register Maintenance

The Configuration Manager is responsible for:

- Assigning unique CI identifiers.
- Maintaining CI names, ownership and file paths.
- Recording the latest verified commit hashes.
- Maintaining requirement traceability.
- Updating CI versions and baseline information.
- Recording approved changes to configuration items.
- Maintaining consistency with Configuration Status Accounting reports.
- Retaining historical baseline and change records.
- Updating CI status after formal verification and release approval.

All changes to baselined configuration items must follow the approved Change Control Policy.

## 9. Notes

### 9.1 Baseline and Version Records

- This register contains 19 configuration items.
- Related source files and design assets are grouped into existing functional and design CIs.
- Requirement references are aligned with the working SRS v0.4, subject to final RTM review.
- A dash (-) indicates no recorded change or an unavailable value, depending on the column.
- CI versions 1.0, 1.1 and 1.2 represent CM-assigned configuration revisions for items without independent document versions.
- The Requirement Baseline contains SRS v0.3.
- The Design Baseline contains SDD v0.1.
- The current working SDD is v0.4 (draft).
- Original draft labels and historical baseline records are retained.
- FR-009 is withdrawn from the active requirements.
- NFR-009 and NFR-010 remain deferred.

### 9.2 Design Configuration Audit

The configuration audit identified missing design assets and inconsistencies between the original design baseline and the working SDD.

PR #35 recovered the relevant architecture, use case, class, activity and sequence diagrams and reconciled the cashier login design.

- KH-DES-001 includes the recovered component and deployment diagrams.
- KH-DES-003 includes the updated use case diagram covering PDF export.
- KH-DES-004 includes the current SDD and related class, activity and sequence diagrams.
- The recovered diagrams were not part of the original Design Baseline.
- The ERD data model remains unchanged. The additional ERD SVG is a supporting design representation and does not establish a database design change.
- Original baseline tags must not be modified.
- Final design acceptance and rendered document consistency remain subject to review.

### 9.3 CR-001 - PDF Export

- FR-027 introduces selected order PDF export functionality.
- Implementation PR: #29.
- QA evidence PR: #30.
- Implementation commit: 4ea19bb.
- Tested merge commit: fe66e61.
- Controlled QA recorded eight passed cases.
- Dompdf 3.1.6 is registered under KH-CFG-003.
- No database schema change was required.
- Configuration reconciliation completed and the CR formally closed by the PM.

### 9.4 CR-002 - Cashier Login Defect

- Implementation PR: #32.
- Controlled QA PR: #33.
- Authentication design PR: #34.
- Implementation commit: 65faac9.
- Tested merge commit: 79de951.
- Cashier login now uses a parameterized credential lookup and regenerates the session ID.
- Controlled QA recorded five passed cases, one pre-existing failure and zero blocked cases.
- TC-012 remains a pre-existing developer login failure and is not resolved by CR-002.
- TC-NFR-001 passed within the sampled verification scope.
- No database schema change was required.
- Cashier login verification completed and the CR formally closed by the PM.

### 9.5 CR-003 - Online Payment Gateway

- CR-003 was deferred by the CCB.
- No implementation or CI version changes were introduced.
- The CR remains in the change history for future reconsideration.
- Online payment is excluded from the planned v1.1.0 release scope.
- Issue #25 was closed following the CCB deferral decision, without implementation.

### 9.6 CR-004 - Order Tracking Query Optimization

- Implementation PR: #36.
- Controlled QA PR: #37.
- Implementation commit: 273097d.
- Tested merge commit: d277e08.
- Controlled QA recorded four passed cases, zero failed cases and zero blocked cases.
- The 10,000-order benchmark improved from 3.7175 ms to 2.7705 ms.
- The measured latency reduction was 25.5%, exceeding the proposed 20% target.
- The 1,000-order benchmark improved by approximately 5.8%.
- Database reads for the optimized lookup were reduced from three to two.
- No database schema or ERD change was required.
- The benchmark represents local tested conditions and does not establish full production performance or complete NFR-002 compliance.
- Performance verification completed and the CR formally closed by the PM.

### 9.7 Release Status

- CR-001, CR-002 and CR-004 have been implemented, verified and formally closed.
- CR-003 remains deferred and was closed without implementation.
- Final integrated regression was completed on revision 0341589.
- Integrated regression recorded 20 passed, 2 failed and 0 blocked across 22 targeted test cases.
- Both failures are pre-existing baseline issues: TC-012 and TC-DR-005.
- Final regression evidence was merged through PR #39.
- CR closure records are synchronized with the CSA Board.
- Disposition of the two baseline failures remains subject to PM approval.
- Release v1.1.0 is pending final PM release approval and promotion to main.

## 10. Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | 17 December 2026 | CM | Initial CI Register |
| 0.2 | 17 December 2026 | CM | Consolidated 17 CIs, aligned requirement references with SRS and recorded verified commit hashes |
| 0.3 | 17 December 2026 | CM | Removed duplicate content, corrected document structure and clarified baseline maintenance rules |
| 0.4 | 18 December 2026 | Lead Developer | Proposed FR-027 changes and dependency CI for CM review (tracker CR-001, assignment CR-002). |
| 0.5 | 18 December 2026 | CM | PR #31: recorded baseline references and CR-001 implementation and QA. |
| 0.6 | 18 December 2026 | Lead Developer / Architect | Proposed KH-DES-001/003/004 updates for CM review. SDD 0.4 combines the recovered diagrams with the cashier sequence from 0.3 (6e44503). Recovered views were not in the original tag. The ERD is unchanged. |
| 0.7 | 19 December 2026 | CM | Reconciled design configuration audit, CR-002 and CR-004 implementation, CI revisions, commit hashes, QA evidence and release status. |
| 0.8 | 19 December 2026 | QA Lead | Recorded integrated regression evidence for KH-TST-002 and KH-TST-003 pending CM review. |
| 0.9 | 19 December 2026 | CM | Reconciled final integrated regression evidence, formal CR closure records and release readiness status. |

## 11. References

- [Software Requirements Specification (SRS) v0.4](requirements/srs.md)
- [Software Design Description (SDD) v0.4](design/SDD.md)
- [Change Control Policy](policies/change-control-policy.md)
- [Configuration Status Accounting Report](csa/configuration-status-report.md)
- [Requirements Traceability Matrix](requirements/traceability-matrix.md)
- [Configuration Audit](scm/CR-001-configuration-audit.md)
- [CR-001 Controlled QA](qa/CR-001-controlled-qa.md)
- [CR-002 Controlled QA](qa/CR-002-controlled-qa.md)
- [CR-004 Controlled QA](qa/CR-004-controlled-qa.md)
- [CR-004 Benchmark](scm/CR-004-benchmark.md)
- [Regression Log](qa/Regression_Log.md)
- [v1.1.0 Integrated Regression](qa/Regression_v1.1.0.md)
- [Test Cases](../tests/Test_Cases.md)
- [CR-001 Issue #23](https://github.com/KaHood-SCM/KaHood-SCM/issues/23)
- [CR-002 Issue #24](https://github.com/KaHood-SCM/KaHood-SCM/issues/24)
- [CR-003 Issue #25](https://github.com/KaHood-SCM/KaHood-SCM/issues/25)
- [CR-004 Issue #26](https://github.com/KaHood-SCM/KaHood-SCM/issues/26)
- [CR-001 Pipeline Evidence](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50277216570)
- [CR-002 Pipeline Evidence](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50314063395)
- [CR-004 Pipeline Evidence](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50339747561)
- DEQ3093 Software Configuration Management Group Assignment
- [KaHood-SCM GitHub Repository](https://github.com/KaHood-SCM/KaHood-SCM)

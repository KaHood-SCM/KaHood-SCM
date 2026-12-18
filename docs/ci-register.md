# Configuration Item (CI) Register

## KaHood Tracker System

| Document Information | Details |
|---|---|
| Project | KaHood-SCM |
| Document | Configuration Item Register |
| Version | 0.6 (proposed design update) |
| Prepared By | Nur Izatul Wadiah Binti Tamin |
| Role | Configuration Manager (CM) |
| Last Updated | 18 December 2026 |
| Status | Updated - Pending Review |

## 1. Purpose

This CI Register is to identifies and tracks the configuration items of the KaHood Tracker System throughout the software development and change control process.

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
| 2.0 | Major approved change |

## 4. Planned Baselines

| Baseline | Git Tag | Commit | Status |
|---|---|---|---|
| Requirement Baseline | v1.0.0-req | 49a0571 | Tagged |
| Design Baseline | v1.0.0-des | 3ff7bb3 | Tagged |
| Product Baseline | v1.0.0-prod | 76b0739 | Tagged |
| Updated Product Release | v1.1.0 | - | Planned |

## 5. Configuration Item Register

| CI ID | CI Name | File / Path | Owner | Requirement Reference | Target Baseline | v1.0.0 | v1.1.0 (CR) | Status | Last Commit |
|---|---|---|---|---|---|---|---|---|---|
| KH-REQ-001 | Software Requirements Specification (SRS) | docs/requirements/srs.md | Ain | All requirements | REQ | 0.3 | 0.4 (CR-001 #23) | Changed | 4ea19bb |
| KH-DES-001 | System Architecture | [SDD §3](design/SDD.md#3-architecture-design), [component](design/component/05a-component.mmd), [deployment](design/deployment/05b-deployment.mmd) | Ain | All FR, NFR-005 | DES | SDD 0.1 | SDD 0.4 (#23, #24) | Changed | feaa4de |
| KH-DES-002 | Entity Relationship Diagram (ERD) | docs/design/ERD.png | Naufal | DR-001 to DR-005 | DES | 1.0 | - | Baselined | 3ff7bb3 |
| KH-DES-003 | Use Case Diagram | [Original](design/KaHood%20Use%20Case.png), [current view](design/use-case/01-use-case.png), [source](design/use-case/01-use-case.mmd) | Aliff | Store, customer and developer use cases including FR-027 | DES | 1.0 | 1.1 proposed (#23) | Changed | feaa4de |
| KH-DES-004 | Software Design Document (SDD) | docs/design/SDD.md | Ain | All FR, NFR and DR | DES | 0.1 | 0.4 (#23, #24) | Changed | [PR #35](https://github.com/KaHood-SCM/KaHood-SCM/pull/35) |
| KH-SRC-001 | Customer Menu and Homepage | public/index.php, public/menu.php, public/store_menu.php | Naufal | FR-003, NFR-002, NFR-003, NFR-004 | PROD | 1.0 | - | Baselined | 5f52542 |
| KH-SRC-002 | Store Administrator Authentication | public/admin/login.php, public/admin/login_act.php, public/admin/logout.php, app/admin_core/validation.php | Naufal | FR-001, FR-002, FR-011, NFR-001, NFR-008 | PROD | 1.0 | - | Baselined | 5f52542 |
| KH-SRC-003 | Order Management, Cart, Checkout and Reports | public/admin/order_new.php, public/admin/order_update*.php, public/admin/order_tracker.php, public/admin/order_cart*.php, public/admin/order_checkout*.php, public/admin/order_report.php, app/admin_core/order_*.php | Naufal | FR-004, FR-005, FR-013, FR-014, FR-015, FR-016, FR-027, NFR-006, NFR-007 | PROD | 1.0 | 1.1 (CR-001 #23) | Changed | 4ea19bb |
| KH-SRC-004 | Order Tracking, Cancellation and Feedback | public/tracking.php, public/tracking_cancel.php, public/tracking_star.php | Naufal | FR-006, FR-007, FR-018, FR-020 (Conditional), NFR-002 | PROD | 1.0 | - | Baselined | 5f52542 |
| KH-SRC-005 | Menu, Category and Store Profile Management | public/admin/profile_menu.php, public/admin/profile.php, public/admin/profile_about_update_act.php and related files | Naufal | FR-008, FR-009, FR-017 | PROD | 1.0 | - | Baselined | 5f52542 |
| KH-SRC-006 | System Administration | public/dev/, app/dev_core/ | Naufal | FR-010, FR-012, FR-019, NFR-001, NFR-008 | PROD | 1.0 | - | Baselined | 5f52542 |
| KH-DB-001 | Database Schema and Historical Test Data | database/schema.sql, database/seed.sql | Naufal | DR-001 to DR-005, NFR-005, NFR-006 | PROD | 1.0 | - | Baselined | 0e5df5e |
| KH-CFG-001 | Database and Environment Configuration | database/connect.example.php, .env.example | Naufal | NFR-005, NFR-008 | PROD | 1.0 | - | Baselined | 5f52542 |
| KH-CFG-002 | GitHub Actions Workflow | .github/workflows/ci.yml | Aliff | Supporting verification | PROD | 1.0 | 1.1 (CR-001 #23) | Changed | 4ea19bb |
| KH-CFG-003 | PHP Dependencies | composer.json, composer.lock | Naufal | FR-027 | PROD | N/A | 1.0 (CR-001 #23, Dompdf 3.1.6) | New | 4ea19bb |
| KH-DOC-001 | SCM Documents and Templates | docs/policies/change-control-policy.md, .github/ISSUE_TEMPLATE/change_request.yml, .github/pull_request_template.md | Izatul | SCM Change Control | REQ | 1.0 | - | Baselined | See Section 6 |
| KH-TST-001 | Test Plan and Test Cases | tests/Test_Cases.md, tests/functional/performance.py, tests/functional/order_report.py | Aliff | Active FR, NFR and DR | PROD | 0.2 | 0.3 (CR-001 #23) | Changed | 4ea19bb |
| KH-TST-002 | Test Results | docs/qa/Test_Results_v1.0.0.md, docs/qa/CR-001-controlled-qa.md, docs/qa/CR-001-developer-checks.md, evidence/qa/ | Aliff | All applicable test cases | PROD | 0.2 | CR-001 QA Results (#23) | Changed | 8db0792 |
| KH-TST-003 | Regression Log | docs/qa/Regression_Log.md | Aliff | Changed and dependent cases | PROD | 0.2 | CR-001 Regression Update (#23) | Changed | 8db0792 |

## 6. SCM Documents and Templates Commit Records

KH-DOC-001 contains multiple related SCM files.

Individual commit hashes are recorded below for traceability.

| File | Previously Verified Commit |
|---|---|
| docs/policies/change-control-policy.md | cad5db4 |
| .github/ISSUE_TEMPLATE/change_request.yml | 759d2f2 |
| .github/pull_request_template.md | 759d2f2 |

Commit hashes shall be verified and updated before formal baseline approval.

## 7. Configuration Item Status

| Status | Description |
|---|---|
| Draft | Item is planned, under development or awaiting formal baseline approval. |
| Baselined | Item has been formally approved and included in a baseline. |
| Changed | Baselined item has been modified through an approved Change Request. |
| New | New item introduced through an approved Change Request. |

## 8. CI Register Maintenance

The Configuration Manager is responsible for:

- Assigning unique CI identifiers.
- Maintaining CI names, ownership and file paths.
- Recording the latest verified commit hashes.
- Maintaining requirement traceability.
- Updating CI versions and baseline information.
- Recording approved changes to configuration items.
- Maintaining consistency with Configuration Status Accounting reports.

All changes to baselined configuration items must follow the approved Change Control Policy.

## 9. Notes

- This register contains 19 configuration items.
- Related source files are grouped into functional modules.
- Requirement references are currently based on SRS v0.1 and must be verified against the approved SRS.
- File paths and ownership must be verified before the relevant baseline is established.
- A dash (-) indicates unavailable information or an unestablished baseline.
- Previously recorded commit hashes must be checked against the latest approved versions.
- FR-020 and OI-002 require verification against the approved SRS.
- Test data and QA configuration must satisfy DR-006, subject to the approved SRS.
- PDF export and online payment are excluded from the initial baseline scope, subject to the approved SRS.
- Baseline versions shall only be recorded after formal approval.
- The CI Register shall be updated throughout the project lifecycle.
- CI versions 1.0 and 1.1 represent the CM-assigned baseline and approved change revisions for configuration items without independent document versions.
- The Requirement Baseline contains SRS v0.3, while the Design Baseline contains SDD v0.1.
- The original draft and pending approval labels are retained in the tagged documents. Formal approval evidence must be verified.
- KH-DES-001 remains unchanged following CR-001.
- FR-027 introduces selected order PDF export functionality.
- CR-001 does not require database schema changes.
- Dompdf 3.1.6 is registered as a new dependency under KH-CFG-003.
- Release v1.1.0 remains pending.

## 10. Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | 17 December 2026 | CM | Initial CI Register |
| 0.2 | 17 December 2026 | CM | Consolidated 17 CIs, aligned requirement references with SRS and recorded verified commit hashes |
| 0.3 | 17 December 2026 | CM | Removed duplicate content, corrected document structure and clarified baseline maintenance rules |
| 0.4 | 18 December 2026 | Lead Developer | Proposed FR-027 changes and dependency CI for CM review (tracker CR-001, assignment CR-002). |
| 0.5 | 18 December 2026 | CM | [PR #31](https://github.com/KaHood-SCM/KaHood-SCM/pull/31): recorded baseline references and CR-001 implementation and QA. |
| 0.6 | 18 December 2026 | Lead Developer / Architect | Proposed KH-DES-001/003/004 updates for CM review. SDD 0.4 combines the recovered diagrams with the cashier sequence from 0.3 (`6e44503`). Recovered views were not in the original tag. The ERD is unchanged. |

## 11. References

- Software Requirements Specification (SRS) v0.1
- KaHood-SCM Change Control Policy
- DEQ3093 Software Configuration Management Group Assignment
- KaHood-SCM GitHub Repository

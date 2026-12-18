# Requirements Traceability Matrix (RTM)

## KaHood Tracker System

| Document Information | Details |
|---|---|
| Project | KaHood-SCM |
| Document | Requirements Traceability Matrix |
| Version | 0.2 (proposed design update) |
| Prepared By | Nur Izatul Wadiah Binti Tamin |
| Role | Configuration Manager (CM) |
| Date | 18 December 2026 |
| Target Release | v1.1.0 |
| Status | In Progress |

## 1. Purpose

This document establishes traceability between software requirements, system design, source code, configuration items, test cases and change requests.

It supports configuration status accounting and ensures that requirements and approved changes can be tracked throughout the software lifecycle.

## 2. Reference Configuration

| Configuration Item | Version / Reference |
|---|---|
| KH-REQ-001 — SRS | 0.4 |
| KH-DES-004 — SDD | [0.3 working revision](../design/SDD.md); 0.2 at PDF verification |
| KH-TST-001 — Test Cases | 0.3 |
| KH-TST-002 — Baseline Test Results | 0.2 |
| Requirement Baseline | v1.0.0-req |
| Design Baseline | v1.0.0-des |
| Product Baseline | v1.0.0-prod |
| Baseline Candidate Tested SHA | 7c3b92b |
| CR-001 Tested SHA | fe66e61 |
| Target Release | v1.1.0 |

Baseline results are provisional observations from the tested candidate and do not constitute final QA acceptance of the tagged product.

## 3. Functional Requirements Traceability

| Requirement ID | Requirement | Design Reference | Source CI | Test Case | Related CR | Baseline Result | Change Verification |
|---|---|---|---|---|---|---|---|
| FR-001 | Cashier login | SDD 4.1, 6 | KH-SRC-002 | TC-001 | CR-002 | Fail | Pending |
| FR-002 | Cashier logout | SDD 4.1, 6 | KH-SRC-002 | TC-002 | CR-002 | Pass | Pending |
| FR-003 | Customer menu | SDD 4.1 | KH-SRC-001 | TC-003 | - | Pass | - |
| FR-004 | Order creation | SDD 4.1, 4.3 | KH-SRC-003 | TC-004 | CR-001 | Pass | Pass |
| FR-005 | Order status update | SDD 4.1, 4.3 | KH-SRC-003 | TC-005 | CR-001 | Pass | Pass |
| FR-006 | Customer order tracking | SDD 4.1, 4.3 | KH-SRC-004 | TC-006 | CR-001, CR-004 | Pass | CR-001 Pass; CR-004 Pending |
| FR-007 | Order cancellation | SDD 4.1, 4.3 | KH-SRC-004 | TC-007 | CR-004 | Pass | Pending |
| FR-008 | Menu management | SDD 4.1 | KH-SRC-005 | TC-008 | - | Pass | - |
| FR-009 | Category management | SDD 4.1, 5.4 | None | TC-009 (Retired) | - | Withdrawn | N/A |
| FR-010 | Store administration | SDD 4.1 | KH-SRC-006 | TC-010 | - | Pass | - |
| FR-011 | Invalid cashier login | SDD 4.1, 6 | KH-SRC-002 | TC-011 | CR-002 | Fail | Pending |
| FR-012 | System administrator login | SDD 4.1, 6 | KH-SRC-006 | TC-012 | CR-002 | Fail | Pending |
| FR-013 | Add items to cart | SDD 4.1, 4.3 | KH-SRC-003 | TC-013 | - | Pass | - |
| FR-014 | Update and remove cart items | SDD 4.1, 4.3 | KH-SRC-003 | TC-014 | - | Pass | - |
| FR-015 | Order checkout | SDD 4.1, 4.3 | KH-SRC-003 | TC-015 | - | Pass | - |
| FR-016 | View store-specific orders | SDD 4.1, 4.3 | KH-SRC-003 | TC-016 | CR-001 | Pass | Pass |
| FR-017 | Store profile management | SDD 4.1 | KH-SRC-005 | TC-017 | - | Pass | - |
| FR-018 | Invalid order reference | SDD 4.1, 4.3 | KH-SRC-004 | TC-018 | CR-004 | Pass | Pending |
| FR-019 | System administrator logout | SDD 4.1, 6 | KH-SRC-006 | TC-019 | CR-002 | Pass | Pending |
| FR-020 | Order feedback and rating | SDD 4.1, 4.3 | KH-SRC-004 | TC-020 | CR-004 | Partial | Pending |
| FR-021 | Store search suggestions | SDD 4.1 — Store search | KH-SRC-001 | TC-021 | - | Partial | - |
| FR-022 | Store-specific order numbering | SDD 4.1 — Order creation | KH-SRC-003 | TC-022 | - | Pass | - |
| FR-023 | Tracking totals, ETA and refresh | SDD 4.1, 7.1 | KH-SRC-004 | TC-023 | CR-004 | Partial | Pending |
| FR-024 | Order tracking QR | SDD 3.3, 4.1 | KH-SRC-003, KH-SRC-004 | TC-024 | - | Partial | - |
| FR-025 | Store opening hours and status | SDD 4.1 — Store profile | KH-SRC-005, KH-SRC-001 | TC-025 | - | Pass | - |
| FR-026 | Store QR image upload | SDD 4.1, 6 | KH-SRC-005, KH-SRC-003 | TC-026 | - | Partial | - |
| FR-027 | Selected order PDF export | SDD 2.3, 3, 4.4 (KH-DES-003, KH-DES-001, KH-DES-004) | KH-SRC-003, KH-CFG-003 | TC-027a–d | CR-001 | Not in baseline | Pass (4/4) |

Related CR references include direct changes, regression testing and proposed impact. A CR reference does not necessarily indicate that the requirement itself has been modified.

## 4. Non-Functional Requirements Traceability

| Requirement ID | Requirement | Design Reference | Related CI | Test Case | Related CR | Baseline Result | Change Verification |
|---|---|---|---|---|---|---|---|
| NFR-001 | Security and access control | SDD 4.1, 6 | KH-SRC-002, KH-SRC-006, KH-SRC-003 | TC-NFR-001 | CR-002 | Partial | Pending |
| NFR-002 | Performance | SDD 7 | KH-SRC-001, KH-SRC-004, KH-DB-001 | TC-NFR-002 | CR-004 | Pass | Pending |
| NFR-003 | Usability and feedback | SDD 2.1, 4.1 (Related) | KH-SRC-001 to KH-SRC-006 | TC-NFR-003 | - | Partial | - |
| NFR-004 | Browser compatibility | SDD 3.3, 3.4 (Related) | KH-SRC-001 to KH-SRC-006 | TC-NFR-004 | - | Pending | - |
| NFR-005 | Maintainability | SDD 3, 4, 5 | KH-DES-001, KH-DB-001, KH-CFG-001 | TC-NFR-005 | - | Partial | - |
| NFR-006 | Data integrity | SDD 4.1, 5.3, 6.3 | KH-SRC-003, KH-DB-001 | TC-NFR-006 | CR-004 | Partial | Pending |
| NFR-007 | Reliability | SDD 4.1, 5.3, 6.3 | KH-SRC-003 | TC-NFR-007 | - | Pass | - |
| NFR-008 | Confidentiality | SDD 6 | KH-SRC-002, KH-SRC-004, KH-SRC-006, KH-CFG-001 | TC-NFR-008 | CR-002 (Related) | Pending | Pending |
| NFR-009 | Password hashing | SDD 6.3 (Proposed) | KH-SRC-002, KH-SRC-006, KH-DB-001 | TC-NFR-009 (Reserved) | - | Deferred | N/A |
| NFR-010 | Database query safety | SDD 6.3 (Proposed) | KH-SRC-002, KH-SRC-003, KH-SRC-004, KH-SRC-005, KH-SRC-006 | TC-NFR-010 (Reserved) | - | Deferred | N/A |

NFR-009 and NFR-010 remain deferred. Approval of CR-002 does not automatically authorize their implementation.

## 5. Data Requirements Traceability

| Requirement ID | Requirement | Design Reference | Related CI | Test Case | Related CR | Baseline Result | Change Verification |
|---|---|---|---|---|---|---|---|
| DR-001 | Administrator and store records | SDD 5.2, 5.3 | KH-DB-001, KH-SRC-002, KH-SRC-006 | TC-DR-001 | - | Pass | - |
| DR-002 | Menu item records | SDD 5.2, 5.3 | KH-DB-001, KH-SRC-005 | TC-DR-002 | - | Pass | - |
| DR-003 | Orders and order items | SDD 5.2, 5.4 | KH-DB-001, KH-SRC-003 | TC-DR-003 | CR-004 (Potential) | Pass | Pending |
| DR-004 | Store profile records | SDD 5.2 | KH-DB-001, KH-SRC-005 | TC-DR-004 | - | Pass | - |
| DR-005 | Data consistency | SDD 5.3, 6.3 | KH-DB-001, KH-SRC-006 | TC-DR-005 | CR-004 (Potential) | Fail | Pending |
| DR-006 | Authorized test data | SDD 6 (Related) | KH-DB-001, KH-TST-002 | TC-DR-006 | - | Partial | - |

Potential CR-004 database impacts are subject to profiling and technical review. The existing DR-005 orphan-record defect is not automatically included in CR-004 implementation scope.

## 6. Source Code and CI Mapping

| CI ID | Configuration Item | Main Source Files / Paths |
|---|---|---|
| KH-SRC-001 | Customer Menu and Homepage | public/index.php, public/menu.php, public/store_menu.php, public/insert.php, public/insert_autofill.php |
| KH-SRC-002 | Store Administrator Authentication | public/admin/login.php, public/admin/login_act.php, public/admin/logout.php, app/admin_core/validation.php |
| KH-SRC-003 | Order Management, Cart, Checkout and Reports | public/admin/order_new.php, public/admin/order_cart*.php, public/admin/order_checkout*.php, public/admin/order_update*.php, public/admin/order_tracker.php, public/admin/order_success*.php, public/admin/order_report.php, app/admin_core/order_*.php |
| KH-SRC-004 | Order Tracking, Cancellation and Feedback | public/tracking.php, public/tracking_cancel.php, public/tracking_star.php |
| KH-SRC-005 | Menu and Store Profile Management | public/admin/profile_menu*.php, public/admin/profile.php, public/admin/profile_about_update*.php, public/admin/profile_qr_update.php, public/admin/upload.php |
| KH-SRC-006 | System Administration | public/dev/, app/dev_core/ |
| KH-DB-001 | Database Schema and Test Data | database/schema.sql, database/seed.sql |
| KH-CFG-001 | Database and Environment Configuration | database/connect.example.php, .env.example |
| KH-CFG-002 | GitHub Actions Workflow | .github/workflows/ci.yml |
| KH-CFG-003 | PHP Dependencies | composer.json, composer.lock |
| KH-TST-001 | Test Plan and Test Cases | tests/Test_Cases.md, tests/functional/ |
| KH-TST-002 | Test Results | docs/qa/Test_Results_v1.0.0.md, docs/qa/CR-001-controlled-qa.md, evidence/qa/ |
| KH-TST-003 | Regression Log | docs/qa/Regression_Log.md |

Source mappings are based on the SRS, SDD and CI Register. Related file groupings remain subject to CM and developer review.

## 7. Change Request Traceability

| CR ID | Issue | Related Requirements | Decision | Implementation Reference | Verification Status |
|---|---|---|---|---|---|
| CR-001 | #23 | FR-027; regression FR-004, FR-005, FR-006, FR-016 | Approved | PR #29, commit 4ea19bb, merge fe66e61 | 8/8 Passed |
| CR-002 | #24 | FR-001, FR-011; regression FR-002, FR-012, FR-019, NFR-001 | Approved with Conditions | Pending | Pending |
| CR-003 | #25 | Proposed payment gateway enhancement | Deferred | Not Applicable | Not Applicable |
| CR-004 | #26 | FR-006, NFR-002; related tracking and data integrity requirements | Approved with Conditions | Pending | Pending |

CR-003 is excluded from release v1.1.0. No new requirement ID or implementation reference is assigned for the deferred payment gateway.

CR-004 implementation scope shall be confirmed after profiling and risk review.

### 7.1 CR-001 Detailed Traceability

| Requirement | Design | Source Code | Test Case | Result |
|---|---|---|---|---|
| FR-027 | SDD 4.4 | public/admin/order_report.php, app/admin_core/order_report_template.php | TC-027a | Pass |
| FR-027 | SDD 4.4 | public/admin/order_report.php, app/admin_core/order_store.php | TC-027b | Pass |
| FR-027 | SDD 4.4 | public/admin/order_report.php | TC-027c | Pass |
| FR-027 | SDD 4.4 | public/admin/order_report.php, composer.json, composer.lock | TC-027d | Pass |
| FR-004 | SDD 4.1, 4.3 | Order creation and checkout module | TC-004 | Pass |
| FR-005 | SDD 4.1, 4.3 | Order status update module | TC-005 | Pass |
| FR-006 | SDD 4.1, 4.3 | public/tracking.php | TC-006 | Pass |
| FR-016 | SDD 4.1 | public/admin/order_tracker.php | TC-016 | Pass |

Implementation PR: #29.

QA integration PR: #30.

QA tested commit: fe66e61.

QA evidence commit: 8db0792.

QA integration merge: f7ea074.

## 8. Requirements Coverage Summary

| Requirement Category | Total IDs | Active | Withdrawn | Deferred |
|---|---:|---:|---:|---:|
| Functional Requirements | 27 | 26 | 1 | 0 |
| Non-Functional Requirements | 10 | 8 | 0 | 2 |
| Data Requirements | 6 | 6 | 0 | 0 |
| Total | 43 | 40 | 1 | 2 |

All 40 active requirement IDs are linked to planned test cases. This represents 100% requirement-to-test mapping coverage, not a 100% test pass rate.

The withdrawn and deferred requirement IDs are retained for configuration history.

## 9. Verification Summary

### 9.1 Product Baseline Candidate Results

| Result | Number of Test Cases |
|---|---:|
| Passed | 23 |
| Failed | 4 |
| Partial | 10 |
| Pending | 2 |
| Total | 39 |

Tested candidate: 7c3b92b.

The results are provisional and were obtained through local automated checks using PHP 8.5.13 and MariaDB 13.1.2.

Full browser compatibility and reference environment verification remain outstanding.

### 9.2 CR-001 Controlled Library Verification

| Result | Number of Test Cases |
|---|---:|
| Passed | 8 |
| Failed | 0 |
| Blocked | 0 |
| Total | 8 |

Tested commit: fe66e61.

The eight cases include four new PDF export cases and four regression cases.

These results are recorded separately from the original baseline results to avoid double-counting regression cases.

### 9.3 Current Test Case Coverage

| Test Category | Unique Active Test Cases |
|---|---:|
| Original functional test cases | 25 |
| New PDF export test cases | 4 |
| Non-functional test cases | 8 |
| Data requirement test cases | 6 |
| Total | 43 |

Final release verification shall be updated after CR-002 and CR-004 are completed and the integrated release candidate is tested.

## 10. Known Issues and Outstanding Verification

| Reference | Issue | Status |
|---|---|---|
| TC-001 | Cashier login handler error after redirect | Open |
| TC-011 | Invalid cashier login handler error | Open |
| TC-012 | System administrator login handler error | Open |
| TC-DR-005 | Orphan food and order records after populated store deletion | Open |
| TC-NFR-004 | Browser compatibility verification | Pending |
| TC-NFR-008 | Confidentiality verification | Pending |
| TC-DR-006 | Final seed data clearance | Partial |
| CR-002 | Authentication simulation and correction | Pending verification |
| CR-004 | Performance profiling and optimization | Pending verification |

The login handler errors do not establish that valid credentials were rejected.

The CR-001 verification does not resolve existing authentication or database integrity defects.

## 11. Traceability Maintenance

The Configuration Manager shall:

- Maintain requirement, design, source code and test case references.
- Update affected CI records after approved changes.
- Record implementation commits and pull requests.
- Maintain links to QA and regression evidence.
- Preserve the original baseline verification results.
- Record deferred and withdrawn requirements without reusing their identifiers.
- Update the traceability matrix before the final v1.1.0 release.

## 12. Evidence and References

- [Software Requirements Specification](srs.md)
- [Software Design Description](../design/SDD.md)
- [Configuration Item Register](../ci-register.md)
- [Test Cases](../../tests/Test_Cases.md)
- [Baseline Test Results](../qa/Test_Results_v1.0.0.md)
- [CR-001 Controlled QA Report](../qa/CR-001-controlled-qa.md)
- [Regression Log](../qa/Regression_Log.md)
- [CR-001 — Issue #23](https://github.com/KaHood-SCM/KaHood-SCM/issues/23)
- [CR-002 — Issue #24](https://github.com/KaHood-SCM/KaHood-SCM/issues/24)
- [CR-003 — Issue #25](https://github.com/KaHood-SCM/KaHood-SCM/issues/25)
- [CR-004 — Issue #26](https://github.com/KaHood-SCM/KaHood-SCM/issues/26)
- [CR-001 Implementation PR #29](https://github.com/KaHood-SCM/KaHood-SCM/pull/29)
- [CR-001 QA Integration PR #30](https://github.com/KaHood-SCM/KaHood-SCM/pull/30)
- [Baseline Candidate CI Evidence](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50163020680)
- [CR-001 CI Evidence](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50277216570)

## 13. Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | 18 December 2026 | CM | Initial consolidated traceability matrix covering 43 requirement IDs, baseline test results, CR decisions and CR-001 verification |
| 0.2 | 18 December 2026 | Lead Developer / Architect | Proposed design references for the recovered views and SDD 0.3. Test status remains the CM snapshot from PR #31; see [subsequent CR-002 evidence](../qa/CR-002-controlled-qa.md) for reconciliation. |

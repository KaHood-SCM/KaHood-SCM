
# Requirements Traceability Matrix (RTM)

## KaHood Tracker System

| Document Information | Details |
|---|---|
| Project | KaHood-SCM |
| Document | Requirements Traceability Matrix |
| Version | 0.4 |
| Prepared By | Nur Izatul Wadiah Binti Tamin |
| Role | Configuration Manager (CM) |
| Date | 19 December 2026 |
| Target Release | v1.1.0 |
| Configuration Snapshot | 42d8e9a |
| Status | Reconciled - Pending PM Release Approval |

## 1. Purpose

This document establishes traceability between software requirements, system design, source code, configuration items, test cases and change requests.

It supports configuration status accounting and ensures that requirements and approved changes can be tracked throughout the software lifecycle.

The matrix preserves original baseline verification results while recording subsequent implementation and verification evidence for approved change requests.

## 2. Reference Configuration

| Configuration Item | Version / Reference |
|---|---|
| KH-REQ-001 - SRS | 0.4 |
| KH-DES-004 - SDD | 0.4 working revision (draft) |
| KH-TST-001 - Test Cases | 0.3 and updated functional scripts |
| KH-TST-002 - Baseline Test Results | 0.2 |
| CI Register | 0.9 |
| CSA Report | 0.3 |
| Requirement Baseline | v1.0.0-req (49a0571) |
| Design Baseline | v1.0.0-des (3ff7bb3) |
| Product Baseline | v1.0.0-prod (76b0739) |
| Baseline Candidate Tested SHA | 7c3b92b |
| CR-001 Tested SHA | fe66e61 |
| CR-002 Tested SHA | 79de951 |
| CR-004 Tested SHA | d277e08 |
| Integrated Regression Tested SHA | 0341589 |
| Integrated Regression Evidence Commit | 03f372d |
| Current Controlled Library Snapshot | 42d8e9a |
| Target Release | v1.1.0 |

Baseline results are provisional observations from the tested candidate and do not constitute final QA acceptance of the tagged product.

The working SDD contains recovered design diagrams that were not included in the original Design Baseline.

## 3. Functional Requirements Traceability

| Requirement ID | Requirement | Design Reference | Source CI | Test Case | Related CR | Baseline Result | Change Verification |
|---|---|---|---|---|---|---|---|
| FR-001 | Cashier login | SDD 4.1, 6, sequence 03d | KH-SRC-002 | TC-001 | CR-002 | Fail | Pass - CR-002; Pass - Integrated regression (0341589) |
| FR-002 | Cashier logout | SDD 4.1, 6 | KH-SRC-002 | TC-002 | CR-002 | Pass | Pass - CR-002; Pass - Integrated regression (0341589) |
| FR-003 | Customer menu | SDD 4.1 | KH-SRC-001 | TC-003 | - | Pass | Pass - Integrated regression (0341589) |
| FR-004 | Order creation | SDD 4.1, 4.3 | KH-SRC-003 | TC-004 | CR-001 | Pass | Pass - CR-001; Pass - Integrated regression (0341589) |
| FR-005 | Order status update | SDD 4.1, 4.3 | KH-SRC-003 | TC-005 | CR-001 | Pass | Pass - CR-001; Pass - Integrated regression (0341589) |
| FR-006 | Customer order tracking | SDD 4.1, 4.3, 7 | KH-SRC-004 | TC-006 | CR-001, CR-004 | Pass | Pass - CR-001 and CR-004; Pass - Integrated regression (0341589) |
| FR-007 | Order cancellation | SDD 4.1, 4.3, 7 | KH-SRC-004 | TC-007 | CR-004 | Pass | Pass - CR-004; Pass - Integrated regression (0341589) |
| FR-008 | Menu management | SDD 4.1 | KH-SRC-005 | TC-008 | - | Pass | - |
| FR-009 | Category management | SDD 4.1, 5.4 | None | TC-009 (Retired) | - | Withdrawn | N/A |
| FR-010 | Store administration | SDD 4.1 | KH-SRC-006 | TC-010 | - | Pass | - |
| FR-011 | Invalid cashier login | SDD 4.1, 6, sequence 03d | KH-SRC-002 | TC-011 | CR-002 | Fail | Pass - CR-002; Pass - Integrated regression (0341589) |
| FR-012 | System administrator login | SDD 4.1, 6 | KH-SRC-006 | TC-012 | CR-002 (Regression) | Fail | Fail - Pre-existing; Fail - Pre-existing, confirmed in integrated regression (0341589) |
| FR-013 | Add items to cart | SDD 4.1, 4.3 | KH-SRC-003 | TC-013 | - | Pass | - |
| FR-014 | Update and remove cart items | SDD 4.1, 4.3 | KH-SRC-003 | TC-014 | - | Pass | - |
| FR-015 | Order checkout | SDD 4.1, 4.3 | KH-SRC-003 | TC-015 | - | Pass | Pass - Integrated regression (0341589) |
| FR-016 | View store-specific orders | SDD 4.1, 4.3 | KH-SRC-003 | TC-016 | CR-001 | Pass | Pass - CR-001; Pass - Integrated regression (0341589) |
| FR-017 | Store profile management | SDD 4.1 | KH-SRC-005 | TC-017 | - | Pass | - |
| FR-018 | Invalid order reference | SDD 4.1, 4.3, 7 | KH-SRC-004 | TC-018 | CR-004 (Related) | Pass | Missing-order checks passed; full TC-018 not separately reported |
| FR-019 | System administrator logout | SDD 4.1, 6 | KH-SRC-006 | TC-019 | CR-002 (Regression) | Pass | Pass - CR-002; Pass - Integrated regression (0341589) |
| FR-020 | Order feedback and rating | SDD 4.1, 4.3, 7 | KH-SRC-004 | TC-020 | CR-004 | Partial | Pass - CR-004; Pass - Integrated regression (0341589) |
| FR-021 | Store search suggestions | SDD 4.1 - Store search | KH-SRC-001, KH-SRC-004| TC-021 | - | Partial | - |
| FR-022 | Store-specific order numbering | SDD 4.1 - Order creation | KH-SRC-003 | TC-022 | - | Pass | Pass - Integrated regression (0341589) |
| FR-023 | Tracking totals, ETA and refresh | SDD 4.1, 7.1 | KH-SRC-004 | TC-023 | CR-004 (Related) | Partial | Output consistency checked; full TC-023 not separately reported |
| FR-024 | Order tracking QR | SDD 3.3, 4.1 | KH-SRC-003, KH-SRC-004 | TC-024 | - | Partial | - |
| FR-025 | Store opening hours and status | SDD 4.1 - Store profile | KH-SRC-005, KH-SRC-001 | TC-025 | - | Pass | - |
| FR-026 | Store QR image upload | SDD 4.1, 6 | KH-SRC-005, KH-SRC-003 | TC-026 | - | Partial | - |
| FR-027 | Selected order PDF export | SDD 2.3, 3, 4.4 (KH-DES-003, KH-DES-001, KH-DES-004) | KH-SRC-003, KH-CFG-003 | TC-027a to TC-027d | CR-001 | Not in baseline | Pass (4/4) - CR-001; Pass - Integrated regression (0341589) |

Related CR references include direct changes, regression testing and related impact.

A CR reference does not necessarily indicate that the requirement itself has been modified.

The Change Verification column records separate CR-specific and integrated regression observations. A dash (-) indicates no additional recorded verification in these runs.

Historical baseline results are retained without modification.

## 4. Non-Functional Requirements Traceability

| Requirement ID | Requirement | Design Reference | Related CI | Test Case | Related CR | Baseline Result | Change Verification |
|---|---|---|---|---|---|---|---|
| NFR-001 | Security and access control | SDD 4.1, 6 | KH-SRC-002, KH-SRC-006, KH-SRC-003 | TC-NFR-001 | CR-002 | Partial | Pass - Sampled access-control scope; Pass - Integrated regression, tested scope (0341589) |
| NFR-002 | Performance | SDD 7 | KH-SRC-001, KH-SRC-004, KH-DB-001 | TC-NFR-002 | CR-004 | Pass | Pass - Tested scope; 25.5% latency reduction at 10,000 orders; Pass - Integrated regression, tested scope (0341589) |
| NFR-003 | Usability and feedback | SDD 2.1, 4.1 (Related) | KH-SRC-001 to KH-SRC-006 | TC-NFR-003 | - | Partial | - |
| NFR-004 | Browser compatibility | SDD 3.3, 3.4 (Related) | KH-SRC-001 to KH-SRC-006 | TC-NFR-004 | - | Pending | - |
| NFR-005 | Maintainability | SDD 3, 4, 5 | KH-DES-001, KH-DB-001, KH-CFG-001 | TC-NFR-005 | - | Partial | - |
| NFR-006 | Data integrity | SDD 4.1, 5.3, 6.3 | KH-SRC-003, KH-DB-001 | TC-NFR-006 | CR-004 (Related) | Partial | Selected-item write checks passed; full TC-NFR-006 not separately reported |
| NFR-007 | Reliability | SDD 4.1, 5.3, 6.3 | KH-SRC-003 | TC-NFR-007 | - | Pass | - |
| NFR-008 | Confidentiality | SDD 6 | KH-SRC-002, KH-SRC-004, KH-SRC-006, KH-CFG-001 | TC-NFR-008 | CR-002 (Related) | Pending | Full confidentiality verification remains pending |
| NFR-009 | Password hashing | SDD 6.3 (Proposed) | KH-SRC-002, KH-SRC-006, KH-DB-001 | TC-NFR-009 (Reserved) | - | Deferred | N/A |
| NFR-010 | Database query safety | SDD 6.3 (Proposed) | KH-SRC-002, KH-SRC-003, KH-SRC-004, KH-SRC-005, KH-SRC-006 | TC-NFR-010 (Reserved) | - | Deferred | N/A |

NFR-009 and NFR-010 remain deferred.

The cashier authentication correction under CR-002 does not establish full implementation of NFR-010 across the system.

The sampled security verification under CR-002 does not establish full system security or confidentiality compliance.

The CR-004 benchmark represents local tested conditions and does not establish complete production performance compliance.

## 5. Data Requirements Traceability

| Requirement ID | Requirement | Design Reference | Related CI | Test Case | Related CR | Baseline Result | Change Verification |
|---|---|---|---|---|---|---|---|
| DR-001 | Administrator and store records | SDD 5.2, 5.3 | KH-DB-001, KH-SRC-002, KH-SRC-006 | TC-DR-001 | - | Pass | - |
| DR-002 | Menu item records | SDD 5.2, 5.3 | KH-DB-001, KH-SRC-005 | TC-DR-002 | - | Pass | - |
| DR-003 | Orders and order items | SDD 5.2, 5.4 | KH-DB-001, KH-SRC-003 | TC-DR-003 | CR-004 (Related) | Pass | Selected-item behavior verified; full TC-DR-003 not separately reported; Pass - Integrated regression (0341589) |
| DR-004 | Store profile records | SDD 5.2 | KH-DB-001, KH-SRC-005 | TC-DR-004 | - | Pass | - |
| DR-005 | Data consistency | SDD 5.3, 6.3 | KH-DB-001, KH-SRC-006 | TC-DR-005 | CR-004 (Potential impact reviewed) | Fail | Pre-existing orphan-record defect remains unresolved; Fail - Pre-existing, confirmed in integrated regression (0341589) |
| DR-006 | Authorized test data | SDD 6 (Related) | KH-DB-001, KH-TST-002 | TC-DR-006 | - | Partial | Final seed data clearance remains pending |

CR-004 did not introduce database schema changes, additional indexes or database migrations.

The existing DR-005 orphan-record defect is outside the implemented CR-004 scope and must remain documented.

## 6. Source Code and CI Mapping

| CI ID | Configuration Item | Main Source Files / Paths |
|---|---|---|
| KH-REQ-001 | Software Requirements Specification | docs/requirements/srs.md |
| KH-DES-001 | System Architecture | docs/design/SDD.md Section 3, docs/design/component/, docs/design/deployment/ |
| KH-DES-002 | Entity Relationship Diagram | docs/design/ERD.png |
| KH-DES-003 | Use Case Diagram | docs/design/KaHood Use Case.png, docs/design/use-case/ |
| KH-DES-004 | Software Design Document | docs/design/SDD.md, docs/design/class-diagram/, docs/design/activity/, docs/design/sequence/ |
| KH-SRC-001 | Customer Menu and Homepage | public/index.php, public/menu.php, public/store_menu.php |
| KH-SRC-002 | Store Administrator Authentication | public/admin/login.php, public/admin/login_act.php, public/admin/logout.php, app/admin_core/validation.php |
| KH-SRC-003 | Order Management, Cart, Checkout and Reports | public/admin/order_new.php, public/admin/order_cart*.php, public/admin/order_checkout*.php, public/admin/order_update*.php, public/admin/order_tracker.php, public/admin/order_success.php, public/admin/order_report.php, app/admin_core/order_*.php |
| KH-SRC-004 | Order Tracking, Cancellation and Feedback | public/tracking.php, public/tracking_cancel.php, public/tracking_star.php, public/insert.php, public/insert_autofill.php |
| KH-SRC-005 | Menu and Store Profile Management | public/admin/profile_menu*.php, public/admin/profile.php, public/admin/profile_about_update*.php, public/admin/profile_qr_update.php, public/admin/upload.php |
| KH-SRC-006 | System Administration | public/dev/, app/dev_core/ |
| KH-DB-001 | Database Schema and Test Data | database/schema.sql, database/seed.sql |
| KH-CFG-001 | Database and Environment Configuration | database/connect.example.php, .env.example |
| KH-CFG-002 | GitHub Actions Workflow | .github/workflows/ci.yml |
| KH-CFG-003 | PHP Dependencies | composer.json, composer.lock |
| KH-DOC-001 | SCM Documents and Templates | docs/policies/change-control-policy.md, .github/ISSUE_TEMPLATE/change_request.yml, .github/pull_request_template.md |
| KH-TST-001 | Test Plan and Test Cases | tests/Test_Cases.md, tests/functional/ |
| KH-TST-002 | Test Results | docs/qa/Test_Results_v1.0.0.md, docs/qa/CR-001-controlled-qa.md, docs/qa/CR-002-controlled-qa.md, docs/qa/CR-004-controlled-qa.md, docs/qa/Regression_v1.1.0.md, related developer checks, evidence/qa/ |
| KH-TST-003 | Regression Log | docs/qa/Regression_Log.md |

Source mappings are based on the SRS, SDD and CI Register v0.9.

Related file groupings remain subject to CM and developer review.

**Shared endpoint traceability (FR-021):** Both `public/index.php` (KH-SRC-001) and `public/insert.php` (KH-SRC-004) call `public/insert_autofill.php` (KH-SRC-004). Therefore, FR-021 is mapped to both KH-SRC-001 and KH-SRC-004.

## 7. Change Request Traceability

| CR ID | Issue | Related Requirements | Decision | Implementation Reference | Verification Status |
|---|---|---|---|---|---|
| CR-001 | #23 | FR-027; regression FR-004, FR-005, FR-006, FR-016 | Approved with Conditions | PR #29, commit 4ea19bb, merge fe66e61 | 8 Passed |
| CR-002 | #24 | FR-001, FR-011; regression FR-002, FR-012, FR-019, NFR-001 | Approved with Conditions | PR #32, commit 65faac9, merge 79de951 | 5 Passed, 1 Pre-existing Failure |
| CR-003 | #25 | Proposed payment gateway enhancement | Deferred | Not Applicable | Not Applicable |
| CR-004 | #26 | FR-006, FR-007, FR-020, NFR-002; related tracking and data integrity requirements | Approved with Conditions | PR #36, commit 273097d, merge d277e08 | 4 Passed; 25.5% latency reduction at 10,000 orders |

CR-003 is excluded from release v1.1.0.

No new requirement ID or implementation reference is assigned for the deferred payment gateway.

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

#### Implementation and Verification References

| Item | Reference |
|---|---|
| GitHub Issue | #23 |
| Assignment Reference | Part B CR-002 |
| Requirement | FR-027 |
| User Requirements | UR-005, UR-008 |
| Main Source CI | KH-SRC-003 |
| Dependency CI | KH-CFG-003 |
| Implementation PR | #29 |
| Implementation Commit | 4ea19bb |
| QA Tested Commit | fe66e61 |
| QA Integration PR | #30 |
| QA Evidence Commit | 8db0792 |
| QA Integration Merge | f7ea074 |
| Design Reconciliation PR | #35 |
| QA Result | 8 Passed, 0 Failed, 0 Blocked |
| Formal Closure | Closed |

Evidence:

- [CR-001 Controlled QA Report](../qa/CR-001-controlled-qa.md)
- [CR-001 Developer Checks](../qa/CR-001-developer-checks.md)
- [CR-001 Configuration Audit](../scm/CR-001-configuration-audit.md)
- [Pipeline Verification](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50277216570)

### 7.2 CR-002 Detailed Traceability

| Requirement | Design | Source Code | Test Case | Result |
|---|---|---|---|---|
| FR-001 | SDD 4.1, 6, sequence 03d | public/admin/login_act.php, app/admin_core/validation.php | TC-001 | Pass |
| FR-002 | SDD 4.1, 6 | public/admin/logout.php | TC-002 | Pass |
| FR-011 | SDD 4.1, 6, sequence 03d | public/admin/login_act.php, app/admin_core/validation.php | TC-011 | Pass |
| FR-012 | SDD 4.1, 6 | public/dev/login.php, public/dev/login_act.php, app/dev_core/dev_validation.php | TC-012 | Fail - Pre-existing |
| FR-019 | SDD 4.1, 6 | public/dev/logout.php | TC-019 | Pass |
| NFR-001 | SDD 4.1, 6 | Cashier and developer authentication, dashboard and access-control handlers | TC-NFR-001 | Pass - Sampled scope |

#### Implementation and Verification References

| Item | Reference |
|---|---|
| GitHub Issue | #24 |
| Assignment Reference | Part B CR-001 |
| Main Requirements | FR-001, FR-011 |
| Related User Requirement | UR-004 |
| Main Source CI | KH-SRC-002 |
| Design CI | KH-DES-004 |
| Frozen Product Baseline | 76b0739 |
| Isolated Defect Simulation | 2329f77 |
| Implementation PR | #32 |
| Implementation Commit | 65faac9 |
| Developer Test Commit | ef5ee58 |
| QA Tested Commit | 79de951 |
| Controlled QA PR | #33 |
| QA Evidence Commit | 65aa53e |
| QA Integration Merge | 9d01c35 |
| Authentication Design PR | #34 |
| Authentication Design Commit | 6e44503 |
| Functional Test Script | tests/functional/cashier_login.py |
| QA Result | 5 Passed, 1 Pre-existing Failure, 0 Blocked |
| Formal Closure | Closed |

#### Verification Observations

- Valid cashier credentials successfully reached the correct store dashboards.
- Invalid, uppercase, space-suffixed and empty passwords were rejected in the tested scenarios.
- Cashier logout and session termination passed.
- The failed account-switch scenario removed previous cashier dashboard access.
- Sampled guest and wrong-role access checks passed.
- The cashier authentication handler no longer produced the previously observed uncaught error in the tested revision.
- TC-012 remained a pre-existing developer login failure.

The isolated defect simulation reproduced valid credential rejection. The original Product Baseline allowed the tested cashier accounts to reach their dashboards despite post-redirect errors.

The original baseline results are preserved separately from the simulation and corrected implementation results.

Evidence:

- [CR-002 Controlled QA Report](../qa/CR-002-controlled-qa.md)
- [CR-002 Developer Checks](../qa/CR-002-developer-checks.md)
- [Implementation PR #32](https://github.com/KaHood-SCM/KaHood-SCM/pull/32)
- [Controlled QA PR #33](https://github.com/KaHood-SCM/KaHood-SCM/pull/33)
- [Authentication Design PR #34](https://github.com/KaHood-SCM/KaHood-SCM/pull/34)
- [Pipeline Verification](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50314063395)

### 7.3 CR-003 Deferred Change Traceability

| Item | Reference |
|---|---|
| GitHub Issue | #25 |
| Assignment Reference | Part B CR-004 |
| Proposed Change | Online Payment Gateway |
| CCB Decision | Deferred |
| Decision Date | 18 December 2026 |
| Requirement ID | Not assigned |
| Design Modification | None |
| Source Code Modification | None |
| Test Case Modification | None |
| Implementation Commit | Not Applicable |
| QA Verification | Not Applicable |
| Release v1.1.0 | Excluded |
| Formal Closure | Closed without implementation |

The proposed payment gateway enhancement remains in the change history.

No new requirement, design, source code or test case is established for this deferred change.

Future implementation requires updated impact analysis and fresh CCB approval.

Evidence:

- [CR-003 Issue #25](https://github.com/KaHood-SCM/KaHood-SCM/issues/25)
- [CR-003 Impact Analysis](../scm/impact/CR-003%20Impact%20Analysis.md)
- [PM Deferral Confirmation](https://github.com/KaHood-SCM/KaHood-SCM/issues/25#issuecomment-7836444369)

### 7.4 CR-004 Detailed Traceability

| Requirement | Design | Source Code | Test Case | Result |
|---|---|---|---|---|
| FR-006 | SDD 4.1, 4.3, 7 | public/tracking.php | TC-006 | Pass |
| FR-007 | SDD 4.1, 4.3, 7 | public/tracking.php, public/tracking_cancel.php | TC-007 | Pass |
| FR-020 | SDD 4.1, 4.3, 7 | public/tracking.php, public/tracking_star.php | TC-020 | Pass |
| NFR-002 | SDD 7 | public/tracking.php, related menu and database queries | TC-NFR-002 | Pass - Tested scope |

#### Implementation and Verification References

| Item | Reference |
|---|---|
| GitHub Issue | #26 |
| Assignment Reference | Part B CR-003 |
| Main Requirements | FR-006, NFR-002 |
| Related Requirements | FR-007, FR-020 |
| Related User Requirements | UR-002, UR-003, UR-008 |
| Main Source CI | KH-SRC-004 |
| Design CI | KH-DES-004 |
| Frozen Product Baseline | 76b0739 |
| Implementation PR | #36 |
| Implementation Commit | 273097d |
| Design Commit | c6c08c4 |
| Developer Test Commit | 6b57d36 |
| QA Tested Commit | d277e08 |
| Controlled QA PR | #37 |
| QA Evidence Commit | 24bf2c3 |
| QA Integration Merge | a892ed0 |
| Functional Test Script | tests/functional/tracking.py |
| Database Schema Change | None |
| QA Result | 4 Passed, 0 Failed, 0 Blocked |
| Formal Closure | Closed |

#### Performance Traceability

| Requirement | Dataset | Baseline Median | Optimized Median | Improvement |
|---|---|---|---|---|
| NFR-002 | 1,000 orders | 1.1585 ms | 1.0915 ms | 5.8% |
| NFR-002 | 10,000 orders | 3.7175 ms | 2.7705 ms | 25.5% |

The proposed target of at least 20% lower median latency for the 10,000-order dataset was achieved in the post-merge controlled QA benchmark.

The optimization reduced database reads from three to two, including the store query.

No additional database index, database schema change or ERD data-model change was required.

#### Regression Verification Observations

- Store-specific order tracking returned the expected order information.
- Order cancellation preserved the required order status restrictions.
- Cancellation affected only the selected order item.
- Rating and feedback affected only the selected order item.
- Missing-order handling was checked.
- Normalized HTML output matched across the compared revisions.
- All 120 seeded performance requests passed.
- All six comparison pairs improved for the 10,000-order dataset.

The smaller dataset showed an aggregate improvement of 5.8%, although four individual pairs were slower.

The related checks do not establish that every tracking or data integrity test case has been fully executed.

The benchmark results are limited to local tested conditions and do not establish production performance or full NFR-002 compliance.

Evidence:

- [CR-004 Controlled QA Report](../qa/CR-004-controlled-qa.md)
- [CR-004 Developer Benchmark](../scm/CR-004-benchmark.md)
- [Implementation PR #36](https://github.com/KaHood-SCM/KaHood-SCM/pull/36)
- [Controlled QA PR #37](https://github.com/KaHood-SCM/KaHood-SCM/pull/37)
- [Proposed Performance Target](https://github.com/KaHood-SCM/KaHood-SCM/pull/36#issuecomment-7846372955)
- [Baseline Performance CSV](../../evidence/qa/CR-004/76b0739-perf.csv)
- [Optimized Performance CSV](../../evidence/qa/CR-004/d277e08-perf.csv)
- [Tracking Test Script](../../tests/functional/tracking.py)
- [Pipeline Verification](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50339747561)

## 8. Requirements Coverage Summary

| Requirement Category | Total IDs | Active | Withdrawn | Deferred |
|---|---:|---:|---:|---:|
| Functional Requirements | 27 | 26 | 1 | 0 |
| Non-Functional Requirements | 10 | 8 | 0 | 2 |
| Data Requirements | 6 | 6 | 0 | 0 |
| Total | 43 | 40 | 1 | 2 |

All 40 active requirement IDs are linked to planned test cases.

This represents 100% requirement-to-test mapping coverage, not a 100% test pass rate.

The eight upstream user requirements remain documented in the SRS.

The withdrawn and deferred requirement IDs are retained for configuration history.

### 8.1 Requirement Status

| Requirement ID | Status | Reason |
|---|---|---|
| FR-009 | Withdrawn | Category management is excluded from the active implementation scope |
| NFR-009 | Deferred | Password hashing requires separate approval and implementation |
| NFR-010 | Deferred | System-wide database query safety requires separate approval and implementation |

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

The original baseline verification results shall remain unchanged.

### 9.2 CR-001 Controlled Library Verification

| Result | Number of Test Cases |
|---|---:|
| Passed | 8 |
| Failed | 0 |
| Blocked | 0 |
| Total | 8 |

Tested commit: fe66e61.

The eight cases include four new PDF export cases and four regression cases.

### 9.3 CR-002 Controlled Library Verification

| Result | Number of Test Cases |
|---|---:|
| Passed | 5 |
| Failed - Pre-existing | 1 |
| Blocked | 0 |
| Total | 6 |

Tested commit: 79de951.

The cashier authentication correction passed the relevant controlled QA checks.

TC-012 remains a pre-existing developer authentication failure.

### 9.4 CR-004 Controlled Library Verification

| Result | Number of Test Cases |
|---|---:|
| Passed | 4 |
| Failed | 0 |
| Blocked | 0 |
| Total | 4 |

Tested commit: d277e08.

The controlled QA benchmark achieved a 25.5% reduction in median latency for the 10,000-order dataset.

### 9.5 Combined CR Verification Results

| CR ID | Passed | Failed | Blocked | Total |
|---|---:|---:|---:|---:|
| CR-001 | 8 | 0 | 0 | 8 |
| CR-002 | 5 | 1 | 0 | 6 |
| CR-004 | 4 | 0 | 0 | 4 |
| Total | 17 | 1 | 0 | 18 |

The combined recorded case pass rate is 94.4%.

The failed case is a pre-existing developer authentication failure.

These results represent separate controlled QA runs against different revisions.

Some regression test cases were executed more than once.

The combined results do not represent 18 unique system test cases or complete final release verification.

### 9.6 Current Test Case Coverage

| Test Category | Unique Active Test Cases |
|---|---:|
| Original functional test cases | 25 |
| New PDF export test cases | 4 |
| Non-functional test cases | 8 |
| Data requirement test cases | 6 |
| Total | 43 |

The 43 active test case identifiers cover 40 active functional, non-functional and data requirements.

Additional authentication and tracking scripts provide supporting automated verification evidence.

Targeted integrated regression is complete; full catalogue verification and final release approval remain outstanding.

### 9.7 Pipeline Verification

| Change Request | Tested Revision | Pipeline Result | Evidence |
|---|---|---|---|
| CR-001 | fe66e61 | Both CI jobs passed | [GitHub Actions](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50277216570) |
| CR-002 | 79de951 | Both CI jobs passed | [GitHub Actions](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50314063395) |
| CR-004 | d277e08 | Both CI jobs passed | [GitHub Actions](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50339747561) |
| Integrated Regression Candidate | 0341589 | Both CI jobs passed | [GitHub Actions](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50432271597) |
| Final Release Promotion | Pending | Pending | To be recorded |

Passing automated pipeline checks does not replace complete functional verification or final release approval.

### 9.8 Final Integrated Regression

| Item | Reference / Result |
|---|---|
| Date | 19 December 2026 |
| Tested develop revision | 0341589 |
| QA evidence commit | 03f372d |
| QA integration PR | #39 |
| QA integration merge | 42d8e9a |
| Passed | 20 |
| Failed | 2 |
| Blocked | 0 |
| Total targeted cases | 22 |
| Pass rate | 90.9% |
| PM disposition and release approval | Pending |

The targeted integrated regression passed TC-001, TC-002, TC-003, TC-004, TC-005, TC-006, TC-007, TC-011, TC-015, TC-016, TC-019, TC-020, TC-022, TC-027a through TC-027d, TC-NFR-001 (sampled scope), TC-NFR-002 (tested scope) and TC-DR-003.

TC-012 and TC-DR-005 failed due to pre-existing baseline defects. Developer login produces an uncaught handler error; populated store deletion leaves related food and order records. Both require PM disposition before release.

The 22 targeted cases are distinct from the 18 recorded outcomes of separate CR verification runs. Untested cases are not marked as passed. CR-003 remains deferred and closed without implementation.

Evidence: [Integrated Regression Report](../qa/Regression_v1.1.0.md), [PR #39](https://github.com/KaHood-SCM/KaHood-SCM/pull/39), [QA evidence](../../evidence/qa/0341589f/), [PR CI](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50435869007).

## 10. Known Issues and Outstanding Verification

| Reference | Issue | Current Status |
|---|---|---|
| TC-001 | Cashier login handler error after redirect | Corrected; CR-002 verification passed |
| TC-011 | Invalid cashier login handler error | Corrected; CR-002 verification passed |
| TC-012 | System administrator login handler error | Open - Pre-existing failure confirmed in integrated regression; PM disposition pending |
| TC-DR-005 | Orphan food and order records after populated store deletion | Open - Pre-existing failure confirmed in integrated regression; PM disposition pending |
| TC-NFR-004 | Browser compatibility verification | Pending |
| TC-NFR-008 | Confidentiality verification | Pending |
| TC-DR-006 | Final seed data clearance | Partial |
| TC-018 | Complete invalid order reference verification | Related checks passed; full retest not separately reported |
| TC-023 | Tracking totals, ETA and refresh | Related output checks passed; full retest not separately reported |
| TC-NFR-006 | Complete data integrity verification | Selected-item checks passed; full retest not separately reported |
| CR-001 | PDF export configuration audit | Design reconciliation integrated; CR closed; final design review pending |
| CR-002 | Authentication simulation and correction | Implemented and verified within tested scope |
| CR-004 | Performance profiling and optimization | Implemented; proposed benchmark target achieved |
| v1.1.0 | Targeted integrated regression | Completed: 20 Passed, 2 Failed, 0 Blocked; PM approval pending |

The original cashier login handler errors do not establish that valid credentials were rejected in the frozen Product Baseline.

CR-002 resolves the tested cashier authentication behavior but does not resolve the pre-existing developer login failure.

CR-004 does not resolve unrelated database integrity defects.

Existing unresolved issues must be reviewed and documented before final release approval.

## 11. Traceability Maintenance

The Configuration Manager shall:

- Maintain requirement, design, source code and test case references.
- Update affected CI records after approved changes.
- Record implementation commits and pull requests.
- Maintain links to QA and regression evidence.
- Preserve the original baseline verification results.
- Record deferred and withdrawn requirements without reusing their identifiers.
- Maintain consistency between the CI Register, CSA Report and RTM.
- Retain evidence of design reconciliation and recovered configuration items.
- Distinguish direct implementation changes from regression and related verification.
- Record unresolved defects without incorrectly marking them as passed.
- Update formal closure and release references after approval.
- Update the traceability matrix before the final v1.1.0 release.

## 12. Evidence and References

- [Software Requirements Specification](srs.md)
- [Software Design Description](../design/SDD.md)
- [Configuration Item Register](../ci-register.md)
- [Configuration Status Accounting Report](../csa/configuration-status-report.md)
- [Test Cases](../../tests/Test_Cases.md)
- [Baseline Test Results](../qa/Test_Results_v1.0.0.md)
- [CR-001 Controlled QA Report](../qa/CR-001-controlled-qa.md)
- [CR-002 Controlled QA Report](../qa/CR-002-controlled-qa.md)
- [CR-004 Controlled QA Report](../qa/CR-004-controlled-qa.md)
- [CR-004 Benchmark](../scm/CR-004-benchmark.md)
- [Configuration Audit](../scm/CR-001-configuration-audit.md)
- [Regression Log](../qa/Regression_Log.md)
- [CR-001 Issue #23](https://github.com/KaHood-SCM/KaHood-SCM/issues/23)
- [CR-002 Issue #24](https://github.com/KaHood-SCM/KaHood-SCM/issues/24)
- [CR-003 Issue #25](https://github.com/KaHood-SCM/KaHood-SCM/issues/25)
- [CR-004 Issue #26](https://github.com/KaHood-SCM/KaHood-SCM/issues/26)
- [CR-001 Implementation PR #29](https://github.com/KaHood-SCM/KaHood-SCM/pull/29)
- [CR-001 QA Integration PR #30](https://github.com/KaHood-SCM/KaHood-SCM/pull/30)
- [CR-002 Implementation PR #32](https://github.com/KaHood-SCM/KaHood-SCM/pull/32)
- [CR-002 Controlled QA PR #33](https://github.com/KaHood-SCM/KaHood-SCM/pull/33)
- [Authentication Design PR #34](https://github.com/KaHood-SCM/KaHood-SCM/pull/34)
- [Design Reconciliation PR #35](https://github.com/KaHood-SCM/KaHood-SCM/pull/35)
- [CR-004 Implementation PR #36](https://github.com/KaHood-SCM/KaHood-SCM/pull/36)
- [CR-004 Controlled QA PR #37](https://github.com/KaHood-SCM/KaHood-SCM/pull/37)
- [Baseline Candidate CI Evidence](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50163020680)
- [CR-001 CI Evidence](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50277216570)
- [CR-002 CI Evidence](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50314063395)
- [CR-004 CI Evidence](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50339747561)
- [GitHub Repository](https://github.com/KaHood-SCM/KaHood-SCM)
- DEQ3093 Software Configuration Management Group Assignment

- [Final Integrated Regression Report](../qa/Regression_v1.1.0.md)
- [Final Regression PR #39](https://github.com/KaHood-SCM/KaHood-SCM/pull/39)
- [Integrated Regression Evidence](../../evidence/qa/0341589f/)

## 13. Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | 18 December 2026 | CM | Initial consolidated traceability matrix covering 43 requirement IDs, baseline test results, CR decisions and CR-001 verification |
| 0.2 | 18 December 2026 | Lead Developer / Architect | Proposed design references for the recovered views and SDD 0.4. Test status remains the CM snapshot from PR #31; see subsequent CR-002 evidence for reconciliation. |
| 0.3 | 19 December 2026 | CM | Reconciled CR-002 and CR-004 implementation and verification evidence, updated design and CI references, recorded performance results, preserved historical baseline results and documented outstanding verification. |
| 0.4 | 19 December 2026 | CM | Reconciled CI Register v0.9, CSA v0.3, CR closure and targeted integrated regression evidence; retained baseline results and pending PM disposition. |

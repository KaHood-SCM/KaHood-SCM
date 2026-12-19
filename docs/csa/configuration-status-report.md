
# Configuration Status Accounting (CSA) Report

## KaHood Tracker System

| Document Information | Details |
|---|---|
| Project | KaHood-SCM |
| Document | Configuration Status Accounting Report |
| Version | 0.2 |
| Prepared By | Nur Izatul Wadiah Binti Tamin |
| Role | Configuration Manager (CM) |
| Date | 18 December 2026 |
| Target Release | v1.1.0 |
| Configuration Snapshot | a892ed0 |
| Status | Updated - Pending Final Review and Release Approval |

## 1. Introduction

This report records the status of configuration items, baselines, change requests, implementation activities and software verification for the KaHood Tracker System.

The purpose of this report is to maintain traceability, monitor approved changes and ensure that configuration records remain consistent throughout the project lifecycle.

This report covers all four Change Requests, including their evaluation, approval, implementation, verification and closure status.

## 2. Baseline Status

| Baseline | Git Tag | Commit SHA | Status |
|---|---|---|---|
| Requirement Baseline | v1.0.0-req | 49a0571 | Tagged |
| Design Baseline | v1.0.0-des | 3ff7bb3 | Tagged |
| Product Baseline | v1.0.0-prod | 76b0739 | Tagged |
| Updated Product Release | v1.1.0 | - | Pending Release Approval |

The Requirement Baseline contains SRS v0.3, while the Design Baseline contains SDD v0.1.

The working requirements document is SRS v0.4, and the working design document is SDD v0.4 (draft).

The original baseline tags and their contents are retained without modification.

Formal approval records must be retained alongside the original draft or pending approval labels in the tagged documents.

### 2.1 Baseline Establishment Records

| Baseline | Related Pull Request |
|---|---|
| Requirement Baseline | PR #17 |
| Design Baseline | PR #18 |
| Product Baseline | PR #22 |

The Product Baseline was merged on 18 December 2026 at 10:35 MYT. The four change requests were opened between 12:03 and 13:38 MYT.

The annotated product tag was created at 17:54 MYT and points to the original product merge commit `76b0739`.

The difference between the product merge time and tag creation time is recorded for configuration traceability.

## 3. Configuration Item Status

The current configuration accounting snapshot contains 19 configuration items based on CI Register v0.7.

### 3.1 CI Status Summary

| CI Status | Total |
|---|---:|
| Baselined (Unchanged) | 7 |
| Changed | 11 |
| New | 1 |
| Total | 19 |

These counts represent the current configuration status before formal approval of release v1.1.0.

### 3.2 Complete Configuration Item Status

| CI ID | Configuration Item | Baseline Version | Current Revision | Related CR | Status | Last Commit |
|---|---|---|---|---|---|---|
| KH-REQ-001 | Software Requirements Specification | 0.3 | 0.4 | CR-001 | Changed | 4ea19bb |
| KH-DES-001 | System Architecture | SDD 0.1 | SDD 0.4 | CR-001, CR-002 and design recovery | Changed | feaa4de |
| KH-DES-002 | Entity Relationship Diagram | 1.0 | 1.0 | None | Baselined | 3ff7bb3 |
| KH-DES-003 | Use Case Diagram | 1.0 | 1.1 proposed | CR-001 | Changed | feaa4de |
| KH-DES-004 | Software Design Document | 0.1 | 0.4 draft | CR-001, CR-002, CR-004 | Changed | 5b6350c |
| KH-SRC-001 | Customer Menu and Homepage | 1.0 | 1.0 | None | Baselined | 5f52542 |
| KH-SRC-002 | Store Administrator Authentication | 1.0 | 1.1 | CR-002 | Changed | 65faac9 |
| KH-SRC-003 | Order Management, Cart, Checkout and Reports | 1.0 | 1.1 | CR-001 | Changed | 4ea19bb |
| KH-SRC-004 | Order Tracking, Cancellation and Feedback | 1.0 | 1.1 | CR-004 | Changed | 273097d |
| KH-SRC-005 | Menu, Category and Store Profile Management | 1.0 | 1.0 | None | Baselined | 5f52542 |
| KH-SRC-006 | System Administration | 1.0 | 1.0 | None | Baselined | 5f52542 |
| KH-DB-001 | Database Schema and Historical Test Data | 1.0 | 1.0 | None | Baselined | 0e5df5e |
| KH-CFG-001 | Database and Environment Configuration | 1.0 | 1.0 | None | Baselined | 5f52542 |
| KH-CFG-002 | GitHub Actions Workflow | 1.0 | 1.2 | CR-001, CR-002 | Changed | ef5ee58 |
| KH-CFG-003 | PHP Dependencies | N/A | 1.0 | CR-001 | New | 4ea19bb |
| KH-DOC-001 | SCM Documents and Templates | 1.0 | 1.0 | None | Baselined | See CI Register Section 6 |
| KH-TST-001 | Test Plan and Test Cases | 0.2 | Test Cases 0.3 and updated scripts | CR-001, CR-002, CR-004 | Changed | 6b57d36 |
| KH-TST-002 | Test Results | 0.2 | Updated QA results | CR-001, CR-002, CR-004 | Changed | 24bf2c3 |
| KH-TST-003 | Regression Log | 0.2 | Updated regression records | CR-001, CR-002, CR-004 | Changed | 24bf2c3 |

The original baseline versions are preserved. Versions assigned by the Configuration Manager are separate from the Git release version.

Recovered design diagrams are grouped under existing design configuration items.

Reference: [CI Register](../ci-register.md).

### 3.3 Requirements Traceability Matrix

The complete Requirements Traceability Matrix records 43 requirement IDs.

| Requirement Category | Total | Active | Withdrawn | Deferred |
|---|---:|---:|---:|---:|
| Functional Requirements | 27 | 26 | 1 | 0 |
| Non-Functional Requirements | 10 | 8 | 0 | 2 |
| Data Requirements | 6 | 6 | 0 | 0 |
| Total | 43 | 40 | 1 | 2 |

The eight user requirements are recorded as upstream stakeholder requirements in the SRS.

All active requirements are mapped to planned test cases. Test coverage does not mean that every requirement has passed verification.

FR-009 remains withdrawn. NFR-009 and NFR-010 remain deferred.

The complete RTM is maintained separately and forms part of this CSA report.

Reference: [Complete Requirements Traceability Matrix](../requirements/traceability-matrix.md).

### 3.4 Change-Level Traceability Summary

| Requirement | Design | Source CI | Test Cases | CR |
|---|---|---|---|---|
| FR-027 | SDD Section 4.4 | KH-SRC-003, KH-CFG-003 | TC-027a to TC-027d | CR-001 |
| FR-001, FR-002, FR-011 | SDD Section 4.1 and sequence 03d | KH-SRC-002 | TC-001, TC-002, TC-011 | CR-002 |
| NFR-001 | SDD Sections 4.1 and 6 | KH-SRC-002 | TC-NFR-001 | CR-002 |
| FR-006, FR-007, FR-020 | SDD Sections 4 and 7 | KH-SRC-004 | TC-006, TC-007, TC-020 | CR-004 |
| NFR-002 | SDD Section 7 | KH-SRC-004 | TC-NFR-002 and tracking benchmark | CR-004 |

CR-003 has no implemented requirement, design, code or test changes because it was deferred.

## 4. Change Request Status

| CR ID | GitHub Issue | Description | CCB Decision | Current Status |
|---|---|---|---|---|
| CR-001 | #23 | PDF Order Report Export | Approved | Implemented and QA verified |
| CR-002 | #24 | Cashier Authentication Fix | Approved with Conditions | Implemented; cashier fix verified |
| CR-003 | #25 | Online Payment Gateway | Deferred | Excluded from v1.1.0 |
| CR-004 | #26 | Order Tracking Query Optimization | Approved with Conditions | Implemented; controlled QA passed |

Formal closure of the approved changes remains pending confirmation.

### 4.1 Assignment CR Mapping

| Tracker CR ID | GitHub Issue | Assignment Reference |
|---|---|---|
| CR-001 | #23 | Part B CR-002 - New Requirement |
| CR-002 | #24 | Part B CR-001 - Critical Defect |
| CR-003 | #25 | Part B CR-004 - Deferred Payment Enhancement |
| CR-004 | #26 | Part B CR-003 - Performance Issue |

The tracker CR numbering is retained throughout the configuration records to avoid confusion with GitHub issue references.


### 4.2 CCB Voting Summary

| CCB Member | Role | CR-001 | CR-002 | CR-003 | CR-004 |
|---|---|---|---|---|---|
| Nur Izatul Wadiah | Configuration Manager | Approve with Conditions | Approve | Defer | Approve |
| Naufal | Lead Developer / Architect | Approve with Conditions | Abstain | Defer | Approve with Conditions |
| Aliff | QA Lead | Approve with Conditions | Approve with Conditions | Defer | Approve with Conditions |
| Ain | Project Manager | Authorized to proceed | Authorized to proceed | Confirmed deferral | Authorized to proceed |

CR-001 received unanimous conditional approval from the three voting members, followed by PM authorization.

The Lead Developer abstained from CR-002 voting due to a conflict of interest as the requester and proposed implementer.

CR-002 and CR-004 decisions are recorded as conditional approvals based on member votes and PM authorization.

CR-003 was formally deferred by the Project Manager following unanimous deferral votes.


### 4.3 Change Request Summary Statistics

| Category | Total |
|---|---:|
| Total Change Requests | 4 |
| Evaluated | 4 |
| Approved (including conditional approvals) | 3 |
| Deferred | 1 |
| Rejected | 0 |
| Confirmed Implemented | 3 |
| Controlled QA Executed | 3 |
| Approved CRs Awaiting Implementation Evidence | 0 |
| Formal Closure Confirmed | Pending verification |

The implementation completion rate for approved CRs is 3 out of 3 (100%).

The controlled QA execution rate for approved CRs is 3 out of 3 (100%).

These figures do not represent a 100% test pass rate or formal release approval.

### 4.4 Change Request Lifecycle

| CR ID | Submitted | Evaluated | Decided | Implemented | Verified | Closed |
|---|---|---|---|---|---|---|
| CR-001 | Yes | Yes | Approved | Yes | 8 cases passed | Pending confirmation |
| CR-002 | Yes | Yes | Approved with Conditions | Yes | Cashier fix verified; one pre-existing failure | Pending confirmation |
| CR-003 | Yes | Yes | Deferred | N/A | N/A | Deferral retained |
| CR-004 | Yes | Yes | Approved with Conditions | Yes | 4 cases passed | Pending confirmation |

Deferred change requests must remain in the change log and must not be deleted.

The GitHub issue records and this lifecycle table provide structured change tracking.

## 5. Impact Analysis Summary

| CR ID | Cost | Schedule | Technical Risk | Functionality Impact |
|---|---|---|---|---|
| CR-001 | Low | Medium | Medium | Medium |
| CR-002 | Low | Medium | High | High |
| CR-003 | High | High | High | High |
| CR-004 | Low | Medium | Medium | Low |

### 5.1 Estimated Effort

| CR ID | Estimated Effort | Estimated Duration |
|---|---|---|
| CR-001 | Refer to original impact analysis | 1-2 working days |
| CR-002 | 6 person-hours | 1 working day |
| CR-003 | Subject to provider evaluation | 5-10 or more working days |
| CR-004 | 6-8 person-hours | 1 working day |

These estimates represent planning assessments rather than actual implementation costs or durations.

The CR-001 cost, schedule, risk and functionality ratings are reconciled using the configuration audit and original impact analysis reference.

## 6. CR-001 - PDF Order Report Export

### 6.1 Change Description

Introduce PDF export functionality that allows authorized cashiers to download reports for selected orders.

The feature uses Dompdf 3.1.6 and preserves store-level access control without requiring database schema changes.

### 6.2 Affected Configuration Items

| CI ID | Configuration Item | Status |
|---|---|---|
| KH-REQ-001 | SRS | Changed |
| KH-DES-001 | System Architecture | Changed through design reconciliation |
| KH-DES-003 | Use Case Diagram | Changed through design reconciliation |
| KH-DES-004 | SDD | Changed |
| KH-SRC-003 | Order Management and Reports | Changed |
| KH-CFG-002 | GitHub Actions Workflow | Changed |
| KH-CFG-003 | PHP Dependencies | New |
| KH-TST-001 | Test Cases | Changed |
| KH-TST-002 | Test Results | Changed |
| KH-TST-003 | Regression Log | Changed |

### 6.3 Decision and Implementation Record

| Item | Details |
|---|---|
| GitHub Issue | #23 |
| CCB Decision | Approved |
| Decision Date | 18 December 2026 |
| Requirement | FR-027 |
| Design Reference | SDD Section 4.4 |
| Implementation Branch | feature/23-order-pdf-export |
| Implementation PR | #29 |
| Implementation Commit | 4ea19bb |
| Implementation Merge | fe66e61 |
| QA Integration PR | #30 |
| QA Commit | 8db0792 |
| QA Integration Merge | f7ea074 |
| Initial CM Documentation PR | #31 |
| Initial CM Documentation Merge | 824f6cb |
| Design Reconciliation PR | #35 |
| Target Branch | develop |
| Target Release | v1.1.0 |
| Implementation Status | Completed |
| QA Status | Passed within tested scope |
| Closure Status | Pending PM confirmation |

### 6.4 Approval Conditions

- Verify PDF content accuracy and selected order reporting.
- Ensure that only authorized cashiers can access their own store reports.
- Verify dependency compatibility and installation.
- Update the affected configuration items and requirement traceability.
- Complete QA verification before formal closure.

### 6.5 Verification Results

| Test Case | Description | Result |
|---|---|---|
| TC-027a | PDF content and accuracy | Pass |
| TC-027b | Authorization and store isolation | Pass |
| TC-027c | Input validation and limits | Pass |
| TC-027d | Dependency failure and recovery | Pass |
| TC-004 | Order checkout regression | Pass |
| TC-005 | Order status regression | Pass |
| TC-006 | Customer tracking regression | Pass |
| TC-016 | Store-specific order isolation | Pass |

Total: 8 Passed, 0 Failed, 0 Blocked.

Both GitHub Actions CI jobs passed. PHP syntax checks passed for 79 files.

The controlled QA report tested the implementation merge commit `fe66e61`.

### 6.6 Configuration Audit Findings

The configuration audit identified missing architecture diagrams, inconsistent design references and a use case diagram that did not include PDF export.

PR #35 recovered design assets and reconciled the working SDD.

The recovered diagrams are recorded as changes to existing design configuration items rather than being added to the original baseline.

The ERD and database schema remain unchanged.

Final design acceptance, decision reconciliation and PM closure remain subject to confirmation.

### 6.7 Evidence

- [Change Request Issue #23](https://github.com/KaHood-SCM/KaHood-SCM/issues/23)
- [CCB and PM Authorization](https://github.com/KaHood-SCM/KaHood-SCM/issues/23#issuecomment-7836313144)
- [CR-001 Impact Analysis](../scm/impact/CR-001%20Impact%20Analysis.md)
- [Controlled QA Report](../qa/CR-001-controlled-qa.md)
- [Developer Checks](../qa/CR-001-developer-checks.md)
- [Implementation PR #29](https://github.com/KaHood-SCM/KaHood-SCM/pull/29)
- [QA Integration PR #30](https://github.com/KaHood-SCM/KaHood-SCM/pull/30)
- [CM Documentation PR #31](https://github.com/KaHood-SCM/KaHood-SCM/pull/31)
- [Configuration Audit](../scm/CR-001-configuration-audit.md)
- [Design Reconciliation PR #35](https://github.com/KaHood-SCM/KaHood-SCM/pull/35)
- [Pipeline Verification](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50277216570)
- evidence/qa/fe66e61e/all.pdf
- evidence/qa/fe66e61e/filtered.pdf
- evidence/qa/fe66e61e/checks.log

## 7. CR-002 - Cashier Authentication Fix

### 7.1 Change Description

Investigate and simulate a critical authentication defect where valid cashier credentials are rejected.

The correction restores valid cashier access while maintaining password validation, session security and store-level authorization.

The password rejection scenario was reproduced on an isolated simulation branch. It was not confirmed as an actual password rejection defect in the original product baseline.

### 7.2 Affected Configuration Items

| CI ID | Configuration Item | Actual Impact |
|---|---|---|
| KH-REQ-001 | SRS | Existing requirements referenced; no additional SRS revision |
| KH-DES-001 | System Architecture | Authentication-related design reconciliation |
| KH-DES-004 | SDD | Updated cashier authentication and session design |
| KH-SRC-002 | Store Administrator Authentication | Corrected credential validation and session handling |
| KH-CFG-002 | GitHub Actions Workflow | Added authentication verification |
| KH-TST-001 | Test Cases | Added authentication regression scenarios |
| KH-TST-002 | Test Results | Recorded baseline, simulated defect and corrected results |
| KH-TST-003 | Regression Log | Recorded authentication regression results |

### 7.3 Decision and Implementation Record

| Item | Details |
|---|---|
| GitHub Issue | #24 |
| Priority | Critical |
| Risk | High |
| CCB Decision | Approved with Conditions |
| Decision Date | 18 December 2026 |
| Configuration Manager | Approve |
| Lead Developer / Architect | Abstain - Conflict of Interest |
| QA Lead | Approve with Conditions |
| Project Manager | Authorized to proceed |
| Product Baseline | v1.0.0-prod |
| Baseline Commit | 76b0739 |
| Simulated Defect Commit | 2329f77 |
| Simulation Branch | simulation/cr-002-rejection |
| Implementation Branch | hotfix/cr-002-cashier-login |
| Implementation PR | #32 |
| Implementation Commit | 65faac9 |
| Developer Test Commit | ef5ee58 |
| Implementation Merge | 79de951 |
| Controlled QA PR | #33 |
| Controlled QA Commit | 65aa53e |
| Controlled QA Merge | 9d01c35 |
| Authentication Design PR | #34 |
| Authentication Design Commit | 6e44503 |
| Target Release | v1.1.0 |
| Implementation Status | Completed |
| QA Status | Cashier fix verified; one pre-existing failure |
| Closure Status | Pending formal confirmation |

### 7.4 Approval Conditions

- Preserve existing password validation and access controls.
- Ensure valid credentials are accepted and invalid credentials are rejected.
- Verify correct store access and secure session management.
- Keep the simulated defect isolated from protected branches.
- Record separate baseline, simulated failure and corrected revision evidence.
- Require independent security review and passing GitHub Actions checks.
- Complete authentication and regression testing.

### 7.5 Implementation Summary

The implementation modified the following source files:

- public/admin/login_act.php
- app/admin_core/validation.php

The correction uses a parameterized credential lookup and regenerates the session ID.

The authentication verification script is recorded in:

- tests/functional/cashier_login.py

No database schema change was required.

### 7.6 Three-Revision Comparison

| Revision | Commit | Observation |
|---|---|---|
| Frozen Product Baseline | 76b0739 | Both cashier accounts reached their respective stores despite post-redirect cashier errors |
| Isolated Defect Simulation | 2329f77 | Both valid cashier accounts were denied access |
| Corrected Implementation | 79de951 | Both cashier accounts reached the correct stores without uncaught cashier errors |

This comparison distinguishes the simulated rejection scenario from the actual behavior of the frozen product baseline.

### 7.7 Verification Results

| Test Case | Description | Result |
|---|---|---|
| TC-001 | Valid cashier login and store access | Pass |
| TC-002 | Cashier logout and session termination | Pass |
| TC-011 | Invalid credential rejection | Pass |
| TC-012 | Developer authentication regression | Fail - Pre-existing |
| TC-019 | Developer logout regression | Pass |
| TC-NFR-001 | Security verification | Pass - Sampled scope |

Total: 5 Passed, 1 Pre-existing Failure, 0 Blocked.

Both GitHub Actions CI jobs passed.

Local PHP syntax checks passed for all 97 tracked PHP files, including archived files.

The corrected cashier authentication behavior was verified against implementation merge `79de951`.

The developer login failure at `public/dev/login_act.php` was also present in the frozen product baseline and is not a new regression introduced by CR-002.

TC-NFR-001 passed within the sampled access-control verification scope. This does not establish full system security compliance.

Formal QA acceptance and CR closure remain subject to confirmation.

### 7.8 Evidence

- [CR-002 Impact Analysis](../scm/impact/CR-002%20Impact%20Analysis.md)
- [CCB Review - Issue #24](https://github.com/KaHood-SCM/KaHood-SCM/issues/24)
- [CM Approval](https://github.com/KaHood-SCM/KaHood-SCM/issues/24#issuecomment-7835600449)
- [Lead Developer Abstention](https://github.com/KaHood-SCM/KaHood-SCM/issues/24#issuecomment-7836284178)
- [QA Approval](https://github.com/KaHood-SCM/KaHood-SCM/issues/24#issuecomment-7836303671)
- [PM Authorization](https://github.com/KaHood-SCM/KaHood-SCM/issues/24#issuecomment-7836372685)
- [Implementation PR #32](https://github.com/KaHood-SCM/KaHood-SCM/pull/32)
- [Controlled QA PR #33](https://github.com/KaHood-SCM/KaHood-SCM/pull/33)
- [Authentication Design PR #34](https://github.com/KaHood-SCM/KaHood-SCM/pull/34)
- [Controlled QA Report](../qa/CR-002-controlled-qa.md)
- [Developer Checks](../qa/CR-002-developer-checks.md)
- [Pipeline Verification](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50314063395)

## 8. CR-003 - Online Payment Gateway Integration

### 8.1 Change Description

Integrate an external payment gateway to support digital payments and verified transaction status.

### 8.2 Potentially Affected Configuration Items

| CI ID | Configuration Item |
|---|---|
| KH-REQ-001 | SRS |
| KH-DES-001 | System Architecture |
| KH-DES-002 | ERD |
| KH-DES-003 | Use Case Diagram |
| KH-DES-004 | SDD |
| KH-SRC-003 | Order Management and Checkout |
| KH-DB-001 | Database Schema |
| KH-CFG-001 | Environment Configuration |
| KH-TST-001 | Test Cases |
| KH-TST-002 | Test Results |
| KH-TST-003 | Regression Log |

These items are potentially affected only. No CI modifications were introduced for CR-003.

### 8.3 Decision Record

| Item | Details |
|---|---|
| GitHub Issue | #25 |
| Priority | Low for current release |
| Risk | High |
| CCB Decision | Deferred |
| Decision Date | 18 December 2026 |
| Configuration Manager | Defer |
| Lead Developer / Architect | Defer |
| QA Lead | Defer |
| Project Manager | Confirmed Deferral |
| Implementation Branch | Not Applicable |
| Implementation PR | Not Applicable |
| Implementation Commit | Not Applicable |
| QA Status | Not Applicable |
| CI Modification | None |
| Release v1.1.0 | Excluded |
| Future Release | Potentially v2.0.0, subject to approval |
| Status | Deferred |

### 8.4 Deferral Justification

- High development and maintenance costs.
- Estimated duration of 5-10 working days or more.
- Security and transaction integrity risks.
- External payment provider dependencies.
- Unconfirmed budget and provider fees.
- Additional integration and regression testing requirements.

### 8.5 Conditions for Reconsideration

- Confirm the payment provider, budget, schedule and resources.
- Establish secure API credential management and server-side payment verification.
- Prevent duplicate transactions and inconsistent order status.
- Address outstanding database integrity and confidentiality concerns.
- Prepare sandbox integration, security and regression testing.
- Submit an updated impact analysis for fresh CCB approval.

The deferred request shall remain in the change log for future reconsideration.

### 8.6 Evidence

- [CR-003 Impact Analysis](../scm/impact/CR-003%20Impact%20Analysis.md)
- [CCB Review - Issue #25](https://github.com/KaHood-SCM/KaHood-SCM/issues/25)
- [CM Vote](https://github.com/KaHood-SCM/KaHood-SCM/issues/25#issuecomment-7835826265)
- [Lead Developer Vote](https://github.com/KaHood-SCM/KaHood-SCM/issues/25#issuecomment-7836397434)
- [QA Lead Vote](https://github.com/KaHood-SCM/KaHood-SCM/issues/25#issuecomment-7836435841)
- [PM Deferral Confirmation](https://github.com/KaHood-SCM/KaHood-SCM/issues/25#issuecomment-7836444369)

## 9. CR-004 - Order Tracking Query Optimization

### 9.1 Change Description

Investigate and optimize order tracking queries to improve performance when processing large datasets while preserving existing functionality and data integrity.

The implementation focuses on the storeID and orderID lookup in `public/tracking.php`.

### 9.2 Affected Configuration Items

| CI ID | Configuration Item | Actual Impact |
|---|---|---|
| KH-SRC-004 | Order Tracking, Cancellation and Feedback | Optimized tracking lookup |
| KH-DES-004 | SDD | Updated performance design and rollback information |
| KH-TST-001 | Test Cases | Added tracking benchmark and action regression script |
| KH-TST-002 | Test Results | Recorded before and after performance results |
| KH-TST-003 | Regression Log | Recorded tracking regression results |
| KH-DB-001 | Database Schema | Reviewed; no schema or index change |

### 9.3 Decision and Implementation Record

| Item | Details |
|---|---|
| GitHub Issue | #26 |
| Requester | Nur Izatul Wadiah Binti Tamin |
| Requester Role | Configuration Manager |
| Priority | Medium |
| Risk | Medium, potentially low after profiling |
| CCB Decision | Approved with Conditions |
| Decision Date | 18 December 2026 |
| Configuration Manager | Approve |
| Lead Developer / Architect | Approve with Conditions |
| QA Lead | Approve with Conditions |
| Project Manager | Authorized to proceed |
| Product Baseline | v1.0.0-prod |
| Baseline Commit | 76b0739 |
| Implementation Branch | feature/cr-004-order-tracking-optimization |
| Implementation PR | #36 |
| Implementation Commit | 273097d |
| Design Commit | c6c08c4 |
| Latest Developer Test Commit | 6b57d36 |
| Implementation Merge | d277e08 |
| Controlled QA PR | #37 |
| Controlled QA Commit | 24bf2c3 |
| Controlled QA Merge | a892ed0 |
| Implementation Status | Completed |
| QA Status | Passed within tested scope |
| Target Release | v1.1.0 |
| Closure Status | Pending PM confirmation |

The final approval route must be retained in the decision record. Fast-track approval is not assumed solely because the implementation is localized.

### 9.4 Approval Conditions

- Confirm the frozen product baseline commit.
- Reproduce and measure the performance bottleneck before optimization.
- Use identical synthetic datasets and testing conditions.
- Conduct repeated warm measurements for each revision.
- Compare query execution plans and median response times.
- Verify identical order results, statuses and store isolation.
- Perform regression testing for tracking, cancellation and feedback.
- Verify insert and update performance if an index is introduced.
- Record passing GitHub Actions checks and independent review.
- Use PM fast-track approval only if the change is confirmed as localized, reversible and low-risk.
- Escalate structural database changes, migrations or access-control changes to the CCB before implementation.

The proposed performance target is at least 20% lower median response time for the 10,000-order dataset.

### 9.5 Implementation Summary

The optimization removes a redundant database lookup and reuses the item ID obtained from the existing order query.

| Measurement | Before | After |
|---|---|---|
| Database reads including store query | 3 | 2 |
| Database schema changes | None | None |
| Additional database indexes | None | None |

The existing database index is retained.

No database migration, ERD modification or write-path implementation change was required.

The updated functional test script verifies the correct item selection, cancellation and feedback behavior.

### 9.6 Performance Verification

The controlled QA benchmark compared the frozen Product Baseline `76b0739` with the merged implementation `d277e08`.

| Dataset | Baseline Median (ms) | Optimized Median (ms) | Improvement | Result |
|---|---:|---:|---:|---|
| 1,000 orders | 1.1585 | 1.0915 | 5.8% | Diagnostic improvement |
| 10,000 orders | 3.7175 | 2.7705 | 25.5% | Proposed target achieved |

Improvement (%) = (Baseline Median - Optimized Median) / Baseline Median x 100.

The post-merge benchmark used six balanced comparison pairs, with five warm-up requests followed by 100 measured HTTP requests per dataset in each invocation.

All six comparison pairs improved for the 10,000-order dataset.

The smaller dataset showed an aggregate improvement of 5.8%, although four individual pairs were slower.

The 25.5% reduction exceeds the proposed 20% target for the larger dataset.

The benchmark represents local tested conditions and does not establish production performance or full NFR-002 compliance.

### 9.7 Functional and Regression Verification

| Test Case | Description | Result |
|---|---|---|
| TC-006 | Order tracking and store isolation | Pass |
| TC-007 | Order cancellation | Pass |
| TC-020 | Order rating and feedback | Pass |
| TC-NFR-002 | Performance verification | Pass - Tested scope |

Total: 4 Passed, 0 Failed, 0 Blocked.

All 120 seeded performance requests passed across the baseline and optimized revisions.

The normalized HTML output matched for both revisions within each benchmark dataset size.

Cancellation and feedback tests modified only the intended order item.

Both GitHub Actions CI jobs passed. PHP syntax verification passed all 78 files within the tested scope.

Formal PM acceptance and CR closure remain subject to confirmation.

### 9.8 Evidence

- [CR-004 Impact Analysis](../scm/impact/CR-004%20Impact%20Analysis.md)
- [CCB Review - Issue #26](https://github.com/KaHood-SCM/KaHood-SCM/issues/26)
- [CM Approval](https://github.com/KaHood-SCM/KaHood-SCM/issues/26#issuecomment-7835971070)
- [Lead Developer Approval](https://github.com/KaHood-SCM/KaHood-SCM/issues/26#issuecomment-7836498239)
- [QA Approval](https://github.com/KaHood-SCM/KaHood-SCM/issues/26#issuecomment-7836501106)
- [PM Authorization](https://github.com/KaHood-SCM/KaHood-SCM/issues/26#issuecomment-7836580291)
- [Implementation PR #36](https://github.com/KaHood-SCM/KaHood-SCM/pull/36)
- [Controlled QA PR #37](https://github.com/KaHood-SCM/KaHood-SCM/pull/37)
- [Proposed Performance Target](https://github.com/KaHood-SCM/KaHood-SCM/pull/36#issuecomment-7846372955)
- [Controlled QA Report](../qa/CR-004-controlled-qa.md)
- [Developer Benchmark](../scm/CR-004-benchmark.md)
- [Baseline Performance CSV](../../evidence/qa/CR-004/76b0739-perf.csv)
- [Optimized Performance CSV](../../evidence/qa/CR-004/d277e08-perf.csv)
- [Tracking Test Script](../../tests/functional/tracking.py)
- [Pipeline Verification](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50339747561)

## 10. Overall Verification Status

### 10.1 CR Verification Summary

| CR ID | CCB Decision | Implementation | QA Verification | Closure |
|---|---|---|---|---|
| CR-001 | Approved | Completed | 8 Passed | Pending PM confirmation |
| CR-002 | Approved with Conditions | Completed | 5 Passed, 1 Pre-existing Failure | Pending formal confirmation |
| CR-003 | Deferred | Not Applicable | Not Applicable | Deferral retained |
| CR-004 | Approved with Conditions | Completed | 4 Passed | Pending PM confirmation |

### 10.2 Controlled QA Statistics

| CR ID | Passed | Failed | Blocked | Total |
|---|---:|---:|---:|---:|
| CR-001 | 8 | 0 | 0 | 8 |
| CR-002 | 5 | 1 | 0 | 6 |
| CR-004 | 4 | 0 | 0 | 4 |
| Total | 17 | 1 | 0 | 18 |

The combined pass rate is 17 out of 18 recorded case outcomes (94.4%).

The failed case is TC-012, which is a pre-existing developer authentication failure.

These totals represent recorded outcomes across separate CR verification runs. Some test cases were repeated across different revisions. They do not represent 18 unique system test cases or a complete final release regression.

### 10.3 Original Product Baseline Verification

| Result | Total |
|---|---:|
| Passed | 23 |
| Failed | 4 |
| Partial | 10 |
| Pending | 2 |
| Total | 39 |

The original Product Baseline test results are retained as historical evidence.

Later CR verification results supplement the original baseline results without replacing the historical records.

Reference: [Original Product Baseline Test Results](../qa/Test_Results_v1.0.0.md).

### 10.4 Known Issues and Limitations

| Issue | Current Disposition |
|---|---|
| Cashier authentication error | Corrected and verified within CR-002 scope |
| Developer login error (TC-012) | Pre-existing failure remains unresolved |
| Database deletion integrity | Previously recorded baseline failure; final verification required |
| Browser compatibility | Full verification remains pending |
| Confidentiality and access control | Full verification remains pending |
| Design document approval | Working SDD v0.4 remains draft |
| Final integrated regression | Pending |

The developer login failure must remain visible in the release documentation and must not be treated as resolved by the cashier authentication correction.

Existing unresolved defects require documented review and disposition before release approval.

## 11. Pipeline Automation and Configuration Verification

### 11.1 Automated Workflow

The project uses GitHub Actions to support automated configuration verification.

Workflow file:

`.github/workflows/ci.yml`

The automated workflow includes PHP syntax verification and database script verification.

The workflow is executed on configured repository events, including pull requests.

The workflow was updated during CR-001 and CR-002 to support the relevant verification activities.

### 11.2 Pipeline Execution Evidence

| Verification Activity | Tested Revision | Result | Execution Evidence |
|---|---|---|---|
| CR-001 Implementation | fe66e61 | Both CI jobs passed | [Run 50277216570](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50277216570) |
| CR-001 QA Integration | f7ea074 | Both CI jobs passed | [Run 50279205779](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50279205779) |
| CR-002 Implementation | 79de951 | Both CI jobs passed | [Run 50314063395](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50314063395) |
| CR-002 QA Integration | 9d01c35 | CI passed | [Run 50317264506](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50317264506) |
| CR-004 Implementation | d277e08 | Both CI jobs passed | [Run 50339747561](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50339747561) |
| Final Release Candidate | Pending | Pending | To be recorded |

The pipeline execution records provide automated verification evidence for the implemented changes.

Passing automated checks does not replace functional QA verification, security review or final release approval.

### 11.3 Configuration Library Control

| Library | Branch | Purpose |
|---|---|---|
| Dynamic Library | Feature, hotfix, simulation and documentation branches | Development and isolated changes |
| Controlled Library | develop | Integration, review and verification |
| Static Library | main | Approved product baselines and releases |

Changes are integrated through pull requests and reviewed before release.

The configuration audit reported that `main` was protected but `develop` protection was not confirmed as enforced.

The Configuration Manager must verify the current branch protection settings and retain evidence of required reviews and automated checks.

### 11.4 Merge Conflict Resolution

A design integration conflict was recorded during the reconciliation of cashier authentication design and recovered design diagrams.

| Item | Details |
|---|---|
| Related Pull Requests | #34 and #35 |
| Conflict Resolution Commit | 81f56f4 |
| Affected Document | docs/design/SDD.md |
| Integration Merge | 444a22f |
| Recorded Resolution | Combined cashier authentication design with recovered design diagrams |

The commit history records the SDD revision conflict resolution.

The actual conflict details, resolution evidence and relationship to the approved CR workflow must be reviewed before using this record as the final assignment merge conflict evidence.

## 12. Configuration Audit and Reconciliation

The configuration audit identified several differences between the original design baseline and the working configuration.

| Audit Finding | Corrective Action | Current Status |
|---|---|---|
| Missing component and deployment diagrams | Recovered through PR #35 | Integrated; review pending |
| Use case diagram omitted PDF export | Updated use case diagram | Integrated; review pending |
| Missing class, activity and sequence assets | Recovered related design files | Integrated; render verification pending |
| Cashier authentication design required updating | Updated through PR #34 and PR #35 | Integrated |
| CI Register required CR reconciliation | Prepared CI Register v0.7 | Pending review |
| CSA required updated CR statistics | Prepared CSA Report v0.2 | Pending review |
| RTM required CR-002 and CR-004 evidence | Update working RTM | Pending completion |
| CR-001 decision record required reconciliation | Record dated decision and authoritative references | Pending completion |
| Controlled Library protection | Verify develop branch protection settings | Pending confirmation |
| Formal CR closure | Obtain and record PM confirmation | Pending |
| Final release approval | Complete final verification and release review | Pending |

The original baseline tags are preserved. Recovered design assets belong to the working configuration and must not be represented as part of the original design baseline.

The additional ERD SVG does not represent a database data-model change.

Reference: [Configuration Audit](../scm/CR-001-configuration-audit.md).

## 13. Release Status

### 13.1 Release Scope

| CR ID | Planned Inclusion in v1.1.0 |
|---|---|
| CR-001 | Included in release candidate scope |
| CR-002 | Included in release candidate scope |
| CR-003 | Excluded - Deferred |
| CR-004 | Included in release candidate scope |

The planned release scope includes the three approved and implemented changes.

The final release remains subject to verification and PM authorization.

### 13.2 Release Readiness

| Release Requirement | Status |
|---|---|
| Original Requirement Baseline | Tagged |
| Original Design Baseline | Tagged |
| Original Product Baseline | Tagged |
| CR-001 Implementation | Completed |
| CR-001 Controlled QA | Completed |
| CR-002 Implementation | Completed |
| CR-002 Controlled QA | Executed; pre-existing failure recorded |
| CR-003 Deferral Decision | Recorded |
| CR-004 Implementation | Completed |
| CR-004 Controlled QA | Completed |
| CR-004 Performance Target | Proposed target achieved |
| Design Reconciliation | Integrated; review pending |
| CI Register v0.7 | Updated; pending review |
| CSA Report v0.2 | Updated; pending review |
| Requirements Traceability Update | In Progress |
| CR Decision Reconciliation | Pending |
| Formal CR Closure | Pending confirmation |
| Outstanding Defect Disposition | Pending |
| Final Regression Testing | Pending |
| Final Pipeline Verification | Pending |
| Release Notes v1.1.0 | Pending |
| Final Release Approval | Pending |
| Release Tag v1.1.0 | Pending |

Release v1.1.0 shall be established after the approved release scope has been implemented, verified and authorized.

The final release commit, Git tag, release date and approval records shall be added after the release is established.

## 14. Conclusion

The original requirement, design and product baseline tags have been established and retained.

All three approved Change Requests have been implemented and integrated into the Controlled Library.

CR-001 introduced selected order PDF export and recorded eight successful QA cases.

CR-002 corrected cashier authentication and recorded five successful QA cases with one pre-existing developer login failure.

CR-003 was formally deferred due to its high cost, complexity, security risks and schedule constraints.

CR-004 optimized order tracking and achieved a 25.5% reduction in median response time for the tested 10,000-order dataset.

The current CI Register contains 19 configuration items, consisting of seven unchanged baseline items, eleven changed items and one new item.

The Configuration Manager shall maintain the CI Register, Requirements Traceability Matrix, change records and CSA Report until final verification and release approval are completed.

## 15. Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | 18 December 2026 | CM | Initial CSA Report covering all four CRs, CCB decisions, baseline status and CR-001 verification |
| 0.2 | 19 December 2026 | CM | Updated all CI records, CR-002 and CR-004 implementation and QA results, CR statistics, pipeline evidence, configuration audit and release readiness |

## 16. References

- [CI Register](../ci-register.md)
- [Software Requirements Specification](../requirements/srs.md)
- [Software Design Description](../design/SDD.md)
- [Requirements Traceability Matrix](../requirements/traceability-matrix.md)
- [Change Control Policy](../policies/change-control-policy.md)
- [Configuration Audit](../scm/CR-001-configuration-audit.md)
- [Regression Log](../qa/Regression_Log.md)
- [Original Product Baseline Test Results](../qa/Test_Results_v1.0.0.md)
- [CR-001 Controlled QA](../qa/CR-001-controlled-qa.md)
- [CR-002 Controlled QA](../qa/CR-002-controlled-qa.md)
- [CR-004 Controlled QA](../qa/CR-004-controlled-qa.md)
- [CR-004 Benchmark](../scm/CR-004-benchmark.md)
- [Test Cases](../../tests/Test_Cases.md)
- [GitHub Actions Workflow](../../.github/workflows/ci.yml)
- [GitHub Issues](https://github.com/KaHood-SCM/KaHood-SCM/issues)
- [GitHub Pull Requests](https://github.com/KaHood-SCM/KaHood-SCM/pulls)
- [GitHub Actions](https://github.com/KaHood-SCM/KaHood-SCM/actions)
- [GitHub Repository](https://github.com/KaHood-SCM/KaHood-SCM)
- DEQ3093 Software Configuration Management Group Assignment

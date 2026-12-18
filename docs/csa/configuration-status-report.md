# Configuration Status Accounting (CSA) Report

## KaHood Tracker System

| Document Information | Details |
|---|---|
| Project | KaHood-SCM |
| Document | Configuration Status Accounting Report |
| Version | 0.1 |
| Prepared By | Nur Izatul Wadiah Binti Tamin |
| Role | Configuration Manager (CM) |
| Date | 18 December 2026 |
| Target Release | v1.1.0 |
| Status | In Progress |

## 1. Introduction

This report records the status of configuration items, baselines, change requests, implementation activities and software verification for the KaHood Tracker System.

The purpose of this report is to maintain traceability, monitor approved changes and ensure that configuration records remain consistent throughout the project lifecycle.

## 2. Baseline Status

| Baseline | Git Tag | Commit SHA | Status |
|---|---|---|---|
| Requirement Baseline | v1.0.0-req | 49a0571 | Tagged |
| Design Baseline | v1.0.0-des | 3ff7bb3 | Tagged |
| Product Baseline | v1.0.0-prod | 76b0739 | Tagged |
| Updated Product Release | v1.1.0 | - | Pending |

The Requirement Baseline contains SRS v0.3, while the Design Baseline contains SDD v0.1.

Formal baseline approval records require verification because the tagged documents retain their original draft or pending approval labels.

The original baseline tags shall remain unchanged to preserve configuration history.

## 3. Configuration Item Status

| CI Status | Total |
|---|---:|
| Baselined | 11 |
| Changed | 7 |
| New | 1 |
| Total | 19 |

These counts are based on the proposed CI Register v0.5 following CR-001 integration and are subject to formal baseline verification.

Reference: [CI Register](../ci-register.md).

### 3.1 Requirements Traceability Matrix

The complete Requirements Traceability Matrix records
43 requirement IDs, including 40 active requirements,
one withdrawn requirement and two deferred requirements.

All active requirements are mapped to planned test cases.

Reference:
[Complete Requirements Traceability Matrix](../requirements/traceability-matrix.md).

## 4. Change Request Status

| CR ID | GitHub Issue | Description | CCB Decision | Current Status |
|---|---|---|---|---|
| CR-001 | #23 | PDF Order Report Export | Approved | Implemented and QA verified |
| CR-002 | #24 | Cashier Authentication Fix | Approved with Conditions | Implementation pending verification |
| CR-003 | #25 | Online Payment Gateway | Deferred | Excluded from v1.1.0 |
| CR-004 | #26 | Order Tracking Query Optimization | Approved with Conditions | Profiling and implementation pending verification |

### 4.1 Assignment CR Mapping

| Tracker CR ID | Assignment Reference |
|---|---|
| CR-001 | Part B CR-002 — New Requirement |
| CR-002 | Part B CR-001 — Critical Defect |
| CR-003 | Online Payment Gateway Enhancement |
| CR-004 | Part B CR-003 — Performance Issue |

The tracker CR numbering is retained throughout the configuration records to avoid confusion with GitHub issue references.

### 4.2 CCB Voting Summary

| CCB Member | Role | CR-002 | CR-003 | CR-004 |
|---|---|---|---|---|
| Nur Izatul Wadiah | Configuration Manager | Approve | Defer | Approve |
| Naufal | Lead Developer / Architect | Abstain | Defer | Approve |
| Aliff | QA Lead | Approve | Defer | Approve |
| Ain | Project Manager | Authorized to proceed | Confirmed deferral | Authorized to proceed |

The Lead Developer abstained from CR-002 voting due to a conflict of interest as the requester and proposed implementer.

CR-002 and CR-004 decisions are recorded as conditional approvals based on member votes and PM authorization.

CR-003 was formally deferred by the Project Manager following unanimous deferral votes.

### 4.3 Change Request Summary Statistics

| Category | Total |
|---|---:|
| Total Change Requests | 4 |
| Approved (including conditional approvals) | 3 |
| Deferred | 1 |
| Rejected | 0 |
| Confirmed Implemented | 1 |
| Confirmed QA Verified | 1 |
| Approved CRs Awaiting Implementation Evidence | 2 |
| Confirmed Closed | Pending verification |

## 5. Impact Analysis Summary

| CR ID | Cost | Schedule | Technical Risk | Functionality Impact |
|---|---|---|---|---|
| CR-001 | Refer to impact analysis | Refer to impact analysis | Refer to impact analysis | New PDF export functionality |
| CR-002 | Low | Medium | High | High |
| CR-003 | High | High | High | High |
| CR-004 | Low | Medium | Medium | Low |

### 5.1 Estimated Effort

| CR ID | Estimated Effort | Estimated Duration |
|---|---|---|
| CR-001 | Refer to impact analysis | Refer to impact analysis |
| CR-002 | 6 person-hours | 1 working day |
| CR-003 | Subject to provider evaluation | 5–10 or more working days |
| CR-004 | 6–8 person-hours | 1 working day |

These estimates represent planning assessments rather than actual implementation costs or durations.

## 6. CR-001 — PDF Order Report Export

### 6.1 Change Description

Introduce PDF export functionality that allows authorized cashiers to download reports for selected orders.

The feature uses Dompdf 3.1.6 and preserves store-level access control without requiring database schema changes.

### 6.2 Affected Configuration Items

| CI ID | Configuration Item | Status |
|---|---|---|
| KH-REQ-001 | SRS | Changed |
| KH-DES-004 | SDD | Changed |
| KH-SRC-003 | Order Management and Reports | Changed |
| KH-CFG-002 | GitHub Actions Workflow | Changed |
| KH-CFG-003 | PHP Dependencies | New |
| KH-TST-001 | Test Cases | Changed |
| KH-TST-002 | Test Results | Changed |
| KH-TST-003 | Regression Log | Changed |

### 6.3 Implementation Record

| Item | Details |
|---|---|
| GitHub Issue | #23 |
| CCB Decision | Approved |
| Requirement | FR-027 |
| Design Reference | SDD Section 4.4 |
| Implementation PR | #29 |
| Implementation Commit | 4ea19bb |
| Implementation Merge | fe66e61 |
| QA Integration PR | #30 |
| QA Commit | 8db0792 |
| QA Integration Merge | f7ea074 |
| Target Branch | develop |
| Target Release | v1.1.0 |
| Implementation Status | Completed |
| QA Status | Passed |
| Closure Status | Pending PM confirmation |

### 6.4 Verification Results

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

### 6.5 Evidence

- [Change Request Issue #23](https://github.com/KaHood-SCM/KaHood-SCM/issues/23)
- [CR-001 Impact Analysis](../scm/impact/CR-001%20Impact%20Analysis.md)
- [Controlled QA Report](../qa/CR-001-controlled-qa.md)
- [Developer Checks](../qa/CR-001-developer-checks.md)
- [Regression Log](../qa/Regression_Log.md)
- [Implementation PR #29](https://github.com/KaHood-SCM/KaHood-SCM/pull/29)
- [QA Integration PR #30](https://github.com/KaHood-SCM/KaHood-SCM/pull/30)
- evidence/qa/fe66e61e/all.pdf
- evidence/qa/fe66e61e/filtered.pdf
- evidence/qa/fe66e61e/checks.log

## 7. CR-002 — Cashier Authentication Fix

### 7.1 Change Description

Investigate and simulate a critical authentication defect where valid cashier credentials are rejected.

The proposed correction must restore valid cashier access while maintaining password validation, session security and store-level authorization.

The password rejection scenario is an assignment simulation and has not been confirmed as an actual defect in the original product baseline.

### 7.2 Potentially Affected Configuration Items

| CI ID | Configuration Item | Expected Impact |
|---|---|---|
| KH-REQ-001 | SRS | Verify existing authentication requirements |
| KH-DES-004 | SDD | Review authentication design |
| KH-SRC-002 | Store Administrator Authentication | Investigate and correct authentication behavior |
| KH-TST-001 | Test Cases | Add authentication test scenarios |
| KH-TST-002 | Test Results | Record before and after evidence |
| KH-TST-003 | Regression Log | Record regression results |

### 7.3 Decision and Implementation Record

| Item | Details |
|---|---|
| GitHub Issue | #24 |
| Priority | Critical |
| Risk | High |
| CCB Decision | Approved with Conditions |
| Decision Date | 18 December 2026 |
| Configuration Manager | Approve |
| Lead Developer / Architect | Abstain — Conflict of Interest |
| QA Lead | Approve |
| Project Manager | Authorized to proceed |
| Product Baseline | v1.0.0-prod |
| Baseline Commit | 76b0739 |
| Proposed Branch | hotfix/cr-002-cashier-login |
| Implementation PR | Pending |
| Implementation Commit | Pending |
| QA Status | Pending |
| Target Release | v1.1.0 |
| Closure Status | Pending |

### 7.4 Approval Conditions

- Preserve existing password validation and access controls.
- Ensure valid credentials are accepted and invalid credentials are rejected.
- Verify correct store access and secure session management.
- Keep the simulated defect isolated from protected branches.
- Record separate baseline, simulated failure and corrected revision evidence.
- Require independent security review and passing GitHub Actions checks.
- Complete authentication and regression testing.

### 7.5 Verification Status

| Test Case | Description | Result |
|---|---|---|
| TC-001 | Valid cashier login and store access | Pending |
| TC-011 | Invalid credential rejection | Pending |
| TC-002 | Logout and session termination | Pending |
| TC-012 | Developer authentication regression | Pending |
| TC-019 | Developer logout regression | Pending |
| TC-NFR-001 | Security verification | Pending |

### 7.6 Evidence

- [CR-002 Impact Analysis](../scm/impact/CR-002%20Impact%20Analysis.md)
- [CCB Review — Issue #24](https://github.com/KaHood-SCM/KaHood-SCM/issues/24)
- [CM Approval](https://github.com/KaHood-SCM/KaHood-SCM/issues/24#issuecomment-7835600449)
- [Lead Developer Abstention](https://github.com/KaHood-SCM/KaHood-SCM/issues/24#issuecomment-7836284178)
- [QA Approval](https://github.com/KaHood-SCM/KaHood-SCM/issues/24#issuecomment-7836303671)
- [PM Authorization](https://github.com/KaHood-SCM/KaHood-SCM/issues/24#issuecomment-7836372685)

## 8. CR-003 — Online Payment Gateway Integration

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

These items are potentially affected only. No CI modifications have been identified for CR-003.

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
- Estimated duration of 5–10 working days or more.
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

### 8.6 Evidence

- [CR-003 Impact Analysis](../scm/impact/CR-003%20Impact%20Analysis.md)
- [CCB Review — Issue #25](https://github.com/KaHood-SCM/KaHood-SCM/issues/25)
- [CM Vote](https://github.com/KaHood-SCM/KaHood-SCM/issues/25#issuecomment-7835826265)
- [Lead Developer Vote](https://github.com/KaHood-SCM/KaHood-SCM/issues/25#issuecomment-7836397434)
- [QA Lead Vote](https://github.com/KaHood-SCM/KaHood-SCM/issues/25#issuecomment-7836435841)
- [PM Deferral Confirmation](https://github.com/KaHood-SCM/KaHood-SCM/issues/25#issuecomment-7836444369)

## 9. CR-004 — Order Tracking Query Optimization

### 9.1 Change Description

Investigate and optimize order tracking queries to improve performance when processing large datasets while preserving existing functionality and data integrity.

The proposed investigation focuses on the storeID and orderID lookup in public/tracking.php.

### 9.2 Potentially Affected Configuration Items

| CI ID | Configuration Item | Expected Impact |
|---|---|---|
| KH-SRC-004 | Order Tracking, Cancellation and Feedback | Optimize tracking queries |
| KH-DB-001 | Database Schema | Review indexes and query execution plans |
| KH-TST-001 | Test Cases | Add performance benchmark scenarios |
| KH-TST-002 | Test Results | Record before and after performance results |

KH-TST-003 and related design documents shall be updated if required by the actual implementation.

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
| Approval Route | Subject to risk confirmation |
| Proposed Branch | feature/cr-004-order-tracking-optimization |
| Implementation PR | Pending |
| Implementation Commit | Pending |
| QA Status | Pending |
| Target Release | v1.1.0 |
| Closure Status | Pending |

### 9.4 Approval Conditions

- Confirm the frozen product baseline commit.
- Reproduce and measure the performance bottleneck before optimization.
- Use identical synthetic datasets and testing conditions.
- Conduct at least 10 warm runs per dataset for each revision.
- Compare query execution plans and median response times.
- Verify identical order results, statuses and store isolation.
- Perform regression testing for tracking, cancellation and feedback.
- Verify insert and update performance if an index is introduced.
- Record passing GitHub Actions checks and independent review.
- Use PM fast-track approval only if the change is confirmed as localized, reversible and low-risk.
- Escalate structural database changes, migrations or access-control changes to the CCB before implementation.

If profiling shows no measurable benefit, report the findings instead of merging an unnecessary change.

### 9.5 Performance Verification

| Dataset | Baseline Median (ms) | Optimized Median (ms) | Improvement | Result |
|---|---|---|---|---|
| 1,000 orders | Pending | Pending | Pending | Pending |
| 10,000 orders | Pending | Pending | Pending | Pending |

Improvement (%) = (Baseline Median − Optimized Median) / Baseline Median × 100.

The proposed performance target is at least 20% reduction in median response time for the larger dataset, subject to confirmation after profiling.

No performance improvement shall be claimed until actual benchmark results are available.

### 9.6 Evidence

- [CR-004 Impact Analysis](../scm/impact/CR-004%20Impact%20Analysis.md)
- [CCB Review — Issue #26](https://github.com/KaHood-SCM/KaHood-SCM/issues/26)
- [CM Approval](https://github.com/KaHood-SCM/KaHood-SCM/issues/26#issuecomment-7835971070)
- [Lead Developer Approval](https://github.com/KaHood-SCM/KaHood-SCM/issues/26#issuecomment-7836498239)
- [QA Approval](https://github.com/KaHood-SCM/KaHood-SCM/issues/26#issuecomment-7836501106)
- [PM Authorization](https://github.com/KaHood-SCM/KaHood-SCM/issues/26#issuecomment-7836580291)

## 10. Overall Verification Status

| CR ID | CCB Decision | Implementation | QA Verification | Closure |
|---|---|---|---|---|
| CR-001 | Approved | Completed | 8/8 Passed | Pending PM confirmation |
| CR-002 | Approved with Conditions | Pending verification | Pending | Pending |
| CR-003 | Deferred | Not Applicable | Not Applicable | Deferral recorded |
| CR-004 | Approved with Conditions | Pending verification | Pending | Pending |

### 10.1 Known Issue

An authentication-related error at public/admin/login_act.php:35 was observed again during CR-001 testing. Cashier sessions reached the order tracker.

This issue is outside the CR-001 QA verdict and requires separate authentication verification.

## 11. Release Status

### 11.1 Release Scope

| CR ID | Planned Inclusion in v1.1.0 |
|---|---|
| CR-001 | Included |
| CR-002 | Planned, subject to implementation and QA |
| CR-003 | Excluded — Deferred |
| CR-004 | Planned, subject to profiling, implementation and QA |

### 11.2 Release Readiness

| Release Requirement | Status |
|---|---|
| Original Product Baseline | Tagged |
| CR-001 Implementation and QA | Completed |
| CR-002 Implementation and QA | Pending verification |
| CR-003 Deferral Decision | Recorded |
| CR-004 Implementation and QA | Pending verification |
| Final Regression Testing | Pending |
| Final CI Register Update | In Progress |
| Final CSA Report | In Progress |
| Requirements Traceability Update | In Progress |
| Release Notes v1.1.0 | Pending |
| Final Release Approval | Pending |
| Release Tag v1.1.0 | Pending |

Release v1.1.0 shall be established after the approved release scope has been implemented, verified and authorized.

## 12. Conclusion

The original requirement, design and product baseline tags have been established.

CR-001 has been implemented and successfully verified in the Controlled Library.

CR-002 and CR-004 have received conditional approval and require implementation and verification evidence.

CR-003 has been formally deferred due to its high cost, complexity, security risks and schedule constraints.

The Configuration Manager shall maintain the CI Register, traceability records and CSA Report until the final release is approved.

## 13. Revision History

| Version | Date | Author | Description |
|---|---|---|---|
| 0.1 | 18 December 2026 | CM | Initial CSA Report covering all four CRs, CCB decisions, baseline status and CR-001 verification |

## 14. References

- [CI Register](../ci-register.md)
- [Software Requirements Specification](../requirements/srs.md)
- [Software Design Description](../design/SDD.md)
- [Change Control Policy](../policies/change-control-policy.md)
- [Regression Log](../qa/Regression_Log.md)
- [GitHub Repository](https://github.com/KaHood-SCM/KaHood-SCM)
- DEQ3093 Software Configuration Management Group Assignment

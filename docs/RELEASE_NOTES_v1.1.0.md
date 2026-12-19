# KaHood Tracker v1.1.0 — Controlled Change Release

**Release Tag:** `v1.1.0`
**Previous Baseline:** `v1.0.0-prod` (`76b0739`)
**Prepared Date:** 19 December 2026
**Publication Date:** 20 December 2026 (MYT)
**Post-release Update:** 20 December 2026
**Release Type:** Feature Enhancement, Defect Correction and Performance Improvement
**Status:** Released — Academic Demonstration Only
**Prepared by:** Configuration Manager

## 1. Release Overview

KaHood Tracker v1.1.0 introduces approved changes following the establishment of the initial Product Baseline.

This release includes a new PDF order report export feature, cashier authentication improvements and order tracking optimization.

All implemented changes were managed through the Configuration Change Control Process, including impact analysis, CCB review, implementation, QA verification, configuration documentation updates and CR closure.

Final integrated regression testing has been completed. On 19 December 2026, the Project Manager accepted the two pre-existing defects with restrictions for the SCM academic demonstration. Final release approval was granted through Issue #41 on 19 December 2026; promotion and publication have been completed.

## 2. Change Request Summary

| CR ID | Change Description | Change Type | Decision | Release Status |
|---|---|---|---|---|
| CR-001 | PDF Order Report Export | New Feature | Approved with Conditions | Implemented, Verified and Closed |
| CR-002 | Cashier Authentication Correction | Critical Defect | Approved with Conditions | Implemented, Verified and Closed |
| CR-003 | Online Payment Gateway | Major Enhancement | Deferred | Closed without implementation; excluded from v1.1.0 |
| CR-004 | Order Tracking Optimization | Performance Improvement | Approved with Conditions | Implemented, Verified and Closed |

All four Change Request issues have been closed.

CR-003 retains its deferred decision despite the closure of its GitHub issue.

Change Request closure does not constitute final release approval.

## 3. New Features and Improvements

### 3.1 CR-001 — PDF Order Report Export

- Added PDF export functionality for selected orders.
- Supports exporting filtered and selected order records.
- Includes order details, quantities, statuses and subtotals.
- Introduced Dompdf 3.1.6 as a controlled PHP dependency.
- Includes authorization and store-level access checks.

**Affected Requirement:** FR-027
**Implementation PR:** #29
**Controlled QA PR:** #30
**CR Status:** Closed

### 3.2 CR-002 — Cashier Authentication Correction

- Improved cashier credential validation.
- Verified successful login using valid cashier credentials.
- Verified rejection of invalid credentials.
- Improved store session isolation and authentication behavior.
- Verified cashier logout and protected-page access.
- Removed the observed cashier login handler error within the tested scope.

The valid credential rejection scenario was reproduced in an isolated simulated faulty revision. It was not a confirmed password rejection defect in the original Product Baseline.

**Affected Requirements:** FR-001, FR-002, FR-011 and NFR-001
**Implementation PR:** #32
**Controlled QA PR:** #33
**Design Update PR:** #34
**CR Status:** Closed

### 3.3 CR-004 — Order Tracking Optimization

- Removed a redundant database query from the order tracking module.
- Reduced database reads from three to two, including the store query.
- Improved tracking response times for large datasets.
- Preserved tested tracking, cancellation and feedback behavior.
- No database schema changes or additional indexes were required.

**Affected Requirements:** FR-006, FR-007, FR-020 and NFR-002
**Implementation PR:** #36
**Controlled QA PR:** #37
**CR Status:** Closed

## 4. Performance Improvements

Controlled QA compared the frozen Product Baseline with the optimized implementation.

| Dataset | Baseline Median (ms) | Optimized Median (ms) | Improvement |
|---|---:|---:|---:|
| 1,000 orders | 1.1585 | 1.0915 | 5.8% |
| 10,000 orders | 3.7175 | 2.7705 | 25.5% |

The proposed performance target of at least 20% improvement for the large dataset was achieved.

**Baseline Revision:** `76b0739`
**Optimized Revision:** `d277e08`

These measurements represent controlled local testing conditions and are not a guarantee of production performance.

The performance figures in the table above are based on the [CR-004 Controlled QA Report](qa/CR-004-controlled-qa.md).

The [CR-004 Developer Benchmark Report](scm/CR-004-benchmark.md) documents a separate comparison run, which recorded improvements of 21.6% and 25.1% for the 1,000-order and 10,000-order datasets respectively.

The final integrated regression also verified tracking performance within its tested scope. Its measurements are separate from the original CR-004 comparative benchmark.

## 5. Configuration Item Status

| CI Status | Total |
|---|---:|
| Unchanged | 7 |
| Changed | 11 |
| New | 1 |
| Total Configuration Items | 19 |

CI Register v0.9 records configuration changes, version references, affected requirements and implementation evidence.

The new configuration item introduced in this release is KH-CFG-003, covering the controlled PHP dependencies.

The original Requirement, Design and Product Baseline tags remain unchanged.

Refer to the [CI Register](ci-register.md) for the complete configuration item listing.

## 6. Testing and Verification

### 6.1 Change Request QA Results

| Change Request | Passed | Failed | Blocked |
|---|---:|---:|---:|
| CR-001 | 8 | 0 | 0 |
| CR-002 | 5 | 1 | 0 |
| CR-004 | 4 | 0 | 0 |
| Total | 17 | 1 | 0 |

The recorded failure in CR-002 is a pre-existing developer login handler issue outside the implemented cashier authentication correction.

The results represent separate controlled QA executions for the approved Change Requests.

They include repeated test cases and do not represent a complete integrated release regression test.

### 6.2 Final Integrated Regression

Final integrated regression testing was conducted on 19 December 2026 against the Controlled Library revision `0341589`.

The regression evidence was integrated through PR #39.

| Verification Item | Details |
|---|---|
| Target Release | v1.1.0 |
| Tested Revision | 0341589 |
| QA Evidence Commit | 03f372d |
| Regression PR | #39 |
| QA Integration Merge | 42d8e9a |
| Total Targeted Test Cases | 22 |
| Passed | 20 |
| Failed | 2 |
| Blocked | 0 |
| Pass Rate | 90.9% |

The implemented scope of CR-001, CR-002 and CR-004 passed the relevant integrated regression checks.

The two failed test cases are pre-existing baseline issues.

| Test Case | Description | Result |
|---|---|---|
| TC-012 | Developer authentication handler error | Fail - Pre-existing |
| TC-DR-005 | Orphan food and order records after populated store deletion | Fail - Pre-existing |

CR-003 remains excluded from the release implementation scope.

These results represent targeted integrated regression coverage and do not establish complete system verification.

The PM accepted the risks associated with both failures on 19 December 2026 for the academic demonstration only. Both test results remain failed; corrective implementation is deferred to a future release.

### 6.3 Continuous Integration

PHP lint and database script checks passed on the tested implementation merge revisions and integrated regression candidate.

| Verification Activity | Tested Revision | Result |
|---|---|---|
| CR-001 Implementation | fe66e61 | Passed |
| CR-002 Implementation | 79de951 | Passed |
| CR-004 Implementation | d277e08 | Passed |
| Final Integrated Regression Candidate | 0341589 | Passed |
| Final Release Promotion (PR #43) | Pre-merge checks | All four checks passed |

PR #43 recorded four successful checks (php-lint and db-scripts). The final main commit `6e6f75a` has identical tracked content to promoted develop revision `673dc1e`, as verified by an empty `git diff 673dc1e 6e6f75a --stat`. The workflow triggers on pull requests targeting develop or main and pushes to develop only; no separate post-merge main CI run is claimed.

Passing automated pipeline checks does not replace functional QA verification or final release approval.

### 6.4 QA Evidence

- [CR-001 Controlled QA Report](qa/CR-001-controlled-qa.md)
- [CR-002 Controlled QA Report](qa/CR-002-controlled-qa.md)
- [CR-004 Controlled QA Report](qa/CR-004-controlled-qa.md)
- [Final Integrated Regression Report](qa/Regression_v1.1.0.md)
- [Regression Log](qa/Regression_Log.md)
- [Test Cases](../tests/Test_Cases.md)
- [Final Regression PR #39](https://github.com/KaHood-SCM/KaHood-SCM/pull/39)
- [Candidate CI Run](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50432271597)
- [Regression PR CI Run](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50435869007)
- [Integrated Regression Evidence](../evidence/qa/0341589f/)

## 7. Known Issues and Limitations

The following issues and limitations remain outstanding:

1. TC-012: The pre-existing developer login handler error remains unresolved.
2. TC-DR-005: Deleting a populated store leaves related food and order records. This pre-existing data integrity failure remains unresolved.
3. Complete browser compatibility verification remains outside the targeted regression scope.
4. Full confidentiality and security compliance verification remains outstanding.
5. Testing environments differ from the reference technology stack specified in the SRS.
6. The working SDD v0.4 remains a draft pending final design acceptance.

Avoid permanent deletion of populated stores during demonstrations. Use a disposable database for destructive testing.

The two failed test cases remain documented in the CSA Report, RTM and final regression report.

### 7.1 PM Decision — Acceptance of Known Limitations

| Field | Details |
|---|---|
| Decision | Known limitations accepted with release restrictions |
| Authorized by | Nurain Mohamad Faizal |
| Role | Project Manager |
| Date | 19 December 2026 |
| Affected test cases | TC-012 and TC-DR-005 |
| Corrective implementation | Deferred to a future release |
| Authorized risk acceptance scope | SCM academic demonstration only |

The original failed test results shall remain unchanged. Permanent deletion of populated stores shall be avoided during demonstrations, and destructive testing shall use an isolated, disposable database. The QA Lead shall retain the corresponding regression evidence.

This decision does not classify either defect as resolved or authorize unrestricted production deployment. Separate final release approval was granted through Issue #41.

## 8. Deferred Changes

### CR-003 — Online Payment Gateway

The proposed Online Payment Gateway enhancement was deferred following CCB evaluation.

The enhancement requires further consideration of:

- Implementation cost and project schedule.
- Payment provider selection.
- Security and confidentiality requirements.
- Database and system integration.
- Payment transaction integrity.

CR-003 is excluded from v1.1.0.

GitHub Issue #25 has been closed without implementation while retaining its deferred CCB decision.

No requirement, source code, database or test case modifications were introduced for this change.

Any future implementation requires renewed impact analysis and formal approval.

**CCB Decision:** Deferred
**CR Lifecycle Status:** Closed without implementation
**Future Release:** To be determined, subject to approval

## 9. Installation and Dependency Notes

The application continues to use the existing PHP and MySQL-compatible database environment.

The PDF export feature introduces controlled Composer dependencies.

Install the required dependencies from the project root:

```bash
composer install
```

Use the committed `composer.lock` file to maintain consistent dependency versions.

Configure the local database connection using the provided example configuration file.

Do not commit database credentials or other sensitive configuration information.

No database schema migration is required specifically for the three implemented Change Requests.

## 10. Configuration Management Records

The following documents support configuration control and release traceability:

- [CI Register v0.9](ci-register.md)
- [Configuration Status Accounting Report v0.5 (post-release record)](csa/configuration-status-report.md)
- [Requirements Traceability Matrix v0.4](requirements/traceability-matrix.md)
- [Software Requirements Specification](requirements/srs.md)
- [Software Design Description](design/SDD.md)
- [CR-001 Configuration Audit](scm/CR-001-configuration-audit.md)
- [Final Integrated Regression Report](qa/Regression_v1.1.0.md)

All approved changes are linked to their respective GitHub issues, implementation pull requests and QA evidence.

The configuration records preserve historical baseline results while documenting the published release status.

## 11. Release Decision and Approval

| Field | Details |
|---|---|
| Release Version | v1.1.0 |
| Previous Product Baseline | v1.0.0-prod |
| Configuration Snapshot (PR #40) | 13af5c0 |
| PM Decision Documentation PR | #42 (673dc1e) |
| Integrated Regression Tested Revision | 0341589 |
| Approved Changes | CR-001, CR-002 and CR-004 |
| Deferred Changes | CR-003 |
| Change Request Closure | All four CR issues closed |
| Final Integrated Regression | Completed - 20 Passed, 2 Failed, 0 Blocked |
| Candidate CI Verification | Passed |
| Final Promotion CI Verification | Four pre-merge PR #43 checks passed |
| Outstanding Defect Disposition | Accepted with release restrictions on 19 December 2026; corrections deferred |
| Release Restrictions | Academic demonstration only; avoid permanent deletion of populated stores; isolated disposable database for destructive testing |
| Configuration Manager Review | Reconciliation and PM decision documentation merged through PR #40 and PR #42 |
| QA Lead Review | Integrated regression completed; separate final QA sign-off not independently confirmed |
| Project Manager Approval | APPROVED FOR RELEASE within documented limitations (19 December 2026, Issue #41) |
| Final Release PR | #43 |
| Final Release Commit | 6e6f75aa1a0b94a83ec6f727eb774799ee7d65e1 |
| Release Date | 20 December 2026 (MYT) |
| Release Tag | v1.1.0 (annotated; pushed and verified) |
| Release Status | Released - Academic Demonstration Only |
| Final Release Approval Issue | #41 - Closed |

On 19 December 2026, Nurain Mohamad Faizal (Project Manager) issued the decision **APPROVED FOR RELEASE** within the defined project scope and documented limitations. The Configuration Manager subsequently established the final release tag and published the GitHub Release. Subsequent modifications must follow the established configuration change control process.

### 11.1 Release Closure Evidence

- [Final Release Approval - Issue #41](https://github.com/KaHood-SCM/KaHood-SCM/issues/41)
- [PM Decision Documentation PR #42](https://github.com/KaHood-SCM/KaHood-SCM/pull/42)
- [Final Release PR #43](https://github.com/KaHood-SCM/KaHood-SCM/pull/43)
- [Final Release PR Checks](https://github.com/KaHood-SCM/KaHood-SCM/pull/43/checks)
- [Published GitHub Release v1.1.0](https://github.com/KaHood-SCM/KaHood-SCM/releases/tag/v1.1.0)

The PM acceptance of known limitations is recorded in Section 7.1. Both failed test results remain unchanged. CR-003 remains deferred and excluded from the published release.

This document is a post-release configuration record. The original tagged release retains the pre-publication documentation, including CSA Report v0.4. This update does not modify the release tag or its contents. The original Product Baseline remains preserved for historical comparison and configuration traceability.

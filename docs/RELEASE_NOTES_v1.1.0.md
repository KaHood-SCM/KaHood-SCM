
# KaHood Tracker v1.1.0 — Controlled Change Release

**Proposed Tag:** `v1.1.0`
**Previous Baseline:** `v1.0.0-prod` (`76b0739`)
**Prepared Date:** 19 December 2026
**Release Type:** Feature Enhancement, Defect Correction and Performance Improvement
**Status:** Release Candidate — Pending Final Review and Approval
**Prepared by:** Configuration Manager

## 1. Release Overview

KaHood Tracker v1.1.0 introduces approved changes following the establishment of the initial Product Baseline.

This release includes a new PDF order report export feature, cashier authentication improvements and order tracking optimization.

All implemented changes were managed through the Configuration Change Control Process, including impact analysis, CCB review, implementation, QA verification and configuration documentation updates.

## 2. Change Request Summary

| CR ID | Change Description | Change Type | Decision | Release Status |
|---|---|---|---|---|
| CR-001 | PDF Order Report Export | New Feature | Approved with Conditions | Implemented and QA Verified |
| CR-002 | Cashier Authentication Correction | Critical Defect | Approved with Conditions | Implemented and QA Verified within tested scope |
| CR-003 | Online Payment Gateway | Major Enhancement | Deferred | Excluded from v1.1.0 |
| CR-004 | Order Tracking Optimization | Performance Improvement | Approved with Conditions | Implemented and QA Verified |

Formal closure of the implemented Change Requests remains subject to Project Manager confirmation.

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

### 3.3 CR-004 — Order Tracking Optimization

- Removed a redundant database query from the order tracking module.
- Reduced database reads from three to two, including the store query.
- Improved tracking response times for large datasets.
- Preserved tested tracking, cancellation and feedback behavior.
- No database schema changes or additional indexes were required.

**Affected Requirements:** FR-006, FR-007, FR-020 and NFR-002
**Implementation PR:** #36
**Controlled QA PR:** #37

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

## 5. Configuration Item Status

| CI Status | Total |
|---|---:|
| Unchanged | 7 |
| Changed | 11 |
| New | 1 |
| Total Configuration Items | 19 |

The updated CI Register records configuration changes, version references, affected requirements and implementation evidence.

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

### 6.2 Continuous Integration

Required PHP lint and database script checks passed on the tested implementation merge revisions.

Final CI verification must be performed against the approved release candidate before establishing the v1.1.0 tag.

### 6.3 QA Evidence

- [CR-001 Controlled QA Report](qa/CR-001-controlled-qa.md)
- [CR-002 Controlled QA Report](qa/CR-002-controlled-qa.md)
- [CR-004 Controlled QA Report](qa/CR-004-controlled-qa.md)
- [Regression Log](qa/Regression_Log.md)
- [Test Cases](../tests/Test_Cases.md)

## 7. Known Issues and Limitations

The following issues and limitations remain outstanding:

1. The pre-existing developer login handler error remains unresolved.
2. The previously reported store deletion and data integrity issue has not been verified as resolved.
3. Complete browser compatibility verification remains outstanding.
4. Full confidentiality and security compliance verification remains outstanding.
5. Testing environments differ from the reference technology stack specified in the SRS.
6. Final integrated release regression verification remains pending.

Avoid permanent deletion of populated stores during demonstrations. Use a disposable database for destructive testing.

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

Any future implementation requires renewed impact analysis and formal approval.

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

- [CI Register](ci-register.md)
- [Configuration Status Accounting Report](csa/configuration-status-report.md)
- [Requirements Traceability Matrix](requirements/traceability-matrix.md)
- [Software Requirements Specification](requirements/srs.md)
- [Software Design Description](design/SDD.md)
- [CR-001 Configuration Audit](scm/CR-001-configuration-audit.md)

All approved changes are linked to their respective GitHub issues, implementation pull requests and QA evidence.

## 11. Release Decision and Approval

| Field | Details |
|---|---|
| Release Version | v1.1.0 |
| Previous Product Baseline | v1.0.0-prod |
| Reviewed Development Snapshot | a892ed0 |
| Approved Changes | CR-001, CR-002 and CR-004 |
| Deferred Changes | CR-003 |
| Final Integrated Regression | Pending |
| Final CI Verification | Pending |
| Configuration Manager Review | Pending final confirmation |
| QA Lead Review | Pending final release confirmation |
| Project Manager Approval | Pending |
| Final Release Commit | Pending |
| Release Date | Pending |
| Release Tag | Pending |
| Release Status | Release Candidate |

Before releasing v1.1.0, the team must:

- Review and approve the updated configuration management records.
- Complete final integrated regression verification.
- Review outstanding issues and obtain a documented release decision.
- Confirm formal closure of the implemented Change Requests.
- Verify that the final release candidate passes the required CI checks.
- Merge the approved release candidate into `main`.
- Create the `v1.1.0` tag on the approved release commit.
- Record the final release commit and approval evidence.

The original Product Baseline must remain preserved for historical comparison and configuration traceability.

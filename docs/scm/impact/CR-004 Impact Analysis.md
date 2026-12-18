# CR-004 — Impact Analysis: Optimize Order Tracking Queries for Large Datasets

## 1. Change Request Information

| Field | Details |
|---|---|
| Project | KaHood Tracker |
| Tracker CR ID | CR-004 |
| Assignment mapping | DEQ3093 Part B — CR-003 (Performance Issue / Environment Change) |
| Requester | Nur Izatul Wadiah Binti Tamin |
| Requester role | Configuration Manager (CM) |
| Submission date | 18 December 2026 |
| Change type | Performance / environment |
| Affected baseline | `v1.0.0-prod` (76b0739) |
| Proposed target release | `v1.1.0` |
| Priority | Medium |
| Assessment status | Approved — Implemented and QA Verified; Pending Formal Closure |
| GitHub issue | https://github.com/KaHood-SCM/KaHood-SCM/issues/26 |

## 2. Description and Justification

**Description:** Investigate the database queries used for order tracking and optimize inefficient queries when handling large datasets. Simulate increased order volume in an isolated test database and measure query and response times before and after the proposed optimization.

**Justification:** Maintain efficient order tracking, reduce database workload and preserve acceptable system responsiveness as the number of orders increases.

**Scope:** Review relevant query execution plans, filtering, joins and indexes. Implement only the changes shown to improve performance without compromising correctness or data integrity. The change does not introduce new user-facing functions. Cancellation, feedback and other functions sharing the tracking module or database require regression testing.

No actual performance bottleneck or measured improvement has been established at submission; both must be supported by benchmark evidence.


## 3. Affected Configuration Items

| CI ID and name | Previous version | Updated version / reference | Status |
|---|---|---|---|
| KH-SRC-004 — Tracking, Cancellation and Feedback | 1.0 | 1.1 | Changed |
| KH-DB-001 — Database Schema | 1.0 | 1.0 | Unchanged |
| KH-DES-004 — SDD | 0.3 | 0.4 working revision | Changed |
| KH-TST-001 — Test Plan and Test Cases | 0.3 | Updated tracking test script | Changed |
| KH-TST-002 — Test Results | Existing QA records | CR-004 QA results added | Changed |
| KH-TST-003 — Regression Log | Existing regression records | CR-004 regression results added | Changed |

The optimization was implemented in `public/tracking.php`.

No database schema changes, additional indexes or migrations were required.

Refer to the [CI Register](../../ci-register.md) for the current configuration versions and revision references.


## 4. Impact Analysis

| Dimension | Level | Estimate and justification |
|---|---|---|
| Cost | Low | Proposed effort: 6–8 person-hours for profiling and seed data preparation, query/index optimization, review, regression testing and evidence. Reuse the existing PHP/MySQL-compatible database environment, GitHub and SQL diagnostic tools. No new licence or infrastructure cost is anticipated. |
| Time / Schedule | Medium | Estimated 1 working day after approval. Complexity may increase if query redesign, schema migration or data repair is needed. Escalate scope changes before implementation. |
| Technical / Security Risk | Medium (potentially low after scoping) | Poorly designed indexes can increase write overhead; changed joins or filters can return incorrect orders or expose another store's data. Database migrations can affect existing records. Restrict the change to measured, reversible optimization, use sanitized seed data and validate queries using execution plans. |
| Functionality | Low | This is a non-functional performance improvement. Existing tracking results, store-level authorization, order statuses, cancellation and feedback behavior must remain unchanged. |

## 5. Risk Assessment and Mitigation

| Risk | Proposed rating | Mitigation |
|---|---|---|
| Incorrect or incomplete tracking results | Medium | Compare results before and after using the same seeded records and filters, including different stores and statuses. |
| Excessive index maintenance or slower writes | Medium | Compare execution plans and order insert/update performance; retain only justified indexes. |
| Data loss or integrity regression | High | Use a disposable database, back up test data and review reversible migration scripts; do not delete customer or historical order data. |
| Cross-store data exposure | High | Preserve existing authorization and store-based filtering; test separate authorized accounts. |
| Misleading performance measurements | Medium | Use identical datasets, environment, query parameters and repeat counts for both versions; distinguish cold and warm runs consistently. |

## 6. Performance Verification Plan

1. Confirm the frozen baseline SHA and document the database engine/version, PHP version and test environment.
2. Use a disposable database containing representative synthetic orders. Suggested dataset sizes: 1,000 and 10,000 orders; confirm feasibility with QA.
3. Measure the identified tracking operation on the unmodified baseline using identical query parameters and at least 10 repeated warm runs per dataset. Record the median response time and query execution plan (for example, EXPLAIN).
4. Apply the approved optimization on a separate branch and repeat the same measurements. Record the optimized SHA and any SQL/index changes.
5. Compare the median timings, execution plans and returned records. Check inserts and updates if an index is introduced.
6. Run functional and regression tests, including tracking, cancellation, feedback and store-level access, plus required GitHub Actions checks.


### Benchmark Results

| Dataset | Baseline median (ms) | Optimized median (ms) | Improvement (%) | Result |
|---|---:|---:|---:|---|
| 1,000 orders | 1.1585 | 1.0915 | 5.8% | Aggregate improvement |
| 10,000 orders | 3.7175 | 2.7705 | 25.5% | Proposed target achieved |

- Baseline revision: `76b0739`
- Optimized revision: `d277e08`
- Test environment: PHP 8.5.13 and MariaDB 13.1.2
- Database reads reduced from three to two, including the store query.
- No database schema or index changes were introduced.

The proposed target of at least 20% reduction in median response time for the 10,000-order dataset was achieved.

The results represent local controlled QA conditions and do not establish production performance.

Refer to the [CR-004 Controlled QA Report](../../qa/CR-004-controlled-qa.md) and [Benchmark Report](../CR-004-benchmark.md) for detailed evidence.


## 7. Proposed Acceptance Criteria

- Demonstrate a measurable performance improvement on the representative large dataset. A proposed target is at least 20% reduction in median response time, subject to CCB/PM agreement after initial profiling.
- Tracking results remain accurate and complete for the same inputs; existing authorization restrictions are preserved.
- No unacceptable regression in order insert/update or related tracking, cancellation and feedback functionality.
- Database changes, where required, are documented, reviewed and reversible.
- Required pipeline checks and regression tests pass.
- Benchmark environment, both revision SHAs and before/after evidence are recorded.

If profiling shows no significant bottleneck or improvement, report the findings and reconsider the need for implementation instead of inventing a successful benchmark.

## 8. Recommended Decision and Approval

**Proposed decision: Approve a limited optimization after profiling and risk confirmation.**

PM fast-track approval is suitable only if the impact analysis confirms a low-risk, localized and reversible change. A structural schema alteration, data migration, security-sensitive query change, or significant scope expansion requires formal CCB review. Escalate any such findings before implementation.

If approved, use a dedicated branch such as `feature/cr-004-order-tracking-optimization`, reference the actual CR issue in the pull request to `develop`, and obtain independent review and QA verification before inclusion in v1.1.0.


### Formal CCB Decision Record

| Decision record | Details |
|---|---|
| Actual decision | APPROVED WITH CONDITIONS |
| Approval authority | CCB review and PM authorization |
| Configuration Manager - Izatul | Approve |
| Lead Developer / Architect - Naufal | Approve with Conditions |
| QA Lead - Aliff | Approve with Conditions |
| Project Manager - Ain | Authorized implementation |
| Decision date | 18 December 2026 |
| Conditions / remarks | Measurable performance improvement, accurate tracking results, store isolation, preserved cancellation and feedback behavior, successful regression tests and CI checks |
| Implementation branch | feature/cr-004-order-tracking-optimization |
| Implementation PR | #36 |
| Implementation commit | 273097d |
| Implementation merge | d277e08 |
| Controlled QA PR | #37 |
| QA evidence commit | 24bf2c3 |
| QA integration merge | a892ed0 |
| Implementation status | Completed |
| QA verification | 4 Passed, 0 Failed, 0 Blocked |
| Performance improvement | 25.5% at 10,000 orders |
| Formal closure | Pending PM confirmation |
| Target release | v1.1.0 |

### Supporting Evidence

- [CCB Voting Record - Issue #26](https://github.com/KaHood-SCM/KaHood-SCM/issues/26)
- [PM Authorization](https://github.com/KaHood-SCM/KaHood-SCM/issues/26#issuecomment-7836580291)
- [Implementation PR #36](https://github.com/KaHood-SCM/KaHood-SCM/pull/36)
- [Controlled QA PR #37](https://github.com/KaHood-SCM/KaHood-SCM/pull/37)
- [CR-004 Controlled QA Report](../../qa/CR-004-controlled-qa.md)
- [Benchmark Report](../CR-004-benchmark.md)
- [Pipeline Evidence](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50339747561)
- [CI Register](../../ci-register.md)
- [CSA Report](../../csa/configuration-status-report.md)
- [Requirements Traceability Matrix](../../requirements/traceability-matrix.md)

The original impact ratings and effort estimates are retained as historical planning assessments.

CR-004 has been implemented and verified within the tested scope. Formal closure remains pending PM confirmation.

The original Product Baseline remains unchanged.

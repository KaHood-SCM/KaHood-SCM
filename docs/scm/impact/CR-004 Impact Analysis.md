# CR-004 — Impact Analysis: Optimize Order Tracking Queries for Large Datasets

## 1. Change Request Information

| Field | Details |
|---|---|
| Project | KaHood Tracker |
| Tracker CR ID | CR-004 |
| Assignment mapping | DEQ3093 Part B — CR-003 (Performance Issue / Environment Change) |
| Requester | Nur Izatul Wadiah Binti Tamin |
| Requester role | [Confirm role] |
| Submission date | 18 December 2026 |
| Change type | Performance / environment |
| Affected baseline | `v1.0.0-prod` (CM to confirm tag and commit SHA) |
| Proposed target release | `v1.1.0` |
| Priority | Medium |
| Assessment status | Draft — pending evaluation and decision |
| GitHub issue | https://github.com/KaHood-SCM/KaHood-SCM/issues/26 |

## 2. Description and Justification

**Description:** Investigate the database queries used for order tracking and optimize inefficient queries when handling large datasets. Simulate increased order volume in an isolated test database and measure query and response times before and after the proposed optimization.

**Justification:** Maintain efficient order tracking, reduce database workload and preserve acceptable system responsiveness as the number of orders increases.

**Scope:** Review relevant query execution plans, filtering, joins and indexes. Implement only the changes shown to improve performance without compromising correctness or data integrity. The change does not introduce new user-facing functions. Cancellation, feedback and other functions sharing the tracking module or database require regression testing.

No actual performance bottleneck or measured improvement has been established at submission; both must be supported by benchmark evidence.

## 3. Affected Configuration Items

| CI ID and name | Current version / revision | Expected impact | Responsible role |
|---|---|---|---|
| KH-SRC-004 — Tracking, Cancellation and Feedback | Confirm from CI Register | Review and optimize order tracking queries; preserve existing module behavior. | Lead Developer |
| KH-DB-001 — Database Schema | Confirm from CI Register | Review indexes and query execution plans; update controlled SQL scripts if a justified index or schema change is approved. | Lead Developer / CM |
| KH-TST-001 — Test Plan and Test Cases | Confirm against frozen baseline | Add performance benchmark and functional regression scenarios. | QA Lead |
| KH-TST-002 — Test Results | Confirm against frozen baseline | Record before/after results separately and preserve original baseline evidence. | QA Lead |

The listed CIs are potentially affected. Confirm versions against the frozen product baseline. Review whether KH-TST-003 (Regression Log) and relevant design or configuration documents require updates; do not designate them as modified unless actually changed.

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

### Benchmark Results (To Be Completed by QA)

| Dataset | Baseline median (ms) | Optimized median (ms) | Improvement (%) | Result |
|---|---:|---:|---:|---|
| 1,000 orders | Pending | Pending | Pending | Pending |
| 10,000 orders | Pending | Pending | Pending | Pending |

Improvement (%) = (baseline median − optimized median) / baseline median × 100.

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

| Decision record | Details |
|---|---|
| Actual decision | Pending |
| Approval authority | Pending risk assessment (PM or CCB) |
| Approver(s) / votes | [Record actual approval] |
| Decision date | [Insert date] |
| Conditions / remarks | [Record review comments] |
| Implementation PR | Pending |
| QA verification / closure | Pending |

> Draft estimates and performance targets are planning proposals, not measured results or approval evidence. Preserve the original product baseline tag.

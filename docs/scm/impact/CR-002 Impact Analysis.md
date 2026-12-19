# CR-002 — Impact Analysis: Valid Cashier Credentials Rejected at Login

## 1. Change Request Information

| Field | Details |
|---|---|
| Project | KaHood Tracker |
| Tracker CR ID | CR-002 |
| Assignment mapping | DEQ3093 Part B — CR-001 (Critical Defect) |
| Requester | Naufal (@isweartodomyhomework) |
| Requester role | Lead Developer and System / Security Architect |
| Submission date | 18 December 2026 |
| Change type | Critical defect |
| Affected baseline | `v1.0.0-prod` (76b0739) |
| Proposed target release | `v1.1.0` |
| Priority | Critical |
| Overall technical / security risk | High |
| Approval authority | Expedited formal CCB review |
| Assessment status | Approved with Conditions — Implemented, Verified and Closed |
| GitHub issue | https://github.com/KaHood-SCM/KaHood-SCM/issues/24|

**Traceability note:** The repository tracker uses CR-002 for this authentication scenario; the assignment labels this category CR-001. [Tracker issue #23](https://github.com/KaHood-SCM/KaHood-SCM/issues/23) uses tracker CR-001 for the PDF export requirement. Keep these two numbering conventions explicit in the CSA report.

## 2. Description and Justification

**Description:** Simulate a post-baseline authentication defect in which a cashier enters known-good credentials but cannot access the correct store dashboard. Diagnose the simulated rejection and demonstrate restoration of the existing authentication behavior while continuing to reject invalid credentials.

**Justification:** A cashier who cannot access the system cannot enter orders or manage the store queue. A workaround that bypasses credential validation could expose another store's information or allow unauthorized access. Preserving correct authentication is critical to secure and reliable order processing.


**Actual verification status:** The original Product Baseline allowed both tested cashier accounts to reach their correct store dashboards despite post-redirect server errors.

The valid credential rejection scenario was reproduced separately in the isolated simulated faulty revision `2329f77`.

Following CCB approval, the authentication correction was implemented and integrated through PR #32.

Controlled QA verification on revision `79de951` confirmed successful cashier authentication, invalid credential rejection, logout and sampled access-control behavior.

The existing developer login handler error remains a pre-existing failure outside the implemented CR-002 scope.


## 3. Affected Configuration Items

Versions below are drawn from the supplied snapshot and CI Register v0.3; the CM must confirm that they match the frozen product baseline before implementation.

| CI ID and name | Version / revision | Expected impact | Responsible role |
|---|---|---|---|
| KH-REQ-001 — SRS | v0.3 | Verify UR-004, FR-001, FR-002, FR-011 and NFR-001; the fix restores existing requirements rather than introducing a new feature. | PM |
| KH-DES-004 — SDD | v0.1 | Review §4.1 store login and access checks; revise only if the approved design changes. | Architect |
| KH-SRC-002 — Store administrator authentication | `76b0739` (CI version unassigned) | Investigate `public/admin/login_act.php` and session validation in `app/admin_core/validation.php`. | Lead Developer |
| KH-TST-001 — Test cases | v0.2 | Add a repeatable valid-password rejection case and negative authentication tests. | QA Lead |
| KH-TST-002 — Test results | v0.2 | Preserve pre-existing results and record separate simulated before/after evidence. | QA Lead |
| KH-TST-003 — Regression log | v0.2 | Record regression results on the controlled integration branch. | QA Lead |

No database or schema modification is anticipated. If diagnosis identifies a need for credential migration, database changes or changes outside the approved authentication scope, return to the CCB for further evaluation.

## 4. Impact Analysis

| Dimension | Level | Estimate and justification |
|---|---|---|
| Cost | Low | Six person-hours: 1 hour for reproduction, 2 hours for diagnosis and correction, 1 hour for independent peer/security review, and 2 hours for QA and evidence. Existing tools and seeded accounts can be reused; no new licence cost is expected. |
| Time / Schedule | Medium | Allow one working day after approval and baseline confirmation, subject to reviewer availability. A schema or credential migration would require reassessment and renewed CCB approval. |
| Technical / Security Risk | High | An incorrect correction could accept an invalid password, allow unauthorized dashboard access, establish a session for the wrong store or weaken logout. Test separate accounts and fresh sessions; require independent review and revert the proposed fix if access controls regress. |
| Functionality | High | Restores valid cashier access to the correct dashboard. Preserve invalid-login behavior, logout, role/store authorization and existing order operations. Developer login is a regression check only; no developer-login redesign is included. |

## 5. Risk Assessment and Mitigation

| Risk | Rating | Mitigation |
|---|---|---|
| Invalid credentials accepted | High | Preserve password validation; verify invalid and missing credentials are rejected without creating an authorized session. |
| Wrong-store access or session binding | High | Test distinct cashier accounts, direct dashboard access, fresh sessions and authorization checks. |
| Authentication regression after correction | High | Perform independent security review and rerun successful-login, failed-login, logout and developer-login regression cases. |
| Sensitive information exposed in logs | High | Sanitize test evidence; never include passwords, secret tokens or session identifiers. |
| Simulated defect mistaken for actual production defect | Medium | Label all simulation artifacts, record both revision SHAs and retain the unmodified product baseline. Do not merge a deliberately faulty revision into protected branches. |

## 6. Reproduction and Verification Plan

1. CM confirms the frozen `v1.0.0-prod` commit SHA. At submission, the tag was reported as not visible.
2. After approval, prepare an isolated test environment with seeded demo cashier accounts. Use fresh sessions and document relevant PHP/database versions.
3. Test the frozen build at `/admin/login.php`; confirm the known-good credentials reach the correct store dashboard. Retain the original baseline evidence.
4. Run the clearly identified simulated faulty revision or isolated test fixture with the same test data. Verify rejection through dashboard access and session outcome. Record the actual simulated failure and cause; do not treat post-redirect logging errors alone as proof of rejection.
5. Diagnose and demonstrate the correction in the authorized simulation workflow. Preserve password and store-level access checks. Record actual code changes and the corrected revision SHA.
6. QA repeats valid and invalid login tests, checks direct access to protected pages, verifies logout and store isolation, and performs developer-login and order-function regression checks.
7. Record both SHAs, redirect destinations, session outcomes, sanitized logs and GitHub Actions results. Keep all baseline QA records intact.

The deliberately faulty revision must remain isolated. Only independently reviewed, functional and approved changes may enter `develop` or the release. If investigation finds no genuine code correction necessary outside the simulation, document the simulation evidence honestly and agree the deliverable scope with the CCB; do not claim a real baseline defect was fixed.


### Verification Evidence

| Test scenario | Expected result | Actual result |
|---|---|---|
| Frozen baseline, valid cashier credentials | Correct store dashboard accessible | Observed: both dashboards reached; login handler threw after redirect. |
| Isolated simulated fault, same credentials | Dashboard inaccessible | Simulated failure reproduced on 2329f77 |
| Corrected revision, valid credentials | Correct store dashboard accessible | Pass |
| Invalid credentials | No authorized access | Pass |
| Separate cashier/store accounts | No cross-store access | Pass within tested scope |
| Logout and protected-page access after logout | Session terminated; protected access denied | Pass |
| Developer login regression | Existing behavior preserved | Fail - Pre-existing login handler error |
| Developer logout regression | Protected access denied after logout | Pass |
| Sampled role and access-control checks | Unauthorized access denied | Pass |
| Full order-function regression | Existing order operations preserved | Not separately reported in CR-002 controlled QA |

Controlled QA tested revision: `79de951`.

The recorded controlled QA result is 5 Passed, 1 Pre-existing Failure and 0 Blocked.

The scenario observations above include baseline and simulation evidence and are not additional independent test case counts.


## 7. Proposed Acceptance Criteria

- Known-good cashier credentials provide access to the correct store dashboard on the corrected revision.
- Invalid or missing credentials never grant authenticated access.
- Store-level authorization and session behavior remain correct, including logout.
- Developer-login and existing order-management behavior pass regression checks.
- Required automated checks and independent security/code review pass.
- Separate baseline, simulated failure and corrected-revision evidence is preserved in the QA results and regression log.


## 8. Recommended Decision and Approval

**Original proposed CCB decision: APPROVE following expedited review, subject to baseline confirmation and independent security evaluation.**

The scenario is critical because authentication controls access to store operations. Independent CCB review and QA verification are required due to the security implications and the requester's implementation responsibilities.

Following CCB review and PM authorization, CR-002 was approved with conditions and implemented on `hotfix/cr-002-cashier-login`.

### 8.1 Formal CCB Decision Record

| Decision record | Details |
|---|---|
| Actual CCB decision | APPROVED WITH CONDITIONS |
| Decision date | 18 December 2026 |
| Configuration Manager - Nur Izatul Wadiah | Approve |
| Lead Developer / Architect - Naufal | Abstain due to conflict of interest as requester and implementer |
| QA Lead - Aliff | Approve with Conditions |
| Project Manager - Ain | Authorized implementation |
| Approval conditions | Valid credentials accepted, invalid credentials rejected, store isolation maintained, independent security review, regression testing and successful CI checks |
| Frozen Product Baseline | 76b0739 |
| Isolated simulated faulty revision | 2329f77 |
| Actual implementation branch | hotfix/cr-002-cashier-login |
| Implementation PR | #32 |
| Implementation commit | 65faac9 |
| Developer test commit | ef5ee58 |
| Implementation merge | 79de951 |
| Controlled QA PR | #33 |
| QA evidence commit | 65aa53e |
| QA integration merge | 9d01c35 |
| Authentication Design PR | #34 |
| Authentication Design Commit | 6e44503 |
| Implementation status | Completed |
| QA verification | 5 Passed, 1 Pre-existing Failure, 0 Blocked |
| Target release | v1.1.0 |
| Formal closure | Closed — GitHub Issue #24 |

### 8.2 CCB Decision Evidence

- [Configuration Manager Approval](https://github.com/KaHood-SCM/KaHood-SCM/issues/24#issuecomment-7835600449)
- [Lead Developer Abstention](https://github.com/KaHood-SCM/KaHood-SCM/issues/24#issuecomment-7836284178)
- [QA Lead Conditional Approval](https://github.com/KaHood-SCM/KaHood-SCM/issues/24#issuecomment-7836303671)
- [Project Manager Authorization](https://github.com/KaHood-SCM/KaHood-SCM/issues/24#issuecomment-7836372685)

The original impact ratings and effort estimates remain historical planning assessments.

The deliberately faulty simulation revision was kept separate from the approved implementation.

The original Product Baseline remains unchanged.

## 9. Reference Records

- [Supplied repository snapshot](https://github.com/KaHood-SCM/KaHood-SCM/tree/76b0739026703d0bdf7e41efb7b74bcc3dfc5b4f)
- [CI Register v0.3](https://github.com/KaHood-SCM/KaHood-SCM/blob/76b0739/docs/ci-register.md)
- [Candidate QA results](https://github.com/KaHood-SCM/KaHood-SCM/blob/76b0739/docs/qa/Test_Results_v1.0.0.md)
- [PDF export tracker issue #23](https://github.com/KaHood-SCM/KaHood-SCM/issues/23)


## 10. Post-Implementation Configuration Reconciliation

### 10.1 Actual Affected Configuration Items

| CI ID | Configuration Item | Previous Version | Updated Version / Reference | Status |
|---|---|---|---|---|
| KH-DES-001 | System Architecture | SDD 0.1 | SDD 0.4 working revision | Changed through design reconciliation |
| KH-DES-004 | SDD | SDD 0.2 | SDD 0.3 authentication update; subsequently 0.4 | Changed |
| KH-SRC-002 | Store Administrator Authentication | 1.0 | 1.1 | Changed |
| KH-CFG-002 | GitHub Actions Workflow | 1.1 proposed after CR-001 | 1.2 proposed | Changed |
| KH-TST-001 | Test Cases | 0.3 | Updated authentication test cases and scripts | Changed |
| KH-TST-002 | Test Results | CR-001 QA records | CR-002 QA records added | Changed |
| KH-TST-003 | Regression Log | CR-001 regression records | CR-002 regression records added | Changed |

The current CI versions and proposed version assignments are maintained in CI Register v0.9.

KH-REQ-001 was reviewed against the existing authentication requirements. No new functional requirement was introduced by CR-002.

KH-DB-001 remains unchanged. No database schema modification or credential migration was introduced.

### 10.2 Implementation Outcome

- Valid cashier credentials provide access to the correct store dashboard.
- Invalid, uppercase, space-suffixed and empty passwords are rejected in the tested scenarios.
- A failed account-switch attempt removes access to the previous cashier dashboard.
- Cashier logout and protected-page access behavior were verified.
- Sampled guest and wrong-role access checks passed.
- The previously observed cashier login handler error was no longer present in the tested corrected revision.
- The authentication design was updated through SDD revision 0.3 and cashier login sequence diagram 03d.

### 10.3 Before and After Verification

| Revision | Configuration | Observed result |
|---|---|---|
| 76b0739 | Frozen Product Baseline | Both cashier accounts reached their correct dashboards despite post-redirect errors |
| 2329f77 | Isolated simulated faulty revision | Valid cashier credentials were rejected |
| 79de951 | Corrected Controlled Library revision | Valid cashier credentials accepted; invalid credentials rejected; no cashier login handler error observed |

The simulated rejection is not presented as a confirmed password rejection defect in the frozen Product Baseline.

### 10.4 Controlled QA Results

| Test Case | Description | Result |
|---|---|---|
| TC-001 | Valid cashier login | Pass |
| TC-002 | Cashier logout | Pass |
| TC-011 | Invalid cashier login | Pass |
| TC-012 | Developer login regression | Fail - Pre-existing |
| TC-019 | Developer logout regression | Pass |
| TC-NFR-001 | Sampled security and access-control checks | Pass |

| Result | Count |
|---|---:|
| Passed | 5 |
| Failed - Pre-existing | 1 |
| Blocked | 0 |
| Total | 6 |

Both GitHub Actions CI jobs passed for the tested implementation merge.

TC-012 remains a pre-existing developer login handler failure and must be tracked separately.

The sampled security verification does not establish complete system security or confidentiality compliance.

### 10.5 Requirements Traceability

| Requirement | Design Reference | Configuration Item | Verification |
|---|---|---|---|
| FR-001 | SDD 4.1, 6, sequence 03d | KH-SRC-002 | TC-001 - Pass |
| FR-002 | SDD 4.1, 6 | KH-SRC-002 | TC-002 - Pass |
| FR-011 | SDD 4.1, 6, sequence 03d | KH-SRC-002 | TC-011 - Pass |
| FR-012 | SDD 4.1, 6 | KH-SRC-006 | TC-012 - Pre-existing Failure |
| FR-019 | SDD 4.1, 6 | KH-SRC-006 | TC-019 - Pass |
| NFR-001 | SDD 4.1, 6 | KH-SRC-002, KH-SRC-006, KH-SRC-003 | TC-NFR-001 - Pass within sampled scope |

NFR-009 and NFR-010 remain deferred and are not automatically approved through CR-002.

### 10.6 Supporting Configuration Records

- [CI Register](../../ci-register.md)
- [Requirements Traceability Matrix](../../requirements/traceability-matrix.md)
- [Configuration Status Accounting Report](../../csa/configuration-status-report.md)
- [Software Design Description](../../design/SDD.md)
- [CR-002 Developer Checks](../../qa/CR-002-developer-checks.md)
- [CR-002 Controlled QA Report](../../qa/CR-002-controlled-qa.md)
- [Regression Log](../../qa/Regression_Log.md)
- [Authentication Test Script](../../../tests/functional/cashier_login.py)
- [Implementation PR #32](https://github.com/KaHood-SCM/KaHood-SCM/pull/32)
- [Controlled QA PR #33](https://github.com/KaHood-SCM/KaHood-SCM/pull/33)
- [Authentication Design PR #34](https://github.com/KaHood-SCM/KaHood-SCM/pull/34)
- [Independent QA Review](https://github.com/KaHood-SCM/KaHood-SCM/pull/32#pullrequestreview-6411857816)
- [Pipeline Verification](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50314063395)

### 10.7 Closure Status

CR-002 has been approved, implemented and verified within the tested cashier authentication scope.

The existing developer login failure remains documented as an outstanding issue outside the implemented correction.

GitHub Issue #24 has been closed, as confirmed by the CM. The approved cashier authentication scope is implemented and verified. Closure does not imply resolution of TC-012 or final release approval.

### 10.8 Final Integrated Regression and Release Status

Final targeted integrated regression on 19 December 2026 tested revision `0341589`. Evidence commit `03f372d` was integrated through PR #39 (merge `42d8e9a`). The overall result was 20 Passed, 2 Failed and 0 Blocked across 22 targeted cases.

The cashier authentication scope passed the relevant integrated checks. TC-012 (developer login) and TC-DR-005 (store deletion data integrity) remain pre-existing failures. The latter is outside CR-002 scope. The historical CR-002 result of 5 Passed, 1 Failed and 0 Blocked remains unchanged.

Candidate CI passed. Final promotion CI, PM disposition of outstanding failures and final release approval remain pending.

- [Final Integrated Regression Report](../../qa/Regression_v1.1.0.md)
- [Final Regression PR #39](https://github.com/KaHood-SCM/KaHood-SCM/pull/39)
- [Candidate CI Evidence](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50432271597)
- [CR-002 Closure Record](https://github.com/KaHood-SCM/KaHood-SCM/issues/24)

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
| Affected baseline | `v1.0.0-prod` (CM to confirm tag and commit SHA) |
| Proposed target release | `v1.1.0` |
| Priority | Critical |
| Overall technical / security risk | High |
| Approval authority | Expedited formal CCB review |
| Assessment status | Draft — pending evaluation and decision |
| GitHub issue | https://github.com/KaHood-SCM/KaHood-SCM/issues/24|

**Traceability note:** The repository tracker uses CR-002 for this authentication scenario; the assignment labels this category CR-001. [Tracker issue #23](https://github.com/KaHood-SCM/KaHood-SCM/issues/23) uses tracker CR-001 for the PDF export requirement. Keep these two numbering conventions explicit in the CSA report.

## 2. Description and Justification

**Description:** Simulate a post-baseline authentication defect in which a cashier enters known-good credentials but cannot access the correct store dashboard. Diagnose the simulated rejection and demonstrate restoration of the existing authentication behavior while continuing to reject invalid credentials.

**Justification:** A cashier who cannot access the system cannot enter orders or manage the store queue. A workaround that bypasses credential validation could expose another store's information or allow unauthorized access. Preserving correct authentication is critical to secure and reliable order processing.

**Actual verification status:** The supplied candidate QA results indicate that both cashiers reached their stores despite server errors after redirection. Those errors do not establish password rejection. The rejection scenario is a planned assignment simulation, not a confirmed defect in the frozen product. The simulated cause has not yet been established.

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

### Verification Evidence (To Be Completed by QA)

| Test scenario | Expected result | Actual result |
|---|---|---|
| Frozen baseline, valid cashier credentials | Correct store dashboard accessible | Pending |
| Isolated simulated fault, same credentials | Dashboard inaccessible (simulated failure reproduced) | Pending |
| Corrected revision, valid credentials | Correct store dashboard accessible | Pending |
| Invalid credentials | No authorized access | Pending |
| Separate cashier/store accounts | No cross-store access | Pending |
| Logout and protected-page access after logout | Session terminated; protected access denied | Pending |
| Developer-login and order-function regression | Existing behavior preserved | Pending |

## 7. Proposed Acceptance Criteria

- Known-good cashier credentials provide access to the correct store dashboard on the corrected revision.
- Invalid or missing credentials never grant authenticated access.
- Store-level authorization and session behavior remain correct, including logout.
- Developer-login and existing order-management behavior pass regression checks.
- Required automated checks and independent security/code review pass.
- Separate baseline, simulated failure and corrected-revision evidence is preserved in the QA results and regression log.

## 8. Recommended Decision and Approval

**Proposed CCB decision: APPROVE following expedited review, subject to baseline confirmation and independent security evaluation.**

The scenario is critical because authentication controls access to store operations. Although the estimated effort is limited, the security implications make sole PM approval inappropriate. The requester also holds the developer and architect roles; independent CCB review and QA verification are particularly important.

If formally approved, use `hotfix/cr-002-cashier-login` (tracker CR numbering) and reference the actual GitHub issue in the implementation PR to `develop`. Do not use the assignment's CR-001 number in branch naming in a way that conflicts with tracker records.

| Decision record | Details |
|---|---|
| Actual CCB decision | Pending |
| CCB members, independent reviews and votes | [Record actual decision] |
| Decision date | [Insert date] |
| Conditions / remarks | [Record review comments] |
| Implementation PR | Pending |
| QA verification / closure | Pending |

## 9. Reference Records

- [Supplied repository snapshot](https://github.com/KaHood-SCM/KaHood-SCM/tree/76b0739026703d0bdf7e41efb7b74bcc3dfc5b4f)
- [CI Register v0.3](https://github.com/KaHood-SCM/KaHood-SCM/blob/76b0739/docs/ci-register.md)
- [Candidate QA results](https://github.com/KaHood-SCM/KaHood-SCM/blob/76b0739/docs/qa/Test_Results_v1.0.0.md)
- [PDF export tracker issue #23](https://github.com/KaHood-SCM/KaHood-SCM/issues/23)

> Draft based on the supplied CR details and preliminary assessment. It does not establish an actual password rejection, root cause, implemented fix, or CCB approval.

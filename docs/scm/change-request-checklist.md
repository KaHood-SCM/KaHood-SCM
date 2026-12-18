# Change request checklist

Copy into the issue or working notes. Use the [change-control policy](../policies/change-control-policy.md). Mark each item with its evidence link or an explicit reason it does not apply.

**Tracker CR / issue:** ___ · **Assignment scenario:** ___ · **Requester / owner:** ___ · **Baseline tag + SHA:** ___ · **Target release:** ___

## Before implementation — requester, architect and approval authority

- [ ] Record date, type, priority, justification, scope and measurable acceptance criteria.
- [ ] Compare the [CI register](../ci-register.md) with the files at the baseline. Record each affected CI, owner, current version, proposed change and verification method. Note why reviewed items are unaffected.
- [ ] Inspect the SRS, SDD, use cases, component and deployment diagrams, ERD, configuration, dependencies, code, tests, pipeline and release notes. Open the rendered diagrams and check that source files are tracked.
- [ ] Assess cost, schedule, technical/security risk and functionality. Record the approval tier, dated decision, votes or abstentions, conditions and approving authority. For a rejected/deferred CR, preserve the reason and disposition in the log and stop implementation.

## Implementation and independent review — Lead Developer and reviewer

- [ ] Branch from a recorded `develop` SHA using `feature/*` or `hotfix/*`. Reference the issue in commits and the PR. Keep frozen tags intact.
- [ ] Compare the complete changed-file list with the impact list. Update affected documents, diagrams, dependencies and tests together. Escalate material scope changes.
- [ ] Record local results, environment and known failures. Request independent review, address comments, verify required CI checks, merge into `develop` and record the merge SHA and post-merge run.
- [ ] If this CR demonstrates the assignment conflict, save before/resolution screenshots, commits and retest evidence.

## Controlled verification and closure — QA, CM and PM

- [ ] QA tests the exact merged SHA with isolated data. Record positive, negative, authorization, failure and regression cases as applicable. Separate new failures, existing defects and blocked checks.
- [ ] Preserve sanitized logs and samples. Update KH-TST-002/003. If evidence is submitted separately, obtain review and record both the tested SHA and the evidence merge SHA.
- [ ] CM updates CI versions, paths, commits, status counts and [traceability](../requirements/traceability-matrix.md): UR → requirement → design → code/configuration → test/result → CR/PR/CI.
- [ ] Reconcile the issue, impact decision and [CSA](../csa/configuration-status-report.md) through Submitted → Evaluated → Decided → Implemented → Verified → Closed. Record PM acceptance, closure date and unresolved follow-ups.
- [ ] Queue release notes, final regression and baseline decisions for the release owner. Preserve original evidence and tags.

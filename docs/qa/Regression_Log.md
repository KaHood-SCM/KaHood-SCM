# Regression Log — KaHood Tracker

**Document ID:** KH-TST-003  
**Purpose:** Record regression testing after each CR merge to develop  
**Owner:** Muhammad Aliff Hazran bin Zaidi (QA Lead) · v0.5

## Regression Runs

| Date / tester | Prior → new SHA | Fix or CR / PR | Case IDs | Passed | Failed | Blocked | Evidence / Actions | Decision |
|---|---|---|---|---|---|---|---|---|
| 2026-12-18 / QA automation | `c0c84e8` → `fe66e61` | [#23](https://github.com/KaHood-SCM/KaHood-SCM/issues/23) / [PR #29](https://github.com/KaHood-SCM/KaHood-SCM/pull/29) | TC-027a–d, TC-004–006, TC-016 | 8 | 0 | 0 | [Results and evidence](CR-001-controlled-qa.md) | FR-027 verified on `develop`; hand off to CM/PM |
| 2026-12-18 / QA automation | `824f6cb` → `79de951` | [#24](https://github.com/KaHood-SCM/KaHood-SCM/issues/24) / [PR #32](https://github.com/KaHood-SCM/KaHood-SCM/pull/32) | TC-001, 002, 011, 012, 019, TC-NFR-001 (sampled) | 5 | 1 | 0 | [Results](CR-002-controlled-qa.md) · [Merge CI](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50314063395) | Cashier checks passed; TC-012 pre-existing. No new regression observed. |
| 2026-12-19 / QA automation | `444a22f` → `d277e08` | [#26](https://github.com/KaHood-SCM/KaHood-SCM/issues/26) / [PR #36](https://github.com/KaHood-SCM/KaHood-SCM/pull/36) | TC-006, 007, 020, TC-NFR-002 | 4 | 0 | 0 | [Results and CSVs](CR-004-controlled-qa.md) · [Merge CI](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50339747561) | 10k lookup 25.5% faster vs `76b0739`; PM confirmation pending. |

## Notes

Run initial QA **before** tagging. After each correction or implemented CR on `develop`,
repeat syntax checks, the failing case and related workflows on a fresh isolated seed.
Append evidence above; preserve the [initial observations](Test_Results_v1.0.0.md).
Issue #13 was closed as not planned. It does not establish a verified CR.

- Login corrections: TC-001, 002, 011, 012, 019 and TC-NFR-001; inspect server logs as well as redirects.
- Store deletion corrections: TC-010, 016, TC-DR-001 through 005 and TC-NFR-006; compare child rows before and after.
- Query changes: repeat TC-NFR-002 on identical data and compare both pages separately.

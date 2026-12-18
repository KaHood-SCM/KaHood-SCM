# Regression Log — KaHood Tracker

**Document ID:** KH-TST-003  
**Purpose:** Record regression testing after each CR merge to develop  
**Owner:** Muhammad Aliff Hazran bin Zaidi (QA Lead) · v0.3

## Regression Runs

| Date / tester | Prior → new SHA | Fix or CR / PR | Case IDs | Passed | Failed | Blocked | Evidence / Actions | Decision |
|---|---|---|---|---|---|---|---|---|
| 2026-12-18 / QA automation | `c0c84e8` → `fe66e61` | [#23](https://github.com/KaHood-SCM/KaHood-SCM/issues/23) / [PR #29](https://github.com/KaHood-SCM/KaHood-SCM/pull/29) | TC-027a–d, TC-004–006, TC-016 | 8 | 0 | 0 | [Results and evidence](CR-001-controlled-qa.md) | FR-027 verified on `develop`; hand off to CM/PM |

## Notes

Run initial QA **before** tagging. After each correction or implemented CR on `develop`,
repeat syntax checks, the failing case and related workflows on a fresh isolated seed.
Append evidence above; preserve the [initial observations](Test_Results_v1.0.0.md).
Issue #13 was closed as not planned. It does not establish a verified CR.

- Login corrections: TC-001, 002, 011, 012, 019 and TC-NFR-001; inspect server logs as well as redirects.
- Store deletion corrections: TC-010, 016, TC-DR-001 through 005 and TC-NFR-006; compare child rows before and after.
- Query changes: repeat TC-NFR-002 on identical data and compare both pages separately.

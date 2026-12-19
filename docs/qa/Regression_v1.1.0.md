# KaHood Tracker v1.1.0 — final integrated regression

**19 December 2026 (MYT) · KH-TST-002 · 20 passed, 2 failed, 0 blocked**

**Recommendation:** Send CR-001, CR-002 and CR-004 to Ain for formal closure review. Hold release promotion until the team records a decision on both failures below. Neither failure is new to this candidate. CR-003 remains deferred.

QA automation ran against the `develop` merge of [PR #38](https://github.com/KaHood-SCM/KaHood-SCM/pull/38), [0341589ff7d34da5eb5de6ee9616347ca0ebc916](https://github.com/KaHood-SCM/KaHood-SCM/commit/0341589ff7d34da5eb5de6ee9616347ca0ebc916). [Both CI jobs passed](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50432271597). QA Lead review: Muhammad Aliff Hazran bin Zaidi (`@d20241110918-oss`), pending sign-off.

## Failures requiring a decision

Both match the [baseline observations](Test_Results_v1.0.0.md). Retest any correction on the resulting candidate.

| Case | Reproduction and impact | Evidence |
|---|---|---|
| TC-012 | Submit incorrect and correct developer credentials in separate sessions. Both redirects reached the expected page, but both POSTs logged `Value of type null is not callable` at `public/dev/login_act.php:35`. Cashier logins did not produce this error. | [PHP request log](../../evidence/qa/0341589f/http.log) |
| TC-DR-005 | After adding store 5 order #11, delete store 5 as developer in disposable data. Store and cashier counts fell from 1 to 0, but all 4 foods and 11 order lines remained without a store. Avoid deleting populated stores pending correction. | [Before/after counts](../../evidence/qa/0341589f/integrated.log) |

## Passing cases

Each [case ID](../../tests/Test_Cases.md) counts once, including each TC-027 subcase. This is a targeted integrated run, separate from the earlier per-CR totals.

| Scope | Cases | Observations |
|---|---|---|
| CR-002 | TC-001, 002, 011 | Both cashiers reached their own dashboards on login and reload. Logout and rejected credentials denied access. Candidate side of TC-001 only; see the [earlier comparison](CR-002-developer-checks.md) for the simulated fault. |
| Session checks | TC-019, TC-NFR-001 (sampled) | Developer logout returned to cashier login and denied dashboard reuse. Guest and wrong-role dashboard checks denied access. |
| Checkout | TC-003, 004, 015, 016, 022 | Store 1 menu showed Nasi Dagang. Store 1 issued #25 and #26 after #24; store 5 issued #11 after #10. Confirmation URLs matched. Store 1 tracker showed #25 and excluded store 5's Nasi Ayam Cheese. |
| Order changes | TC-005, TC-DR-003 | Store 1 #25 linked rows 79 and 80, one unit each, RM 12 + RM 6. Preparing reverted to Ordered; Done and Cancelled controls were disabled on reload. |
| CR-001 | TC-027a, 027b | Chrome retained #1 and #21 through a filter hiding both. [Downloaded PDF](../../evidence/qa/0341589f/filtered.pdf) showed RM 7 and RM 18. Full export had 24 totals and three column headers. Guest, developer, logged-out, invalid-token and mixed-store exports were denied. Store 5 #1 showed only its own cancelled RM 7.50 item. |
| CR-001 | TC-027c, 027d | Empty selection disabled export. Empty, malformed, 101-ID and 251-line requests returned 422; duplicate IDs counted once. Removing dependencies gave a generic 500; restoring them gave 200. |
| CR-004 | TC-006, 007, 020 | Both lookups returned #1 Nasi Dagang, Done, RM 7. Preparing resisted cancellation. Cancelling one Ordered line left its sibling Ordered. Unfinished order lacked a rating form; item 40 saved 4/5 and hid the form on reload. |
| Performance | TC-NFR-002 | [Seeded timings](../../evidence/qa/0341589f/perf.csv): menu and tracking each passed 30/30 against ≥29/30 correct responses within 3 s. Maxima were 6.114 and 11.897 ms respectively. |

## Execution record

Clean Git archive, PHP 8.5.13 on loopback port 18389, MariaDB 13.1.2 disposable databases, committed schema and seed, locked Composer dependencies, pypdf 7.4.1. Ran `php tests/functional/syntax.php` (79 files including local connection config), then `performance.py`, `cashier_login.py` and `order_report.py` from `tests/functional/` with port `18389` before changing seed rows. [Check output](../../evidence/qa/0341589f/checks.log) · [Fresh-seed PDF recheck](../../evidence/qa/0341589f/pdf.log).

Used desktop Chrome 152 automated through Playwright for selection, download, menu, tracking and final controls; separate HTTP sessions and SQL checks for role, order and deletion results. [Integrated observations](../../evidence/qa/0341589f/integrated.log). `python3 tests/functional/tracking.py 0341589` also passed on isolated 1,000- and 10,000-order fixtures ([output](../../evidence/qa/0341589f/tracking.log)). These are candidate timings, not a new baseline comparison.

Full browser compatibility, confidentiality and the complete test catalogue were outside this run. Verify CI again on the final promotion commit.

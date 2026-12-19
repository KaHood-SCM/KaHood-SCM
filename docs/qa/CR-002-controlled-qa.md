# Controlled Library verification — cashier login

**18 December 2026 · KH-TST-002 · QA automation · 5 passed, 1 pre-existing failure, 0 blocked**

[Tracker CR-002 (#24)](https://github.com/KaHood-SCM/KaHood-SCM/issues/24) corresponds to DEQ3093 Part B CR-001. Scope: FR-001/002/011 and NFR-001 → [SDD §4.1](../design/SDD.md) → KH-SRC-002 → [PR #32](https://github.com/KaHood-SCM/KaHood-SCM/pull/32) → [test cases](../../tests/Test_Cases.md). FR-012 and FR-019 are developer regression checks.

Tested a clean archive of the `develop` merge [79de951](https://github.com/KaHood-SCM/KaHood-SCM/commit/79de951d18b2173cbbafb0234647b126052a902d) after `824f6cb`. Both [merge CI jobs](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50314063395) passed. Local PHP 8.5.13 lint passed for all 97 tracked PHP files, including the archive.

## Method and observations

Loaded `database/schema.sql` and `database/seed.sql` into a new socket-only MariaDB 13.1.2 instance. Served `public/` on loopback with PHP errors logged and display disabled. Ran `python3 tests/functional/cashier_login.py 18327`, then additional HTTP checks using separate cookie jars for each role and credential outcome. Reused the same cookies after logout. Checked response content and server logs alongside redirect destinations.

| Case | Result | Observed on `79de951` |
|---|---|---|
| TC-001 | Pass | Cashiers 1 and 2 reached only Sakenah Nasi Kukus and Abuya Cafea respectively on redirect and reload. No uncaught cashier errors. |
| TC-002 | Pass | After logout, both dashboard requests showed the login prompt without store content. |
| TC-011 | Pass | Wrong, uppercase, space-suffixed and empty passwords denied access. A failed account switch also removed prior dashboard access. |
| TC-012 | Fail — pre-existing | Invalid developer credentials returned to `/dev/login.php`; valid credentials opened `/dev/dashboard.php`. Both POSTs logged an uncaught error after redirect. |
| TC-019 | Pass | Developer logout returned to `/admin/login.php`; the previous session could no longer open the developer dashboard. |
| TC-NFR-001 | Pass — sampled | Guest and wrong-role requests to both dashboards and the two update handlers below showed the login prompt. Store and cashier table checksums were unchanged. |

For TC-NFR-001, POST a fixture store name to `/admin/profile_about_update_act.php?ref=1` as guest and developer, and `/dev/dev_store_update_act.php?ref=1` as guest and cashier. Compare `CHECKSUM TABLE kahoodtracker_store, kahoodtracker_cashier` before and after the run.

Sanitized PHP log: `POST /dev/login_act.php [302] — Uncaught Error: Value of type null is not callable` (twice). These were the only fatal entries.

## Comparison and disposition

The [three-revision comparison](CR-002-developer-checks.md) and [pre-merge QA run](https://github.com/KaHood-SCM/KaHood-SCM/pull/32#pullrequestreview-6411857816) distinguish the frozen build (`76b0739`, both stores accessible despite cashier errors) from the isolated simulation (`2329f77`, both denied). The merged build restores both dashboards without cashier errors. TC-012 also failed on the frozen build; track it separately. No new regression was observed in the tested scope. Hand off the cashier results for QA review and CSA reconciliation; keep #24 open through formal closure.

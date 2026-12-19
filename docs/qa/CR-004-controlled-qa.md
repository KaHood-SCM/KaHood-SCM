# Controlled Library verification — order tracking

**19 December 2026 (MYT) · KH-TST-002 · QA automation · 4 cases passed, 0 failed, 0 blocked**

[Tracker CR-004 (#26)](https://github.com/KaHood-SCM/KaHood-SCM/issues/26) maps to DEQ3093 Part B CR-003 (performance). FR-006/007/020 and NFR-002 → [SDD §7](../design/SDD.md) → KH-SRC-004 `public/tracking.php` → [PR #36](https://github.com/KaHood-SCM/KaHood-SCM/pull/36) → [test cases](../../tests/Test_Cases.md).

Compared A, `v1.0.0-prod` (`76b0739026703d0bdf7e41efb7b74bcc3dfc5b4f`), with B, the `develop` merge (`d277e089d4715ddfca8c79f8886ad421e2cdbcba`). Both [merge CI jobs](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50339747561) passed. On B, `php tests/functional/syntax.php` passed all 78 files in its scope. Local PHP 8.5.13 server on loopback, MariaDB 13.1.2, disposable databases.

## Seeded regression

Served clean archives of A and B separately, each with fresh `database/schema.sql` and `database/seed.sql`. Ran `python3 tests/functional/performance.py 18327` before modifying any rows. No PHP warnings or fatal errors appeared in the seeded server logs.

| Case | Result on both revisions |
|---|---|
| TC-006 | Pass. `ref=36` and store 1/order 1 returned Sakenah Nasi Kukus, Nasi Dagang, Done, RM 7.00. Store 5/order 1 returned Nasi Ayam Cheese instead. |
| TC-007 | Pass. Cancellation left Preparing item 45 unchanged. Set store 6 items 45 and 47 to Ordered under order 2; cancelling 47 left 45 Ordered. |
| TC-020 | Pass. Preparing item 45 had no rating form. Done item 40 offered rating, stored 4/5 and hid the form on reload. |
| TC-NFR-002 | Pass. Each page required ≥29/30 complete, correct HTTP 200 responses within three seconds. All 120 requests passed across both builds. |

| Page | [A CSV](../../evidence/qa/CR-004/76b0739-perf.csv) median / max (ms) | [B CSV](../../evidence/qa/CR-004/d277e08-perf.csv) median / max (ms) | Pass A / B |
|---|---:|---:|---|
| `menu.php` | 0.5545 / 10.443 | 0.6775 / 13.703 | 30/30 · 30/30 |
| `tracking.php?ref=36` | 0.7195 / 1.803 | 0.5315 / 1.033 | 30/30 · 30/30 |

Menu latency rose slightly within the limit. This seeded sample uses an explicit item reference, distinct from the optimized lookup below.

## Post-merge store/order benchmark

Used B's [tracking script](../../tests/functional/tracking.py) for both builds. Repeat the [balanced procedure](../scm/CR-004-benchmark.md) with B set to `d277e089d4715ddfca8c79f8886ad421e2cdbcba`. Each invocation recreated the fixture, ran 1,000 then 10,000 orders, and measured the last order at store 10 after five warm-ups. Each cell is the median of 100 HTTP requests in milliseconds.

| Pair | 1k A | 1k B | 10k A | 10k B |
|---|---:|---:|---:|---:|
| 1 AB | 1.009 | 1.114 | 3.803 | 2.861 |
| 2 BA | 1.149 | 1.312 | 3.700 | 2.680 |
| 3 AB | 1.168 | 1.239 | 3.735 | 2.879 |
| 4 BA | 1.356 | 0.976 | 3.472 | 2.176 |
| 5 AB | 1.251 | 0.922 | 4.660 | 3.150 |
| 6 BA | 1.030 | 1.069 | 3.184 | 2.323 |
| Median | 1.1585 | 1.0915 | 3.7175 | 2.7705 |

At 10,000 orders, `100 × (A − B) / A` gives **25.5% lower latency**. All six pairs improved. The diagnostic 1,000-order aggregate improved 5.8%, with four slower pairs. `EXPLAIN` retained key `orderID` (storeID only), estimating 200 and 2,000 rows per lookup. Removing `SELECT id … LIMIT 1` reduced reads including the store query from three to two.

Across all 12 invocations, final normalized HTML hashes matched per size. Store and item selection, order status and missing-order handling passed. Cancellation and five-star feedback changed only the intended row for both default first-item and explicit second-item links.

The merge meets the [proposed ≥20% rule](https://github.com/KaHood-SCM/KaHood-SCM/pull/36#issuecomment-7846372955) for this lookup. These local measurements do not establish production performance or full NFR-002 compliance. Keep #26 open for PM confirmation and CM/PM status accounting.

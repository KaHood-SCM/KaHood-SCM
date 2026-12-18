# CR-004 (#26) — Lead Developer benchmark, 18 December 2026

NFR-002 → KH-DES-004 §7 → KH-SRC-004 `public/tracking.php` →
`tests/functional/tracking.py`. Independent Controlled Library verification is pending.

## Reproduction

Run from the repository root in a disposable local development environment
with the example MySQL credentials. The script exports the requested revision
into a temporary directory and creates and drops a randomly named test database.

## Balanced repeat after QA review — 19 December 2026

Use the updated script from this PR for both revisions. A is `v1.0.0-prod`;
B is the PR head reviewed by QA. Run sequentially:

```bash
set -e
A=76b0739026703d0bdf7e41efb7b74bcc3dfc5b4f
B=5b6350c417194e1ddc069a230d6f877832b25075
for rev in "$A" "$B" "$B" "$A" "$A" "$B" "$B" "$A" "$A" "$B" "$B" "$A"; do
    python3 tests/functional/tracking.py "$rev"
done
```

The [rule proposed before measurement](https://github.com/KaHood-SCM/KaHood-SCM/pull/36#issuecomment-7846372955)
is pending QA/PM confirmation: require matching output, passing action checks
and at least 20% lower median of batch medians at 10,000 orders. The 1,000-order
case is diagnostic. This rule concerns only the late-match lookup, not NFR-002 as a whole.

Each invocation recreated the same database and ran 1,000 then 10,000 orders
using the environment and fixture below. Five warm-ups then 100 timed requests
per size. All values below are batch medians in milliseconds.

| Pair | Order | 1,000 A | 1,000 B | 10,000 A | 10,000 B |
|---|---|---:|---:|---:|---:|
| 1 | AB | 1.197 | 1.055 | 4.195 | 2.477 |
| 2 | BA | 1.055 | 0.903 | 3.468 | 2.003 |
| 3 | AB | 1.220 | 1.109 | 2.553 | 2.905 |
| 4 | BA | 1.109 | 0.914 | 3.976 | 1.942 |
| 5 | AB | 1.589 | 0.982 | 3.715 | 3.036 |
| 6 | BA | 1.283 | 0.856 | 2.922 | 3.124 |
| Median | | 1.2085 | 0.948 | 3.5915 | 2.691 |

Reduction = 100 × (A − B) / A: **21.6%** at 1,000 and **25.1%** at 10,000.
The aggregate meets the proposed rule. At 10,000 orders B was slower in pairs
3 and 6; only pairs 1, 2 and 4 exceeded 20%. QA's earlier 30-request comparison
showed a 19.1% slowdown and the large-only follow-up a 37.8% reduction.
The repeat does not establish the cause of that variation.

All 12 invocations passed both sizes. Final normalized HTML hashes matched
per size across all batches. For both the default first item and an explicit
second-item `ref`, the script checked the rendered targets and executed cancellation
and five-star feedback, verifying that only the selected row received each change.

## Original profiling — 18 December 2026

The following results used the 30-request script at `73881ab` before QA review.

Baseline A: `v1.0.0-prod`. Candidate B: PHP change on `develop` base `9d01c35`.
The tracking files and schema were identical between the tag and branch base.
macOS, PHP 8.5.13 built-in server on loopback, MariaDB 13.1.2, Python 3.15.
Each dataset has ten stores sharing order numbers, two items per order.
GET the last order at store 10 (100 or 1000), a late match under the existing
index. Measure the HTTP response through the last byte, excluding browser assets.
Discard five warm-ups, then take the median of 30 requests per size per revision.

## Evidence

Initial baseline medians: 1.347 and 2.388 ms. To account for timing variability,
repeat in AB, BA, AB order. Compare the median of the three run medians below.

| Orders | A medians (ms) | B medians (ms) | A → B (ms) | Reduction |
|---|---|---|---|---|
| 1,000 | 1.071, 1.147, 1.210 | 1.103, 0.969, 0.992 | 1.147 → 0.992 | 13.5% |
| 10,000 | 3.596, 2.614, 3.729 | 1.671, 2.220, 2.138 | 3.596 → 2.138 | 40.5% |

The aggregate large-dataset reduction exceeds the proposed 20% target,
though the second pair improved by only 15.1%. Early matches may benefit less.
These local timings do not establish a production slowdown or full NFR compliance.

`EXPLAIN`: A runs `SELECT id ... LIMIT 1` and `SELECT *` with identical
`storeID` and `orderID` predicates. B runs only `SELECT *`. All use `ref`,
key `orderID` (actually `storeID` only), key length 4, `Using where`,
estimated 200 / 2,000 rows per lookup, not actual rows scanned. Including the
store query, three reads become two. The composite index remains a recommendation;
no schema, ERD or write-path change was needed.

Both sizes and revisions passed item, order, store, status, missing-order redirect,
explicit second-item reference, cancellation and five-star feedback checks.
Only the expected item changed in each write test. The final response HTML hashes
matched across revisions after removing the stylesheet timestamp. This checks
store filtering for the supplied inputs, not authentication of public links.
Neither old lookup specifies SQL ordering; recheck action targets if indexes change.
Rollback: revert `273097d` and align the working SDD with the restored lookup.

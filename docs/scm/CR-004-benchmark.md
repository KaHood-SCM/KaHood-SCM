# CR-004 (#26) — Lead Developer benchmark, 18 December 2026

NFR-002 → KH-DES-004 §7 → KH-SRC-004 `public/tracking.php` →
`tests/functional/tracking.py`. Independent Controlled Library verification is pending.

## Reproduction

Run from the repository root in a disposable local development environment
with the example MySQL credentials. The script exports the requested revision
into a temporary directory and creates and drops a randomly named test database.

```sh
python3 tests/functional/tracking.py 76b0739026703d0bdf7e41efb7b74bcc3dfc5b4f
python3 tests/functional/tracking.py 273097d68b94edf243a3365564bc4a791e3cb2d8
```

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

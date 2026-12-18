# KaHood Tracker — v1.0.0 candidate results

**KH-TST-002 · v0.2 · 18 December 2026 · Provisional run — team decision pending**

Automated local checks executed by the coding assistant in Naufal's workspace, using
[Aliff's template](https://github.com/KaHood-SCM/KaHood-SCM/pull/10) and [KH-TST-001](../../tests/Test_Cases.md).
No personal QA sign-off is implied.

## Tested configuration

- Application, schema and seed: archive of `7c3b92b5ec9e64223062f621355615d6a55f9586`
  ([PR #19](https://github.com/KaHood-SCM/KaHood-SCM/pull/19), not yet merged at test time).
  Application and schema match `develop` at `572a1eb9c39dd5a100197f10c12680be55b41118`; the seed differs.
- macOS arm64, PHP 8.5.13 built-in server on loopback port 18439, mysqli, isolated
  MariaDB 13.1.2 Unix socket. Output buffering 4096, display errors off. Fresh schema and seed.
  Direct HTTP requests with separate sessions and SQL readback, not browser interaction.
- [Actions #25](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50163020680) passed PHP lint and MySQL 8 seed checks on the proposed SHA.
  [Actions #24](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50097237404) passed on `develop`.
  Local `php tests/functional/syntax.php` on `572a1eb` passed 75 files.
  Neither CI run proves the web workflows on PHP 8.2 / MySQL 8.

## Evidence and interpretation

See [HTTP and SQL observations](../../evidence/qa/7c3b92b5/functional.log),
[upload and missing-input checks](../../evidence/qa/7c3b92b5/extra.log),
[server errors with local paths removed](../../evidence/qa/7c3b92b5/errors.txt)
and [raw timings](../../evidence/qa/7c3b92b5/perf.csv).
Session labels: `a` customer, `1` and `2` cashiers, `d` system administrator, `guest` invalid login.
Booleans indicate whether the named text appeared, not a pass verdict.

**39 active cases: 23 passed, 4 failed, 10 partial, 2 pending.** Pass means the specified local observation succeeded.
Partial means some checks remain; pending means no qualifying run. Fail includes
uncaught application errors even where the subsequent page displayed correctly.

| Case | Local result | Observation or outstanding check |
|---|---|---|
| TC-001 | Fail | Both cashiers reached their respective stores, but the login handler threw after setting the redirect. |
| TC-002 | Pass | After logout the dashboard required login and omitted protected content. |
| TC-003 | Pass | Nasi Dagang and Sakenah present on both menu pages. |
| TC-004 | Pass | Store 1 order 25 created with item IDs 79 and 80. |
| TC-005 | Pass | Item 79 returned from Preparing to Ordered before cancellation; 80 completed. Both controls disabled. |
| TC-006 | Pass | Both references returned Done, Nasi Dagang and RM 7.00. |
| TC-007 | Pass | Preparing item stayed unchanged; after reset only 79 cancelled, 80 stayed Ordered. |
| TC-008 | Pass | Row 53 added as QA Rice, renamed QA Curry and removed; count 0. |
| TC-010 | Pass | Store 77 listed, renamed, joined to cashier and deleted; both counts 0. See DR-005 for populated stores. |
| TC-011 | Fail | Wrong password denied and dashboard protected; cashier handler still threw. |
| TC-012 | Fail | Wrong credentials denied, valid session reached developer dashboard; both requests logged errors. |
| TC-013 | Pass | Cart count 2, Ayam Bakar Special, RM 24.00. |
| TC-014 | Pass | Updated RM 36.00; only Nasi Kerabu remained after removal; clear emptied cart. |
| TC-015 | Pass | Checkout confirmed #25; stored totals 12 + 6, tracking RM 18.00. |
| TC-016 | Pass | Store 1 tracker showed 79 and 80, excluded store 5 item 82. |
| TC-017 | Pass | QA Cafe and QA profile appeared after reload. |
| TC-018 | Pass | Reference 999999 returned Data not found without the control order content. |
| TC-019 | Pass | Redirected to admin login; protected developer dashboard unavailable afterwards. |
| TC-020 | Partial | Item 40 stored four stars and hid form. Unfinished item had no form. Verify all five UI choices. |
| TC-021 | Partial | `Sak` returned Sakenah Nasi Kukus (#1); selection, ordering and six-result limit outstanding. |
| TC-022 | Pass | Store 1 maximum 24 advanced to 25 then 26; store 5 maximum 10 advanced to 11. Confirmations matched. |
| TC-023 | Partial | RM 18, 7 minutes; refresh markup 10 seconds while Ordered, absent when Preparing. Browser timer unverified. |
| TC-024 | Partial | Confirmation referenced QuickChart; scan and provider-outage fallback outstanding. |
| TC-025 | Pass | Customer HTML reflected 09:15–19:15 and then Closed; SQL confirmed independent state change. |
| TC-026 | Partial | PNG saved byte-for-byte and referenced on both pages. Text rejected, PNG retained. Check image rendering in browser. |
| TC-NFR-001 | Partial | Guest dashboards and cashier access to developer dashboard denied. Protected write checks outstanding. |
| TC-NFR-002 | Pass | Before mutations, `python3 tests/functional/performance.py 18439`: menu 30/30 (max 5.031 ms), tracking ref 36 30/30 (max 0.576 ms). Both met 29/30 locally. |
| TC-NFR-003 | Partial | Cart and status responses contained feedback. Review visible messages including login failures. |
| TC-NFR-004 | Pending | Desktop Chrome/Edge and mobile Chrome/Safari matrix outstanding. |
| TC-NFR-005 | Partial | Located modules and loaded disposable DB. Repeat clean setup on specified runtime. |
| TC-NFR-006 | Partial | Sequential orders and status changes persisted. Concurrent checkout and invalid status checks outstanding. |
| TC-NFR-007 | Pass | Empty checkout kept 43 rows. Missing ID returned Invalid Food ID; subsequent empty checkout kept 47 rows after four valid inserts. |
| TC-NFR-008 | Pending | Complete confidentiality review including public tracking and external QR data. |
| TC-DR-001 | Pass | Three cashier/store matches; distinct store dashboards and developer access observed. See login errors above. |
| TC-DR-002 | Pass | Initial counts 5/4/4 for stores 1/5/6; menu changes persisted. |
| TC-DR-003 | Pass | Rows 79 and 80 each quantity 1, same store/order, final states Cancelled and Done. |
| TC-DR-004 | Pass | Profile SQL readback matched name, description, hours and state. |
| TC-DR-005 | Fail | Deleting populated store 5 removed store and cashier but left 4 foods and 11 order rows. |
| TC-DR-006 | Partial | PR #19 documents historical development data and demo replacements. QA to confirm clearance of the final seed. |

## Release decision

1. **Login handlers:** both `public/admin/login_act.php:35` and `public/dev/login_act.php:35` call `$mysqli_close($conn)` as a variable function. Six HTTP 302 responses carried uncaught server errors. This does not demonstrate rejection of valid passwords. Review both paths and retest valid and invalid sessions with logs.
2. **Orphan data:** `public/dev/dev_store_delete.php` disables foreign key checks. Agree on retention or deletion rules before modifying the implementation. Retest with populated disposable data and verify all dependent tables.
3. For the assignment snapshot, compare the integrated `develop` application and database scripts with the tested SHA. Retest any differences. Record the team's dated decision on the baseline PR, explicitly accepting the [known limitations](../../RELEASE_NOTES.md) or holding the freeze. Keep outstanding reference-stack and browser checks open; record [regression runs](Regression_Log.md) after corrections.

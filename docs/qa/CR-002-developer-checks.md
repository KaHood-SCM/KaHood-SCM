# Cashier login — developer evidence, 18 December 2026

[Tracker CR-002 (#24)](https://github.com/KaHood-SCM/KaHood-SCM/issues/24) · DEQ3093 Part B CR-001 · KH-SRC-002 · SDD §4.1 · FR-001/002/011, NFR-001

Local PHP 8.5.13 and MariaDB 13.1.2 on loopback, display errors off. Used the same disposable schema and seed for all three runs. Each login started with a new cookie jar. Followed the POST redirect and separately requested the dashboard with the same cookies. A 200 containing the login prompt is denial, not access.

| Source revision | Valid cashier 1 / 2: redirect and reload | Wrong password | Uncaught cashier errors (three POSTs) |
|---|---|---|---|
| [Frozen v1.0.0-prod](https://github.com/KaHood-SCM/KaHood-SCM/commit/76b0739026703d0bdf7e41efb7b74bcc3dfc5b4f) | `dashboard.php?%20Login%20Successfully` → Sakenah Nasi Kukus / Abuya Cafea | `login.php?Access%20Denied`; dashboard denied | 3 |
| [Isolated simulation](https://github.com/KaHood-SCM/KaHood-SCM/commit/2329f7729c7ed2a7dc8a1ef64af78ba818ea8505) | `login.php?Access%20Denied` → both denied on reload | Same denial | 3 |
| [Corrected source](https://github.com/KaHood-SCM/KaHood-SCM/commit/65faac9430693ade3e62b406a76ade017bb6cef5) | `dashboard.php` → Sakenah Nasi Kukus / Abuya Cafea | `login.php`; dashboard denied | 0 |

The simulation and correction branch separately from `develop` at `f7ea074`. Do not merge the simulation. It compares a SHA-256 digest with the existing verbatim seed value. The frozen build never had that mismatch. Its separate error was a call to an undefined function variable after sending the redirect.

Sanitized server log summary: `POST /admin/login_act.php [302] — Uncaught Error: Value of type null is not callable` on frozen and simulated builds only. The correction uses a parameterized lookup, exact password comparison and a fresh session identity. No credential migration.

## Regression observations

- TC-001/011/002: corrected build passed. Both dashboards remained store-specific on reload; logout returned to admin login and blocked re-entry. Case changes, trailing whitespace, an empty password and failed account switching also denied access.
- TC-012: **pre-existing failure** on all revisions. Wrong developer credentials redirected to `/dev/login.php`, valid credentials to `/dev/dashboard.php`, but both POSTs logged `Uncaught Error: Value of type null is not callable` in `/dev/login_act.php`.
- TC-019: developer logout returned to `/admin/login.php` and blocked re-entry on all revisions.
- TC-NFR-001: guest and wrong-role requests to both dashboards and the store update handlers `/admin/profile_about_update_act.php` and `/dev/dev_store_update_act.php` were denied. Store and cashier table checksums were unchanged. Scope limited to those operations; the faulty build could not establish a cashier session.

For the corrected checkout, serve `public/` against a fresh demo DB per README and run `python3 tests/functional/cashier_login.py 8000`. Check the PHP server log too; redirects alone hid the baseline error. CI repeats the cashier check with PHP 8.2/MySQL 8. Independent review and post-merge QA on `develop` are separate from these results.

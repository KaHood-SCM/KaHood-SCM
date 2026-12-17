# Security Impact Analysis
## KaHood Tracker, input to change control

> **Status: Draft 0.1. Not yet reviewed.**
>
> Findings come from reading the source in this repository at commit `47aab5c` (branch `docs/erd`). They have not been exploited or confirmed against a running system. QA should confirm each one with the checks in section 6 before a change request relies on it.

## Document Control

| Attribute | Details |
| --- | --- |
| Project | KaHood-SCM |
| System | KaHood Tracker |
| Document type | Impact analysis (Change Control Policy KH-POL-001, step 2) |
| CI ID | Not in the CI Register yet. The Configuration Manager should assign one (suggested type `DOC`). |
| Version | 0.1 |
| Date | 17 December 2026 |
| Prepared by | Lead Developer and System / Security Architect |
| Reviewers | Configuration Manager, Lead Developer, QA Lead |
| Related documents | SDD (KH-DES-004) section 6, SRS NFR-001, NFR-007, NFR-008 |

---

## 1. Purpose and Method

The Change Control Policy requires an impact analysis for every change request, and it puts changes that involve security in **Tier 2 (CCB approval)**. This document gives the security side of that analysis:

1. the security weaknesses found in the baseline code (section 2),
2. the security impact of each planned change request (section 3), and
3. the security changes the team should raise as change requests of their own (section 4).

Severity uses likelihood and impact on a three-step scale, rated against what the weakness would let an attacker do to store owners and customers.

| Severity | Meaning |
| --- | --- |
| Critical | An unauthenticated person can take control of an account or all data with trivial effort |
| High | An unauthenticated or low-privilege person can change or read data they should not |
| Medium | Needs a logged-in user, guessing, or another weakness to be exploited |
| Low | Limited exposure or hardening only |

---

## 2. Findings

### 2.1 Primary findings

#### SA-01 SQL injection in both login scripts (Critical)

| | |
| --- | --- |
| Evidence | `public/admin/login_act.php:11` and `public/dev/login_act.php:11` build the query by putting `$_POST` values inside the SQL string: `select * from kahoodtracker_cashier where userName ='$userName' AND password='$password'` |
| Why it matters | A crafted user name can change the query so the check passes without a valid password. The developer login uses the same pattern, and that account manages every store. |
| Confidentiality / Integrity / Availability | High / High / Medium |
| Requirements affected | FR-001, FR-011, FR-012, NFR-001 |
| Affected CIs | Store login and developer login scripts. Neither has a CI ID in the register (see section 5). |
| Fix | Prepared statements with bound parameters. Do the same for every query that touches the login tables. |

#### SA-02 Plaintext passwords (Critical)

| | |
| --- | --- |
| Evidence | `database/schema.sql`: `kahoodtracker_cashier.password varchar(25)` and `kahoodtracker_admin.password varchar(64)`. Login compares the submitted text directly in SQL. `public/dev/dev_new_act.php` inserts the typed password into `kahoodtracker_cashier` as given. |
| Why it matters | Anyone who can read the database (a backup, SQL injection, or a shared host) gets every password immediately. People reuse passwords. A 25-character column also cannot hold a modern hash. |
| C / I / A | High / Medium / Low |
| Requirements affected | NFR-001, NFR-008, DR-001 |
| Affected CIs | KH-DB-001 (`database/schema.sql`), login scripts, `dev_new_act.php` |
| Fix | Store `password_hash()` values, verify with `password_verify()`, widen both columns (at least `varchar(255)`), and migrate existing accounts. Hashing and the injection fix should ship together, because the login query has to change for both. |

#### SA-03 Hardcoded database credentials, `root` with no password (High)

| | |
| --- | --- |
| Evidence | `database/connect.example.php:4-6` sets `$username = "root"` and `$password = ""` in code. Every page includes `database/connect.php`, created from this template. The `.env.example` file (KH-CFG-002) lists `DB_USER` and `DB_PASSWORD`, but **no code reads it**. |
| Why it matters | The application connects as the MySQL superuser. Any SQL injection (SA-01, SA-06) therefore runs with full rights over every database on the server. Credentials in a PHP file are easy to copy into a commit by mistake. `.gitignore` keeps `connect.php` out of the repository, which protects the real file but not a copied one. |
| C / I / A | High / High / High |
| Requirements affected | NFR-008, SRS 2.5 (credentials must not be committed) |
| Affected CIs | KH-CFG-001 (register path `config/database.php`, which does not exist; the real file is `database/connect.php`), KH-CFG-002 (`.env.example`) |
| Fix | Read the values from the environment, create a MySQL user limited to the `kahoodtracker` database (SELECT, INSERT, UPDATE and DELETE only), and stop using `root`. |

### 2.2 Other findings from the same review

| ID | Finding | Evidence | Severity | Requirement |
| --- | --- | --- | --- | --- |
| SA-04 | Two admin endpoints do not check for a login. Anyone can send a request that changes an order's status. | `public/admin/order_update_status_ajax.php` and `order_update_act.php` have no session check and do not include `validation.php`. `order_update_act.php` also inserts `$_POST['status']` directly into SQL. | High | FR-005, NFR-001 |
| SA-05 | A logged-in cashier can change or delete another store's records by changing an id in the URL. | `profile_menu_delete.php` runs `DELETE ... WHERE id='$id'` with `$id = $_GET['ref']` and no store check. `profile_menu_update_act.php` and `order_update_act.php` do the same. | High | FR-008, FR-016 |
| SA-06 | SQL injection is the normal pattern, not an exception. | About 30 files in `public/` and `app/` build SQL from variables. Only `insert_autofill.php`, `dev_new_autofill.php` and `order_update_status_ajax.php` use prepared statements. | High | NFR-001, NFR-006, NFR-007 |
| SA-07 | The upload checks only the file extension, and keeps the user's file name. | `public/admin/upload.php` (`basename()` of the original name, then `move_uploaded_file`). `$_POST['storeID']` is placed into SQL. PDF is allowed in the image folder. | Medium | FR-017 |
| SA-08 | The store delete turns off foreign key checking. | `public/dev/dev_store_delete.php:11` runs `SET FOREIGN_KEY_CHECKS=0`. This works around the circular key between `store` and `cashier`. | Medium | DR-005 |
| SA-09 | Order numbers can collide and checkout is not atomic. | `order_checkout_act.php` reads `MAX(orderID)+1` then inserts row by row without a transaction. | Medium | NFR-006 |
| SA-10 | Cancel and rate need no proof of ownership. Order ids are small integers. | `tracking_cancel.php` and `tracking_star.php` act on `$_GET['ref']`. Cancel is a GET link. | Medium | FR-007, FR-020 |
| SA-11 | No CSRF protection, and state changes are made by GET links. | No token anywhere. Cancel, delete and cart remove are links. | Medium | NFR-001 |
| SA-12 | Session handling is default. | No `session_regenerate_id()` on login, no cookie flags set. | Medium | NFR-001 |
| SA-13 | Third parties see and control content. | The tracking URL goes to `quickchart.io`. CDN scripts and styles have no integrity hashes. | Low | NFR-008 |
| SA-14 | Uploaded images are committed to the repository. | `public/admin/images/` holds user-supplied files, including a phone screenshot file name. | Low | NFR-008 |

---

## 3. Security Impact of the Planned Change Requests

The four change requests below are the scenarios in SRS section 8.1. They are examples written before the baseline was frozen. Replace the IDs and wording with the real change requests once the Configuration Manager has raised them. Approval tier follows the policy: **Tier 2 (CCB) whenever security or architecture is involved**.

| CR | Change | Security impact | Tier | Findings touched |
| --- | --- | --- | --- | --- |
| CR-001 | Valid administrator login fails (corrective) | **High, and it is the best moment to fix the login.** The change edits `login_act.php`, so SA-01, SA-02 and SA-12 are in the same lines. A fix that only restores the old behaviour keeps both critical weaknesses. | Tier 2 | SA-01, SA-02, SA-12 |
| CR-002 | New PDF order report export (new feature) | **Medium.** It adds a new read path to order data and may add a library. It must check the login and the store scope (SA-04, SA-05), must escape the output, and must not store reports in a public folder. A new dependency adds supply-chain risk. | Tier 2 | SA-04, SA-05, SA-06 |
| CR-003 | Slow order or menu response (performance) | **Low to medium.** Adding an index is safe. Switching queries to prepared statements for speed also helps SA-06. Caching tracking pages must not serve one customer's order to another. A change to the refresh also changes load on the server. | Tier 1 for an index only, Tier 2 if connection or session code changes | SA-06, SA-09 |
| CR-004 | Online payment (high risk) | **High.** It adds payment data, a third-party gateway and callbacks. The current design has no CSRF protection, no hashed passwords and a root database user. Payment should not be added until SA-01 to SA-05 are fixed. Payment handling also falls outside the SRS baseline scope. | Tier 2 | SA-01 to SA-06, SA-11 |

### 3.1 Affected configuration items per change

| CR | CIs touched (register ID where one exists) |
| --- | --- |
| CR-001 | Login scripts (no CI ID), KH-DB-001 (password columns), KH-REQ-001 (FR-001, FR-011), KH-DES-004 (SDD section 6), KH-TST-001 |
| CR-002 | New source files, KH-REQ-001 (new requirement), KH-DES-004, KH-TST-001 |
| CR-003 | KH-SRC-004 (`public/tracking.php`), KH-DB-001 (index), KH-DES-004 (section 7), KH-TST-001 |
| CR-004 | New source files, KH-DB-001, KH-CFG-001, KH-REQ-001, KH-DES-001, KH-DES-004, KH-TST-001 |

---

## 4. Security Changes the Team Should Raise

Several findings are not covered by CR-001 to CR-004. The order below is the order of risk and dependency. Numbering and approval are for the Configuration Manager.

| Proposed change | Fixes | Notes | Tier |
| --- | --- | --- | --- |
| A. Replace the login queries with prepared statements and hash passwords | SA-01, SA-02 | Needs a one-off migration that re-hashes or resets existing accounts, and a longer password column. This can be combined with CR-001. | 2 |
| B. Move database credentials to configuration and use a least-privilege MySQL user | SA-03 | Needs the `.env` values documented in the README and `connect.php` changed. Do this before any deployed use. | 2 |
| C. Add login and store checks to `order_update_status_ajax.php`, `order_update_act.php` and every id-based menu and order script | SA-04, SA-05 | Small edits per file. Add a regression test for each. | 2 |
| D. Convert remaining queries to prepared statements | SA-06 | Large but mechanical. Can be done folder by folder. | 2 |
| E. Session hardening, CSRF tokens, and POST for state changes | SA-11, SA-12 | Touches many files, so do it after D. | 2 |
| F. Safer file upload | SA-07, SA-14 | One file plus a new storage rule. | 1 |
| G. Fix the circular key and remove `SET FOREIGN_KEY_CHECKS=0`; wrap checkout in a transaction | SA-08, SA-09 | Changes `schema.sql`, so it needs a migration under `database/migrations/`. | 2 |

Findings SA-10 and SA-13 can be folded into E and the next release.

---

## 5. Configuration Items Affected and Register Gaps

While tracing the findings to CIs the following gaps appeared in the CI Register (draft 0.1). Raising them now avoids an unregistered file being changed later.

| Gap | Detail |
| --- | --- |
| Login code has no CI | `public/admin/login*.php`, `public/dev/login*.php` and the validation includes under `app/` are not registered. SA-01 to SA-05 are all in files with no CI ID. |
| KH-CFG-001 path | Register says `config/database.php`. The file used by the code is `database/connect.php` (git-ignored) with `database/connect.example.php` as the template. |
| Register covers only 5 source files | Only `index`, `menu`, `insert`, `tracking` and `tracking_cancel` have KH-SRC IDs, while `public/` and `public/admin/` hold about 60 scripts. |
| `tracking_star.php` and the admin order scripts | Not registered, though FR-005, FR-015 and FR-020 depend on them. |

---

## 6. Verification for QA

Each check should be run on a test database with sample data only.

| Finding | Check | Pass condition |
| --- | --- | --- |
| SA-01 | Submit a user name containing a single quote and a comment marker, with any password, on both login forms | Login is refused and no SQL error is shown |
| SA-02 | Read the `password` column of a test account after it logs in | The value is a hash, not the typed password |
| SA-03 | Review `connect.php` and the repository history for the database user and password | No credentials in code, and the database user is not `root` |
| SA-04 | Send a POST to `order_update_status_ajax.php` with no session cookie | Response is 401 or 403 and the order is unchanged |
| SA-05 | Log in as store A and request a delete or update on a menu item of store B | The request is refused and the item is unchanged |
| SA-07 | Upload a file whose name has two extensions, and a non-image with an image extension | Refused, and the stored name is not the user's |
| SA-09 | Run two checkouts for the same store at the same moment | The order numbers are different and each order has all its rows |

Record results in `docs/qa/` and link the evidence to the change request.

---

## 7. Residual Risk and Recommendation

If none of the changes are made, the baseline `v1.0.0` can be taken over by an anonymous user through the login form (SA-01), the passwords are readable once the database is read (SA-02), and a successful attack runs as the database superuser (SA-03). The product baseline can still be frozen to **record the system as it is**, but these three items should be listed as known defects at the baseline and raised as Tier 2 change requests (A and B first) before any deployed use.

---

## 8. Revision History

| Version | Date | Description |
| --- | --- | --- |
| 0.1 | 17 December 2026 | First draft. Findings from a source review; none confirmed by testing |

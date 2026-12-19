# Software Design Description (SDD)

## KaHood Tracker System

> **v0.4 — design revision for review.** The [design baseline](https://github.com/KaHood-SCM/KaHood-SCM/tree/v1.0.0-des/docs/design) contains SDD v0.1. The recovered diagrams belong to this working revision.
>
> This SDD describes the design of the existing KaHood Tracker application as found in this repository (the code under `public/` and `app/`, and `database/schema.sql`). It was written from a reading of the source, not from a full functional audit. Statements about _current_ behaviour are labelled as such. Items labelled _target_ or _recommended_ are design proposals and are not implemented unless stated.

## Document Control

| Attribute                  | Details                                          |
| -------------------------- | ------------------------------------------------ |
| Project                    | KaHood-SCM                                       |
| System                     | KaHood Tracker                                   |
| CI ID                      | KH-DES-004 (Software Design Description)         |
| Version | 0.4 (draft) |
| Date                       | 18 December 2026 |
| Prepared by                | Lead Developer and System / Security Architect                    |
| CI owner (per CI Register) | Project Manager                                  |
| Reviewers                  | Configuration Manager, Lead Developer, QA Lead   |
| Target release             | `v1.1.0` |
| Related requirements       | SRS (`docs/requirements/srs.md`, draft 0.4) |

### Revision History

| Version | Date             | Description                                                                              | Status |
| ------- | ---------------- | ---------------------------------------------------------------------------------------- | ------ |
| 0.1     | 17 December 2026 | First draft of the SDD, with architecture, module, data, security and performance design | Draft  |
| 0.2 | 18 December 2026 | FR-027: selected order PDF download, tracker CR-001 (#23) | Draft |
| 0.3 | 18 December 2026 | Tracker CR-002 (#24): cashier login, session checks, sequence 03d and QA evidence | Draft |
| 0.4 | 18 December 2026 | Recovered diagrams and reconciled PDF export [#23](https://github.com/KaHood-SCM/KaHood-SCM/issues/23) and cashier sessions [#24](https://github.com/KaHood-SCM/KaHood-SCM/issues/24) against `develop` at `9d01c35`. | Pending review |

### Design Configuration Items Covered

| CI ID      | Item                        | File                              | Where it is used in this SDD |
| ---------- | --------------------------- | --------------------------------- | ---------------------------- |
| KH-DES-001 | System Architecture Diagram | see 3.1                           | Section 3                    |
| KH-DES-002 | Entity Relationship Diagram | `docs/design/ERD.png`, `ERD.svg`  | Section 5                    |
| KH-DES-003 | Use Case Diagram | [Cashier, customer and developer use cases](use-case/01-use-case.png) | Section 2.3 |
| KH-DES-004 | Software Design Description | `docs/design/SDD.md`              | This document                |

The UML class, sequence and activity diagrams are supporting design material. They are not separate CIs in the CI Register at the time of writing (see section 9).

---

## 1. Purpose and Scope

### 1.1 Purpose

This document describes how KaHood Tracker is structured and how its parts work together, so that the team can:

- review the design against the SRS,
- assess the impact of change requests on the right files and tables, and
- agree on the security and performance design that the later change requests must respect.

### 1.2 Scope

KaHood Tracker is a PHP and MySQL web application for tracking food orders at campus or cafe stores. This revision covers selected-order reports (§4.4) and cashier authentication (§§4.1 and 6.1). Neither change adds a database table or a deployment host.

### 1.3 Intended audience

Project Manager, Configuration Manager, Lead Developer, QA Lead, and the course lecturer.

### 1.4 References

| Ref | Document                                                                |
| --- | ----------------------------------------------------------------------- |
| [1] | [SRS v0.4](../requirements/srs.md) |
| [2] | [CI Register](../ci-register.md) |
| [3] | Change Control Policy, `docs/policies/change-control-policy.md`         |
| [4] | [Historical security assessment before the cashier correction](https://github.com/KaHood-SCM/KaHood-SCM/blob/b051207/docs/scm/impact/security-impact-analysis.md) |
| [5] | `database/schema.sql` (KH-DB-001)                                       |

---

## 2. Design Overview

### 2.1 Design approach

PHP scripts serve HTML pages, JSON responses for AJAX requests and PDF attachments for selected orders. They access MySQL through `mysqli` and share page components and session checks under `app/`.

Three areas are kept apart by folder:

| Area            | Folder          | Users                            | Session key used for the login check |
| --------------- | --------------- | -------------------------------- | ------------------------------------ |
| Customer pages  | `public/`       | Customer (no login)              | none                                 |
| Store dashboard | `public/admin/` | Store cashier / administrator | `loggedin === true`, non-empty `userName` and no `admin` set |
| Developer area  | `public/dev/`   | System (developer) administrator | `$_SESSION['admin']`                 |

### 2.2 Design constraints

- The existing PHP architecture is retained (SRS 2.5). No framework migration is proposed.
- Database credentials must not be committed. `database/connect.php` is git-ignored and `database/connect.example.php` is the committed template.
- Any change to this design after the `v1.0.0-des` baseline goes through the Change Control Policy.

### 2.3 Actors and use cases (KH-DES-003)

Only the Store Cashier can export selected orders (FR-027). A valid cashier session and a unique store assignment are preconditions. Customer and developer administrator roles do not grant export access.

![Use case diagram](use-case/01-use-case.png)

[Editable source](use-case/01-use-case.mmd) · [Scalable view](use-case/01-use-case.svg) · [Original baseline drawing](KaHood%20Use%20Case.png). The current view retains the three actors and their original tasks. Login is a precondition for protected tasks, not an action repeated for every order.

---

## 3. Architecture Design

### 3.1 System Architecture Diagram (KH-DES-001)

The component and deployment views together form KH-DES-001. The [earlier design files](https://github.com/KaHood-SCM/KaHood-SCM/tree/b051207/docs/design) supplied the missing sources. Each `.mmd` file has matching PNG and SVG views in its directory.

| Part of KH-DES-001 | Source                                      | Rendered                                   |
| ------------------ | ------------------------------------------- | ------------------------------------------ |
| Component view     | `docs/design/component/05a-component.mmd`   | `05a-component.png`, `05a-component.svg`   |
| Deployment view    | `docs/design/deployment/05b-deployment.mmd` | `05b-deployment.png`, `05b-deployment.svg` |

[Component source](component/05a-component.mmd) · [Deployment source](deployment/05b-deployment.mmd). To rebuild an edited view, use Mermaid CLI 12.2.0: `mmdc -i NAME.mmd -o NAME.png -t neutral -s 2 --no-font-embed`, then repeat with `NAME.svg`.

### 3.2 Component view

![Component diagram](component/05a-component.png)

| Component                                    | Responsibility                                                                                       |
| -------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| `public/` customer pages                     | Store search, order lookup, tracking, cancellation, rating, menus                                    |
| `public/admin/` | Cashier login, dashboard, order creation and tracking, PDF export, menu and store-profile management |
| `app/admin_core/order_store.php`, `order_report_template.php` | Resolve the cashier’s store for the tracker and export; prepare escaped report rows for Dompdf |
| `public/dev/`                                | Developer login, store registration, edit and delete                                                 |
| `app/core`, `app/admin_core`, `app/dev_core` | Shared head, navbar, footer, and the login-check includes (`validation.php`, `dev_validation.php`)   |
| `database/connect.php`                       | Opens the `mysqli` connection and calls `session_start()`                                            |
| `public/assets/`                             | CSS, JavaScript, images and audio                                                                    |
| MySQL `kahoodtracker`                        | Persistent store, six tables                                                                         |
| Third-party services                         | Tailwind, Font Awesome, Google Fonts and jQuery from CDNs; `quickchart.io` for the tracking QR image |

### 3.3 Deployment view

![Deployment diagram](deployment/05b-deployment.png)

Run `composer install` from the project root using `composer.lock`. PHP loads Dompdf 3.1.6 from `vendor/` outside the document root. Order data stays on the application host during rendering; the browser receives the finished download.

The browser talks HTTP to a PHP web server (Apache or the PHP built-in server) with the document root set to `public/`. The web server and MySQL run on the same host in the documented setup (XAMPP, MAMP or `php -S`). Uploaded images are written to `public/admin/images/` on the host's file system.

The browser also loads CSS, fonts and jQuery from CDNs and the tracking QR image from `quickchart.io`. The application therefore needs internet access to render correctly. The tracking URL is sent to `quickchart.io` to produce the QR image.

### 3.4 Technology

| Layer                | Technology                                                                 |
| -------------------- | -------------------------------------------------------------------------- |
| Client               | HTML, Tailwind CSS (CDN), JavaScript, jQuery 2.1.1 (autocomplete and AJAX) |
| Server | PHP 8.2+ with `mysqli`, `dom`, `mbstring` and `iconv`; Composer-managed Dompdf 3.1.6 |
| Database             | MySQL or MariaDB, InnoDB                                                   |
| Hosting (documented) | XAMPP, MAMP or `php -S localhost:8000 -t public`                           |

---

## 4. Module Design

This section maps PHP modules to requirements. The [traceability matrix](../requirements/traceability-matrix.md) records test coverage and changes by requirement.

### 4.1 Module to requirement mapping

| Module                        | Files                                                                                                                         | Requirements                     | Design notes                                                                                                                                                                                                                                                  | Gap / note                                                                                                           |
| ----------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| Store login | `public/admin/login.php`, `login_act.php`, `logout.php` | FR-001, FR-002, FR-011, NFR-001 | Login requires exactly one matching cashier, an exact password match and successful session ID rotation. Logout destroys the session. | Plaintext passwords (SA-02). |
| Store access check | `app/admin_core/validation.php`, `public/admin/dashboard.php` | FR-001, FR-016, NFR-001 | The guard checks all three conditions in §2.1. On failure it emits a login prompt and client-side redirect, then stops PHP execution. The dashboard resolves the store from the session username. | Not included by every admin endpoint (SA-04). |
| PDF export | `public/admin/order_report.php`, `app/admin_core/order_report_template.php` | FR-027 | Render the selected store orders in memory (§4.4). | Up to 100 orders and 250 item rows. |
| Customer menu                 | `public/menu.php`, `store_menu.php`                                                                                           | FR-003                           | Reads `kahoodtracker_food` joined to `kahoodtracker_store`.                                                                                                                                                                                                   | None                                                                                                                 |
| Store search and order lookup | `public/index.php`, `insert.php`, `insert_autofill.php`                                                                       | FR-006, FR-018, OI-002           | Autocomplete on store name (`insert_autofill.php`, prepared statement), then GET to `tracking.php` with `storeID` and `orderID`.                                                                                                                              | `insert.php` is a search form. It does not create orders, which answers part of OI-002                               |
| Order tracking                | `public/tracking.php`                                                                                                         | FR-006, FR-018, NFR-006          | Groups rows by `storeID` and `orderID`. The overall status is Preparing if any item is Preparing, else Ordered if any is Ordered, else Done if all are Done, else Cancelled if all are Cancelled. Page refreshes every 10 s only while the status is Ordered. | An unknown order shows "Data not found"                                                                              |
| Order cancellation            | `public/tracking_cancel.php`                                                                                                  | FR-007                           | Allowed only when the item status is Ordered. Updates one row by `id`.                                                                                                                                                                                        | Updates one item row, not the whole order. Needs QA confirmation. No ownership check                                 |
| Order rating                  | `public/tracking_star.php`                                                                                                    | FR-020, OI-004                   | The form is shown when the order is Done and not yet rated. Rejects a rating of 0. Updates `giveStar`.                                                                                                                                                        | Confirms `tracking_star.php` is the rating function (OI-004)                                                         |
| Cart                          | `public/admin/order_cart_add.php`, `order_cart.php`, `order_cart_update.php`, `order_cart_remove.php`, `order_cart_clear.php` | FR-013, FR-014                   | The cart is held in `$_SESSION['cart']` and never stored in the database until checkout.                                                                                                                                                                      | Cart scripts rely on the session only                                                                                |
| Order creation                | `public/admin/order_new.php`, `order_checkout.php`, `order_checkout_act.php`, `order_success.php`, `order_success_qr.php`     | FR-004, FR-015, NFR-006, NFR-007 | `order_checkout_act.php` sets `orderID = MAX(orderID) + 1` for the store and inserts one row per cart item with status `Ordered`. The ETA is `ceil(foodDesc * (1 + ln(qty)))`.                                                                                | No transaction around the inserts. `orderID` is not atomic (SA-09)                                                   |
| Order tracker                 | `public/admin/order_tracker.php`, `order_update.php`, `order_update_act.php`, `order_update_status_ajax.php`                  | FR-005, FR-016                   | Lists the store's orders grouped by `orderID`. The status dropdown posts to the AJAX endpoint, which accepts Ordered, Preparing, Done and Cancelled only.                                                                                                     | The AJAX endpoint and `order_update_act.php` have no login check (SA-04)                                             |
| Menu management               | `public/admin/profile_menu.php`, `profile_menu_add*.php`, `profile_menu_update*.php`, `profile_menu_delete.php`               | FR-008                           | CRUD on `kahoodtracker_food`.                                                                                                                                                                                                                                 | Record ids come from the URL without a store ownership check (SA-05)                                                 |
| Category management | None | FR-009 (withdrawn) | No category table or page. | TC-009 retired. |
| Store profile                 | `public/admin/profile.php`, `profile_about_update*.php`, `profile_qr_update.php`, `upload.php`, `profile_zelete_*.php`        | FR-017                           | Updates `kahoodtracker_store` and handles image upload to `public/admin/images/`.                                                                                                                                                                             | Upload checks extension only (SA-07)                                                                                 |
| Store dashboard               | `public/admin/dashboard.php`, `dashboard2.php`                                                                                | FR-016, UR-005                   | Order, menu and rating summaries for the logged-in store (`dashboard2.php` holds the totals queries).                                                                                                                                                         | None                                                                                                                 |
| Developer login | `public/dev/login.php`, `login_act.php`, `logout.php`, `app/dev_core/dev_validation.php` | FR-012, FR-019, NFR-001 | Checks `kahoodtracker_admin`. Sets `$_SESSION['admin']`. | String-built SQL (SA-01) and plaintext passwords (SA-02). |
| Store administration          | `public/dev/dev_new*.php`, `dev_store*.php`, `dev_store_delete.php`                                                           | FR-010                           | Creates a store and its cashier, edits a store, deletes a store.                                                                                                                                                                                              | Delete turns off `FOREIGN_KEY_CHECKS` and removes the cashier by hand (SA-08)                                        |
| Database access               | `database/connect.php` (from `connect.example.php`), `database/schema.sql`                                                    | DR-001 to DR-005, NFR-005        | One shared `mysqli` connection.                                                                                                                                                                                                                               | Hardcoded credentials (SA-03)                                                                                        |

### 4.2 Class view

The class diagram models the domain entities and session cart. It is a conceptual model, not a map of PHP classes.

![Class diagram](class-diagram/02-class.png)

### 4.3 Key behaviours

Sequence diagrams in `docs/design/sequence/`:

| Scenario                                    | Diagram                          |
| ------------------------------------------- | -------------------------------- |
| Cashier places an order | [Checkout](sequence/03a-sequence-place-order.png) |
| Customer tracks, cancels and rates an order | [Customer tracking](sequence/03b-sequence-track-order.png) |
| Cashier updates an order status | [Status update](sequence/03c-sequence-update-status.png) |
| Cashier signs in and requests the dashboard | [03d — Cashier authentication](sequence/03d-sequence-cashier-login.svg) |

#### 03d — Cashier authentication and session validation

![Successful login creates a fresh cashier session. A rejected login leaves the dashboard inaccessible.](sequence/03d-sequence-cashier-login.svg)

`login_act.php` redirects requests without `submit` to the login page. On submission it clears prior role and cart data, then checks that both fields are non-empty strings. Invalid input skips the database lookup. The parameterised query requests up to two rows from `kahoodtracker_cashier` so duplicate usernames are rejected.

For one matching account, `hash_equals()` compares the password byte for byte. Only after `session_regenerate_id(true)` succeeds does PHP set `loggedin` to `true` and copy `userName` from the database row. Failure returns a generic message without restoring a previous login. After logout, reopening the dashboard triggers the same guard as an unauthenticated visit.

#### 04 — Order lifecycle (activity diagram)

![Order lifecycle](activity/04-activity-order-lifecycle.png)

**Valid order statuses (answers part of OI-003):** `Ordered`, `Preparing`, `Done`, `Cancelled`. The cashier may set any of the four on an item that is not yet Done or Cancelled, so `Preparing` can be skipped. Done and Cancelled are final in the cashier's dropdown. The customer may cancel only while the item is Ordered.

---

### 4.4 Selected order reports (FR-027, KH-SRC-003)

`public/admin/order_tracker.php` posts checked order numbers and a session token bound to the store to `order_report.php`. Both pages use `app/admin_core/order_store.php` to require a logged-in cashier with one matching account. The server derives the store from that account because order numbers repeat across stores.

The endpoint validates and deduplicates IDs, then reads items by store and order in one parameterized query. It rejects unavailable orders as a group (403), and invalid or oversized requests (422). Limits of 100 orders and 250 lines bound rendering work. `app/admin_core/order_report_template.php` escapes text and sums stored line totals, including cancelled items.

Dompdf 3.1.6 runs inside PHP 8.2 with dependencies locked in `composer.lock`. The server renders in memory before sending a private, non-cacheable A4 PDF attachment. Rendering exceptions return a generic 500 response. No external rendering service, persistent report files or schema changes are required.

## 5. Data Design

### 5.1 Entity relationship diagram (KH-DES-002)

![ERD](ERD.png)

Source: `database/schema.sql` (KH-DB-001). Rendered files: `docs/design/ERD.png` and `ERD.svg`.

### 5.2 Tables

| Table                   | Purpose                  | Key                         | Notes                                                             |
| ----------------------- | ------------------------ | --------------------------- | ----------------------------------------------------------------- |
| `kahoodtracker_store`   | Store profile            | `id`; `storeID` indexed     | `storeID` is the business key used everywhere                     |
| `kahoodtracker_cashier` | Store login              | `userID`; `storeID` indexed | Password column is `varchar(25)`, plaintext                       |
| `kahoodtracker_food`    | Menu item                | `id`; `storeID` indexed     | `foodDesc` is an integer used as base ETA in minutes              |
| `kahoodtracker_order`   | One row per ordered item | `id`; `storeID` indexed     | Rows with the same `storeID` and `orderID` are one customer order |
| `kahoodtracker_qr`      | Store QR image record    | `id`                        | No foreign key to `store`                                         |
| `kahoodtracker_admin`   | Developer login          | `id`                        | Not related to any other table                                    |

### 5.3 Relationships and integrity

- `cashier.storeID`, `food.storeID` and `order.storeID` reference `store.storeID`. Food and order cascade on delete and update.
- `store.storeID` also references `cashier.userID`. This is circular with the first rule and is kept as in the schema. It is the likely reason the delete script turns foreign key checks off.
- `kahoodtracker_qr.storeID` is a logical link only.
- The cart lives in the PHP session and is not in the schema.

### 5.4 Data design notes

- There is no separate `order` header table, so order level facts (date, total, rating) repeat on every item row. The rating is set per row, and the tracking page reads the last row's `giveStar`.
- There are no category tables. See the FR-009 gap in section 4.1.
- `foodDesc` is an `int` although it reads like a description. Treat it as ETA minutes.

---

## 6. Security Design

The original assessment [4] predates the cashier correction. See [controlled cashier verification](../qa/CR-002-controlled-qa.md) for the distinction between the corrected cashier handler and the separate developer-login failure.

### 6.1 Current security design

| Area                  | Current design                                                                                                                                                                      |
| --------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Authentication | The cashier handler uses a parameterized username lookup, rejects ambiguous results and compares the exact stored password with `hash_equals`. Developer login still compares credentials in SQL. |
| Authorization | Cashier validation requires `loggedin === true`, a nonempty `userName` and no `admin` key. Both tracker and PDF requests repeat this check and require exactly one cashier mapping. |
| Session handling | `connect.php` starts the session. On a submitted cashier login, old role, cart and report key are cleared even on failure. Success regenerates the ID and stores the database username. Developer login does not renew the ID. |
| Database access       | One shared connection. Credentials in `connect.php` (git-ignored). The example file uses `root` with an empty password.                                                             |
| Input handling | Cashier login, store resolution, PDF selection and some AJAX handlers use bound parameters. Other handlers still interpolate request values. |
| File upload           | Extension whitelist only.                                                                                                                                                           |
| Secrets in repository | `connect.php` and `.env` are ignored. `.env.example` and `connect.example.php` contain placeholders.                                                                                |

### 6.2 Known weaknesses

| ID    | Weakness                                                                                                             | Where                                                                                       | Severity |
| ----- | -------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- | -------- |
| SA-01 | Login SQL injection risk. CR-002 addressed cashier login only; developer login remains open. | `public/dev/login_act.php:11` | Critical |
| SA-02 | Passwords stored and compared in plaintext                                                                           | `schema.sql` (cashier `varchar(25)`, admin `varchar(64)`), login scripts, `dev_new_act.php` | Critical |
| SA-03 | Hardcoded database credentials (root, empty password) in the connection file; `.env.example` is not read by any code | `database/connect.example.php:4-6`                                                          | High     |
| SA-04 | Missing authentication on state-changing endpoints                                                                   | `public/admin/order_update_status_ajax.php`, `order_update_act.php`                         | High     |
| SA-05 | No store ownership check on record ids (cross-store access)                                                          | `profile_menu_delete.php`, `profile_menu_update*.php`, `order_update_act.php`               | High     |
| SA-06 | SQL injection in most other queries (about 30 files build SQL from variables)                                        | `public/` and `app/`                                                                        | High     |
| SA-07 | Upload validates the extension only; the file name comes from the user                                               | `public/admin/upload.php`                                                                   | Medium   |
| SA-08 | Foreign key checks disabled during store delete                                                                      | `public/dev/dev_store_delete.php:11`                                                        | Medium   |
| SA-09 | Order ID race and no transaction at checkout                                                                         | `order_checkout_act.php`                                                                    | Medium   |
| SA-10 | Cancel and rate endpoints have no ownership check; order ids are guessable                                           | `tracking_cancel.php`, `tracking_star.php`                                                  | Medium   |
| SA-11 | State-changing requests such as cancel, delete and cart removal lack CSRF protection. PDF export checks a session token (§4.4). | Multiple handlers | Medium |
| SA-12 | External services receive the tracking URL (`quickchart.io`); CDN scripts are loaded without integrity hashes        | `order_success.php`, `app/*/head.php`                                                       | Low      |

These are findings from reading the code. They have not been exploited or confirmed in a running system.

### 6.3 Target security design

These are system-wide targets. CR-002 implements parameter binding and session ID rotation for cashier login only. `hash_equals()` does not hash stored passwords; SA-02 remains open for both roles.

1. **Parameterised queries everywhere.** All SQL uses `mysqli` prepared statements. This also removes SA-01 and SA-06.
2. **Hashed passwords.** Store `password_hash()` output and check with `password_verify()`. The columns must be widened (at least 255 characters). Existing accounts need a one-off migration.
3. **Configuration outside code.** Read the host, database, user and password from the environment (the existing `.env.example` names the variables), use a dedicated MySQL user with only the needed privileges, and never use `root`.
4. **One access check per request.** Every file under `public/admin/` and `public/dev/` includes the matching validation file first, including AJAX endpoints. Endpoints return 401 or 403 instead of redirecting.
5. **Store scoping.** Every query on food or orders adds `AND storeID = <session store>`.
6. **Session hardening.** Call `session_regenerate_id(true)` on login, set the `HttpOnly` and `SameSite` cookie flags, and destroy the session on logout.
7. **State changes by POST with a CSRF token.**
8. **Safer uploads.** Generate the stored name, check the MIME type, and keep PDF out of the image folder.
9. **Output escaping.** Use `htmlspecialchars()` when printing database or request values.
10. **No relaxing of foreign keys at runtime.** Fix the circular key instead.

---

## 7. Performance Design

NFR-002 asks that 95% of sampled menu and tracking requests finish within three seconds. The [CR-004 tracking benchmark](../scm/CR-004-benchmark.md) measures one lookup path, not the full NFR.

### 7.1 Current design

- Each request opens one MySQL connection. Tracking by store and order reads the store and the matching items (two queries). Tracking by `ref` first resolves the item ID to a store and order (three queries total). `menu.php` runs one join.
- Tracking refresh is a full page reload every 10 seconds, only while the order status is Ordered. Each refresh repeats all the queries.
- The order lookup filters on `storeID` and `orderID`. The only index is on `storeID`.
- Styles, fonts and jQuery come from public CDNs and `quickchart.io` supplies the QR image, so first-load time depends on the internet.
- The checkout inserts one row per item in a loop, with no transaction.

### 7.2 Design measures (recommended)

CR-004 (#26) reuses the first matching item's ID for cancellation and
feedback instead of separately looking up one ID before fetching all items.
An explicit `ref` must still select the requested item. Both store and order
filters remain required. The composite index below remains an option if profiling
shows further work is needed. Reverting the PHP change restores the separate
lookup without a database rollback.

| Measure                                                                                                   | Reason                                                                                                |
| --------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| Composite index on `kahoodtracker_order (storeID, orderID)`                                               | Matches the tracking and tracker queries                                                              |
| Keep the 10 s refresh, but limit it to Ordered and Preparing, or replace it with a light AJAX status call | Fewer full page loads                                                                                 |
| Wrap checkout in a transaction and take `orderID` inside it                                               | Consistency (SA-09) and one commit                                                                    |
| Serve CSS and JS locally or pin versions with integrity hashes                                            | Fewer third-party round trips                                                                         |
| Measure first                                                                                             | Use at least 30 requests on a documented dataset, as NFR-002 requires, before changing code for speed |

---

## 8. Traceability Summary

**[Tracker CR-002 (#24)](https://github.com/KaHood-SCM/KaHood-SCM/issues/24) · DEQ3093 Part B CR-001.** [PR #32](https://github.com/KaHood-SCM/KaHood-SCM/pull/32) integrated KH-SRC-002 at `79de951`. [PR #33](https://github.com/KaHood-SCM/KaHood-SCM/pull/33) recorded the [controlled results](../qa/CR-002-controlled-qa.md): TC-001, TC-002, TC-011 and TC-019 passed, as did the sampled TC-NFR-001 checks. TC-012 retained the baseline developer login error after redirect. The [simulated rejection](../qa/CR-002-developer-checks.md) was isolated from the integrated code.

| SRS requirement                 | Design section                               |
| ------------------------------- | -------------------------------------------- |
| FR-001, FR-002, FR-011, NFR-001 | 4.1 store login and access check, 4.3 sequence 03d, 6 |
| FR-003                          | 4.1 customer menu                            |
| FR-004, FR-013 to FR-016        | 4.1 cart, order creation, order tracker, 4.3 |
| FR-005                          | 4.1 order tracker, 4.3                       |
| FR-027 | 4.4 order report, TC-027a–d |
| FR-006, FR-018                  | 4.1 lookup and tracking, 4.3                 |
| FR-007, FR-020                  | 4.1 cancellation and rating                  |
| FR-008, FR-017                  | 4.1 menu management and store profile        |
| FR-009 (withdrawn) | No implementation required |
| FR-010, FR-012, FR-019          | 4.1 developer login and store administration |
| NFR-002                         | 7                                            |
| NFR-005                         | 3, 4, 5                                      |
| NFR-006, NFR-007                | 4.1 order creation, 5.3, 6.3                 |
| NFR-008                         | 6                                            |
| DR-001 to DR-005                | 5                                            |

---

## 9. Open Items for the Team

| ID    | Item                                                                                                                                                                                         | Suggested owner                  |
| ----- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------- |
| DI-01 | Review recovered architecture and use-case paths in §§2.3 and 3.1 for v1.1.0. | Configuration Manager |
| DI-02 | Confirm the revised cashier use case including FR-027. | QA Lead |
| DI-03 | Decide whether the UML class, sequence and activity diagrams need their own CI IDs.                                                                                                          | Configuration Manager            |
| DI-04 | Resolved: FR-009 is withdrawn. | Project Manager |
| DI-05 | Resolved: KH-REQ-001 maps to `docs/requirements/srs.md`. | Configuration Manager |
| DI-06 | Resolved: customer cancellation targets the referenced item (FR-007). | Lead Developer / QA Lead |
| DI-07 | Resolved: no audio notification requirement (SRS OI-006). | PM |

---

**End of document. Draft v0.4.**

# KaHood Tracker — Test plan and cases

KH-TST-001 · v0.3 draft · 18 December 2026 · QA Lead review pending

Revises Muhammad Aliff Hazran bin Zaidi's v0.1 against [the tagged SRS](https://github.com/KaHood-SCM/KaHood-SCM/blob/v1.0.0-req/docs/requirements/srs.md).
TC-009 is retired with FR-009. NFR-009 and NFR-010 are deferred. Keep these IDs reserved.

## Execution protocol

1. Pin the `develop` SHA before the product tag. Use PHP 8.2 with mysqli, MySQL 8 and an isolated, disposable database. Follow the [README](../README.md), import schema then seed, and use only demo accounts. Serve `public/` on loopback. Record actual versions and deviations.
2. Run `php tests/functional/syntax.php`, verify the Actions log and measure performance before modifying the seed. Use separate sessions for customers, cashiers at stores 1 and 5, and the system administrator. Inspect HTTP responses, server logs and persisted rows. Use new orders for state changes; delete populated fixtures last.
3. Record observed values, failures, blocked scenarios, evidence and tester in [KH-TST-002](../docs/qa/Test_Results_v1.0.0.md). Redact personal data, credentials and cookies. After changes, [retest](../docs/qa/Regression_Log.md) on a fresh copy. QA reviews deviations and outstanding defects before recommending release.

## Functional

| Case | Requirement | Steps and test data | Expected result |
|---|---|---|---|
| TC-001 | FR-001 | In fresh sessions sign in as seeded cashiers 1 and 2 on the frozen, isolated faulty and corrected revisions. Follow redirects, reload dashboard and inspect PHP logs. | Only Sakenah Nasi Kukus and Abuya Cafea respectively; no uncaught login error. Confirm the simulated fault instead denies both on reload. |
| TC-002 | FR-002 | Log out and revisit the dashboard in the same session. | Login required; no store dashboard. |
| TC-003 | FR-003 | Open menu then store 1. | Nasi Dagang appears under Sakenah Nasi Kukus. |
| TC-004 | FR-004 | Create a store 1 order with foods 2 and 14. | Both rows persist under one new order number. |
| TC-005 | FR-005 | Change Ordered to Preparing and back. Complete one item and cancel another. | Saved statuses match; both final controls disabled. |
| TC-006 | FR-006 | Compare `tracking.php?ref=36` with `tracking.php?storeID=1&orderID=1`. | Same order, Nasi Dagang, Done, RM 7.00. |
| TC-007 | FR-007 | Attempt cancellation while Preparing, then while Ordered with a second Ordered line. | Preparing unchanged; only the referenced Ordered row cancels. |
| TC-008 | FR-008 | Add QA Rice at RM 8, rename QA Curry, delete; reload list and query ID. | Both names appear in sequence; no row after deletion. |
| TC-010 | FR-010 | Create store 77 with a test cashier, list, rename and delete. | Updated store visible; store and cashier removed. Check children under DR-005. |
| TC-011 | FR-011 | Use a wrong cashier password in a fresh session, then open dashboard. | Rejected; no protected content. |
| TC-012 | FR-012 | Try incorrect then valid system credentials in separate sessions. | Only valid session opens developer dashboard. |
| TC-013 | FR-013 | Add two units of food 2. | Two Ayam Bakar Special units, RM 24. |
| TC-014 | FR-014 | Change quantity to three, add food 14, remove first line, then clear. | RM 36 first line; only Nasi Kerabu remains after removal; finally empty. |
| TC-015 | FR-015 | Submit the TC-004 cart; inspect confirmation and rows. | Success page identifies the order; stored lines total RM 18. |
| TC-016 | FR-016 | Create orders in two stores and inspect store 1 tracker. | Own items shown; store 5 items absent. |
| TC-017 | FR-017 | Set name to QA Cafe and description to QA profile; reload. | Both fields persist. |
| TC-018 | FR-018 | Look up absent reference 999999. | Understandable missing-data response, no unrelated order. |
| TC-019 | FR-019 | Log out of developer dashboard and revisit. | Redirect to `/admin/login.php`; developer access denied. |
| TC-020 | FR-020 | Compare unfinished order and unrated Done item 40. Select 4 of 5 stars and reload. | Only eligible item offers rating; stored 4 and form hidden afterwards. |
| TC-021 | FR-021 | Enter `Sak`, select store 1, then try a prefix matching seven fixture stores. | Correct ID selected; at most six suggestions sorted by name. |
| TC-022 | FR-022 | Read each store maximum; submit two sequential orders at store 1 and one at store 5. | Each starts at 1 or its own maximum + 1; all lines and confirmation agree. |
| TC-023 | FR-023 | Track TC-004 while Ordered, then switch one row to Preparing and wait for refresh. | RM 18, longest estimate 7 min; refresh after 10 s then stop. |
| TC-024 | FR-024 | Scan checkout tracking QR online; block provider and retry manual lookup. | Correct store and order online; manual lookup works despite missing image offline. |
| TC-025 | FR-025 | Save 09:15–19:15 while Open, then change only state to Closed. | Customer view reflects both changes independently. |
| TC-026 | FR-026 | Upload PNG, check profile and checkout confirmation image, then submit `.txt`. | PNG served and referenced in both views; text rejected without replacement. |

## Order PDF export — v1.1.0, tracker CR-001 (#23)

Run `composer install` and the [report test](functional/order_report.py) against the seeded application before editing data. On `develop`, record the tested SHA, CI run and actual results separately from the frozen v1.0.0 evidence.

| Case | Requirement | Steps and test data | Expected result |
|---|---|---|---|
| TC-027a | FR-027 | Select store 1 orders 1 and 21, change filters, download and inspect. Repeat with all 24 orders. | Only checked orders appear. #1 Nasi Dagang RM 7.00; #21 two items, qty 2, RM 18.00. Readable pages with column headings and correct totals. |
| TC-027b | FR-027 | Try anonymous, logged-out, developer-only and invalid-token requests. As store 5 request orders 1 and 21 together, then 1 alone. | Deny all unauthorized or mixed requests without a PDF. Store 5 #1 alone contains Nasi Ayam Cheese, RM 7.50, Cancelled. |
| TC-027c | FR-027 | Submit empty, malformed, duplicate and 101-ID selections. Test over 250 lines in a disposable fixture. | Export disabled when empty. Invalid or excessive requests return 422. Duplicate IDs appear once. |
| TC-027d | FR-027 | In a disposable checkout without `vendor/`, export one valid order. Install dependencies and retry. Repeat TC-004–006 and TC-016. | Generic 500, no partial PDF or stack trace. Retry succeeds. Order creation, management, filtering and tracking still work. |

## Quality and data

| Case | Requirement | Steps and test data | Expected result |
|---|---|---|---|
| TC-NFR-001 | NFR-001 | Open protected views and try protected operations signed out and with the wrong role in isolated fixtures. | Access denied without data changes. |
| TC-NFR-002 | NFR-002 | Run `python3 tests/functional/performance.py 8000` against the freshly seeded local server. Keep CSV output. | One user, 30 sequential GETs per page. At least 29 per page return correct complete HTML within 3 s each. Errors and timeouts fail. |
| TC-NFR-003 | NFR-003 | Review visible feedback for login, checkout, status change and rejected input. | A user can tell what succeeded or failed. |
| TC-NFR-004 | NFR-004 | Record device, OS and browser versions. Run menu, search, lookup, QR, cancel and rate on desktop Chrome/Edge and mobile Chrome/Safari. Also run both logins, checkout, status, store management and logout on desktops. | Every applicable workflow completes on each browser. |
| TC-NFR-005 | NFR-005 | Rebuild using README; locate customer, admin, system and DB modules. | Setup works from documented files. |
| TC-NFR-006 | NFR-006 | Compare order lines after checkout, status changes, invalid input and simultaneous checkouts. | Correct totals and relationships; invalid writes rejected, no numbering collisions. |
| TC-NFR-007 | NFR-007 | Submit missing food ID and empty checkout; compare order counts. | No unintended insert or update. |
| TC-NFR-008 | NFR-008 | Review tracked config, demo data, access boundaries and QR data sent externally. | No exposed real secrets or unauthorized personal/order data. |
| TC-DR-001 | DR-001 | Join cashiers to stores; compare dashboard identities and privileged login. | Three demo cashiers mapped to intended stores, separate system access. |
| TC-DR-002 | DR-002 | Group foods by store; compare store 1 menu and TC-008 changes. | 5, 4 and 4 foods at stores 1, 5 and 6 initially; edits persist. |
| TC-DR-003 | DR-003 | Inspect TC-004 rows, quantities, totals and TC-005 states. | Two identifiable lines linked to the correct store and order. |
| TC-DR-004 | DR-004 | Query profile after TC-017 and TC-025. | Saved text, hours and state match reload. |
| TC-DR-005 | DR-005 | Delete populated store 5 in disposable data; count remaining cashier, food and order rows. | No orphan records. |
| TC-DR-006 | DR-006 | Confirm seed provenance, authorization and demo-only values before sharing evidence. | Representative test data only; no live records or secrets. |

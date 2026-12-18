# Order PDF export — developer verification, 18 December 2026

[Tracker CR-001 (#23)](https://github.com/KaHood-SCM/KaHood-SCM/issues/23) · DEQ3093 Part B CR-002 · FR-027 · SDD §4.4

Tested locally on `feature/23-order-pdf-export` from `develop` at `c0c84e8`, using a disposable MySQL 8.4.13 database with `database/schema.sql` and `database/seed.sql`. PHP 8.2.37 and 8.5.13 both passed the HTTP report test with Dompdf 3.1.6. Composer reported no known security advisories.

| Case | Observation |
|---|---|
| TC-027a | Chrome downloaded an A4 PDF for store 1 #1 and #21. Visual inspection and text extraction confirmed RM 7.00 and RM 18.00 (12 + 6). The full 24-order selection included #24 at RM 32.00. Checked button fit at 320, 768, 1024 and 1440 px and selection by keyboard. |
| TC-027b | Anonymous, developer-only, logged-out, bad token and store 5 mixed selection (1, 21) returned 403. Store 5 #1 contained Nasi Ayam Cheese, not store 1's Nasi Dagang. |
| TC-027c | Empty, malformed and 101-ID submissions returned 422; repeated IDs printed once. After seed checks, a 251-line fixture returned 422 and all 250 lines rendered at the limit. |
| TC-027d | With `vendor/` masked, export returned 500 without a PDF. With dependencies present, checkout of foods 2 and 14 created #25. Preparing, Ordered, Done and Cancelled changes appeared in subsequent reports; customer tracking showed both items. Menu and tracking samples passed 30/30 each on PHP 8.5. |

**Existing observation:** `public/admin/login_act.php:35` logs a null callable error after setting the session and redirect. The cashier reached the dashboard and tracker. This run does not establish a password rejection or a login fix.

**Pending:** peer review, GitHub Actions and QA Lead verification on `develop`. Record controlled results and regression evidence against the merged SHA separately from these local checks and the v1.0.0 baseline.

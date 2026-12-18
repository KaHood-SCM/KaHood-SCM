# Controlled Library verification — selected order PDFs

**18 December 2026 · KH-TST-002 · v1.1.0 change evidence · 8 passed, 0 failed, 0 blocked.**

[Tracker CR-001 (#23)](https://github.com/KaHood-SCM/KaHood-SCM/issues/23) is **DEQ3093 Part B CR-002**. Scope: FR-027 → [SDD §4.4](../design/SDD.md#44-selected-order-reports-fr-027-kh-src-003) → KH-SRC-003 → [PR #29](https://github.com/KaHood-SCM/KaHood-SCM/pull/29) → [test cases](../../tests/Test_Cases.md).

QA automation ran against a clean archive of the `develop` merge [fe66e61](https://github.com/KaHood-SCM/KaHood-SCM/commit/fe66e61e31d88b9f2178f028d1113afccf4e314b), using PHP 8.5.13, MySQL 8.4.13, Dompdf 3.1.6, pypdf 7.4.1 and headless Chrome 152. Both [merge CI jobs](https://github.com/KaHood-SCM/KaHood-SCM/actions/runs/50277216570) passed. Local syntax checks passed for 79 PHP files.

The isolated database started with `schema.sql` and `seed.sql` (43 order rows). QA tested missing dependencies first, installed the locked packages, then ran `tests/functional/order_report.py 8129` and browser downloads before changing data. All order rows matched the pre-export snapshot. Checkout and status checks followed; quantity-limit fixtures ran last.

| Case | Observed result |
|---|---|
| TC-027a | **Pass.** Selected #1 and #21, filtered to Cancelled and downloaded both hidden selections. [Filtered PDF](../../evidence/qa/fe66e61e/filtered.pdf): #1 RM 7.00; #21 qty 2, RM 18.00. [Full PDF](../../evidence/qa/fe66e61e/all.pdf): all 30 lines and 24 subtotals matched the seed, including cancelled lines. Three readable A4 pages with repeated headings. Subtotals #12 and #23 start on the following page with the order number. |
| TC-027b | **Pass.** Anonymous, logged-out, developer-only, bad token and store 5 mixed selection (#1, #21) returned 403 without a PDF. Store 5 #1 alone showed Nasi Ayam Cheese, Cancelled, RM 7.50; no Nasi Dagang. |
| TC-027c | **Pass.** Export disabled when empty. Empty, malformed and 101-ID requests returned 422; duplicate #21 printed once. At 100 orders all 250 items rendered; 251 returned 422. |
| TC-027d | **Pass.** Without `vendor/`, the response was HTTP 500 with only “Could not generate the report. Please try again later.” After `composer install`, the same order downloaded successfully. |
| TC-004 | **Pass.** Checkout of foods 2 and 14 persisted two Ordered rows (80, 81) under store 1 #25. |
| TC-005 | **Pass.** Row 80 persisted Preparing → Ordered → Done; row 81 persisted Cancelled. Both final controls were disabled. The new report included the RM 6.00 cancelled item in RM 18.00. |
| TC-006 | **Pass.** Both `tracking.php?ref=36` and `tracking.php?storeID=1&orderID=1` showed Nasi Dagang, Done, RM 7.00. |
| TC-016 | **Pass.** Created store 5 #11 and store 1 #25. Store 1 showed its own #11 (Ayam Bakar Special) and both #25 items without the other store’s #11 Nasi Lemak. |

[Execution output](../../evidence/qa/fe66e61e/checks.log) includes browser selection counts, extracted PDF text, database observations and HTTP statuses. The [previously reported](CR-001-developer-checks.md) null callable error at `public/admin/login_act.php:35` recurred with HTTP 302. Cashier sessions reached the tracker. This verdict covers the eight cases above, not authentication acceptance.

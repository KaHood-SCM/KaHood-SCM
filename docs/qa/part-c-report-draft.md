# Part C Report — QA Lead Section (Draft)

**Author:** Muhammad Aliff Hazran bin Zaidi (QA Lead)  
**Date:** 17 December 2026  
**Status:** Partial — for Cuna (PM) to compile

## C2: Pipeline Configuration and Run Logs

### CI Workflow Configuration (KH-CFG-003)

- **File:** `.github/workflows/ci.yml`
- **Workflow name:** `KaHood CI`
- **Trigger:**
  - `pull_request` → branches `develop`, `main`
  - `push` → branch `develop`
- **Jobs:**
  1. `php-lint` — runs `php -l` on all `.php` files under `public/`, `app/`, `database/` (excluding `archive/`)
  2. `db-scripts` — starts MySQL 8 service, loads `database/schema.sql`

### Run Logs Evidence

| Run | Status | Notes |
|-----|--------|-------|
| #1 | ❌ Failed | PR #7 opened — `db-scripts` failed (schema.sql not yet merged) |
| #2 | ❌ Failed | Still failing — MySQL not ready |
| #3 | ❌ Failed | Still failing |
| #4 | ✅ Passed | After fix `e0fd2dc` ("ci: wait for MySQL TCP readiness before loading schema") |
| #5 | ✅ Passed | PR #7 merged to develop |
| #6 | ✅ Passed | PR #8 (SRS v0.2) merged |
| #7 | ✅ Passed | PR #9 (scm templates) merged |

**Actions tab:** https://github.com/KaHood-SCM/KaHood-SCM/actions

**Key evidence:** Failed runs #1–#3 retained as proof that pipeline caught a real problem (schema not ready); fix by Lead Developer (`e0fd2dc`) turned workflow green.

### Screenshots Captured

- `B4_actions_list.png` — Actions tab listing all runs (failed + green)
- `B4_ci_failed_run1.png` — Failed run #1 expanded (db-scripts error)
- `B4_ci_green_run4.png` — Green run #4 expanded (success output)
- `B4_pr7_checks_green.png` — PR #7 page showing "All checks have passed"

## Part A — Test Items (QA Contribution)

### Test Cases (KH-TST-001)

- **File:** `tests/Test_Cases.md`
- **Coverage:** 34 test cases
  - 20 Functional Requirements (TC-001 to TC-020)
  - 8 Non-Functional Requirements (TC-NFR-001 to TC-NFR-008)
  - 6 Data Requirements (TC-DR-001 to TC-DR-006)

### Automated Test Run

- **Command:** `php tests/functional/syntax.php`
- **Result:** `PASS: 75 PHP files have valid syntax.`
- **CI job:** `php-lint` in `KaHood CI` — green

## Part B — Verification Evidence (QA Contribution)

### CR-001 (Login session bug)

- **Issue:** #13
- **Type:** Critical defect
- **Affected CI:** KH-SRC-001 (`public/admin/login_act.php`)
- **Root cause:** `$_SESSION['user'] = $username;` — undefined variable `$username` (should be `$userName`)
- **Status:** Submitted 17 Dec 2026, pending PM approval (Tier 1)

### Regression Testing

- **Log:** `docs/qa/Regression_Log.md`
- **Status:** Pending — no CR merged yet

### Verified Moves

- **Status:** Pending — CR-001 not yet approved/merged

## Summary for Cuna

- Pipeline: 2 jobs (php-lint, db-scripts), 3 failed runs retained, 4 green runs
- Tests: 34 test cases + syntax PASS (75 files)
- CR-001 submitted, pending approval
- Regression log and verification pending CR merge
- Baseline tag `v1.0.0-prod` pending by CM (Aiman)
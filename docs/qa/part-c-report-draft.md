\# Part C Report — QA Lead Section (Draft)



\*\*Author:\*\* Muhammad Aliff Hazran bin Zaidi (QA Lead)

\*\*Date:\*\* 17 December 2026



\## C2: Pipeline Configuration and Run Logs



\### CI Workflow Configuration (KH-CFG-003)

\- File: `.github/workflows/ci.yml`

\- Trigger: `pull\_request` (develop, main), `push` (develop)

\- Jobs:

&#x20; - `php-lint`: PHP syntax check for all PHP files under `public/`, `app/`, `database/` (excluding `archive/`)

&#x20; - `db-scripts`: Load `database/schema.sql` into MySQL 8 to verify schema



\### Run Logs Evidence

\- Failed runs #1–#3: `db-scripts` failed because `schema.sql` had not merged to `develop`

\- Fix commit `e0fd2dc`: "ci: wait for MySQL TCP readiness before loading schema"

\- Green runs #4–#7: all checks pass after fix

\- Actions tab: https://github.com/KaHood-SCM/KaHood-SCM/actions



\### Screenshots

\- Actions tab listing runs (green + failed)

\- One run opened with steps expanded (PHP lint + MySQL output)

\- PR page showing "All checks have passed"



\## Part A Test Items

\- Test cases: `tests/Test\_Cases.md` (34 cases: 20 FR, 8 NFR, 6 DR)

\- Syntax test: `php tests/functional/syntax.php` → PASS: 75 PHP files

\- CI workflow: green on develop



\## Part B Verification

\- Regression log: `docs/qa/Regression\_Log.md`

\- Verified moves: TBD after CR merge


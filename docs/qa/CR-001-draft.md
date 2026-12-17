\# CR-001 Draft (untuk submit bila v1.0.0-prod frozen)



\*\*CR ID:\*\* CR-001

\*\*Requester:\*\* Muhammad Aliff Hazran bin Zaidi (QA Lead)

\*\*Date:\*\* 2026-12-10

\*\*Type:\*\* Critical defect

\*\*Priority:\*\* Critical



\*\*Affected CIs:\*\*

\- KH-SRC-001 (Login module) v1.0 — `public/admin/login\_act.php` (atau path actual)

\- KH-TST-001 (Test cases) v0.1 — `tests/Test\_Cases.md`



\*\*Description:\*\*

Login succeeds but `$\_SESSION\['user']` is set to undefined variable `$username` (lowercase n) instead of `$userName` (camelCase). After successful login, `$\_SESSION\['user']` is null, breaking any code that checks this session variable for authentication.



Steps to reproduce:

1\. Login as valid admin (e.g. `admin` / password)

2\. Login redirects to `dashboard.php` successfully

3\. Check `$\_SESSION\['user']` — it is null (undefined variable)

4\. Any protected page checking `$\_SESSION\['user']` will fail



\*\*Justification:\*\*

Breaks FR-001 (authentication) — session variable is null after login. Affects protected function access. Critical defect per Change Control Policy Tier 1 (PM approve).


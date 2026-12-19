# KaHood Tracker - SCM Project

## Project Information
- Course: Software Configuration Management
- Course Code: DEQ3093
- Assessment: Group Assignment 1
- Project: KaHood Tracker

## Repository Structure
- .github/ - Issue templates and CI/CD workflows
- public/ - Web pages and assets
- app/ - Application logic
- config/ - System configuration
- database/ - Database scripts
- tests/ - Software testing
- docs/ - Project and SCM documentation
- archive/ - Legacy files and prototypes
- evidence/ - Assignment evidence

## System Library Architecture
- Dynamic Library: Feature and task branches
- Controlled Library: develop branch
- Static Library: main branch and baseline tags

## Run Locally

Requires PHP 8.2+ with `mysqli`, `dom`, `mbstring` and `iconv`, Composer and a MySQL-compatible server.
Run `composer install` from the project root to install the locked PDF dependencies.

1. Create an empty `kahoodtracker` database, import `database/schema.sql`, then
   optionally `database/seed.sql` for stores, menu items and orders from the
   original development and testing period. KaHood Tracker was never used in
   production. The seed replaces the original logins with local demo accounts:
   - System administrator (`/dev/login.php`): `demo_admin` / `demo-admin-only`
   - Cashier (`/admin/login.php`): `cashier1@example.com` / `demo-cashier-only`
2. Copy `database/connect.example.php` to `database/connect.php` and adjust
   the credentials. `connect.php` is git-ignored and must never be committed.
3. Start the server from the project root:

```sh
php -S localhost:8000 -t public
```

Open `http://localhost:8000/` for the tracker, `/admin/login.php` for the admin
area, or `/dev/login.php` for the developer area. Use `public/` as the web
server's document root.

In **Order Tracker**, check order numbers and choose **Export PDF**. Selections
persist across filters. Reports include up to 100 orders and 250 item rows.
Totals include cancelled lines, just like the tracker.

## Tests

Syntax check of every PHP file (no database needed):

```sh
php tests/functional/syntax.php
```

With the local server running and the original seed loaded, run
`python3 tests/functional/order_report.py 8000` in a Python environment with
`pypdf` installed. This signs in as two demo cashiers and reads downloaded PDFs.

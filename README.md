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

Requires PHP 8 or newer with `mysqli`, and a MySQL-compatible server.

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

## Tests

Syntax check of every PHP file (no database needed):

```sh
php tests/functional/syntax.php
```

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

## Run the Skeleton

Requires PHP 8 or newer. Start the server from the project root:

```sh
php -S localhost:8000 -t public
```

Open `http://localhost:8000/`. The placeholder homepage runs without a
database; `.env.example` shows sample MySQL settings for the implementation stage.

Run the homepage smoke test:

```sh
php tests/functional/homepage.php
```

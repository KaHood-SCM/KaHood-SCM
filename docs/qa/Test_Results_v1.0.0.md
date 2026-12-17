# Test Results — v1.0.0

**Document ID:** KH-TST-002  
**Date:** 17 December 2026  
**Commit:** b305e23 (develop)  
**Environment:** PHP 8.x, MySQL 8  
**Tester:** Muhammad Aliff Hazran bin Zaidi (QA Lead)  
**Status:** Partial — automated tests complete, manual tests pending v1.0.0-prod tag

## Automated Tests — COMPLETE

| Test | Command | Result |
|------|---------|--------|
| PHP syntax lint | `php tests/functional/syntax.php` | **PASS** — 75 PHP files valid syntax |
| CI `php-lint` job | GitHub Actions `KaHood CI` | **PASS** (run #5, #6, #7) |
| CI `db-scripts` job | GitHub Actions `KaHood CI` | **PASS** after fix `e0fd2dc` |

## Manual Test Cases — PENDING

| TC ID | Requirement | Result | Notes |
|-------|-------------|--------|-------|
| TC-001 to TC-020 | FR-001 to FR-020 | Pending | Tunggu tag v1.0.0-prod |
| TC-NFR-001 to TC-NFR-008 | NFR-001 to NFR-008 | Pending | Tunggu tag v1.0.0-prod |
| TC-DR-001 to TC-DR-006 | DR-001 to DR-006 | Pending | Tunggu tag v1.0.0-prod |

## Known Issues

- **CR-001 (Issue #13):** Login session variable `$username` undefined — Critical defect against FR-001. Submitted 17 Dec 2026, pending PM approval.

## Notes

- Syntax test PASS: 75 PHP files valid syntax
- CI workflow `KaHood CI` hijau selepas fix MySQL TCP readiness (`e0fd2dc`)
- Failed runs #1–#3 kekal dalam Actions tab sebagai evidence (jangan padam)
- Manual testing akan dijalankan selepas Aiman tag `v1.0.0-prod`
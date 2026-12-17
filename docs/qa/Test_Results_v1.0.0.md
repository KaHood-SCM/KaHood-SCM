\# Test Results — v1.0.0



\*\*Document ID:\*\* KH-TST-002  

\*\*Date:\*\* 17 December 2026  

\*\*Commit:\*\* TBD  

\*\*Environment:\*\* PHP 8.x, MySQL 8  

\*\*Tester:\*\* Muhammad Aliff Hazran bin Zaidi (QA Lead)



\## Automated Tests

| Test | Command | Result |

|------|---------|--------|

| PHP syntax lint | `php tests/functional/syntax.php` | PASS — 75 PHP files valid syntax |

| CI workflow `php-lint` | GitHub Actions `KaHood CI` | PASS (run #5, #6, #7) |

| CI workflow `db-scripts` | GitHub Actions `KaHood CI` | PASS after fix `e0fd2dc` |



\## Manual Test Cases

| TC ID | Requirement | Result | Notes |

|-------|-------------|--------|-------|

| TC-001 | FR-001 | TBD | |

| TC-002 | FR-002 | TBD | |

| TC-003 | FR-003 | TBD | |

| TC-004 | FR-004 | TBD | |

| TC-005 | FR-005 | TBD | |

| TC-006 | FR-006 | TBD | |

| TC-007 | FR-007 | TBD | |

| TC-008 | FR-008 | TBD | |

| TC-009 | FR-009 | TBD | |

| TC-010 | FR-010 | TBD | |

| TC-011 | FR-011 | TBD | |

| TC-012 | FR-012 | TBD | |

| TC-013 | FR-013 | TBD | |

| TC-014 | FR-014 | TBD | |

| TC-015 | FR-015 | TBD | |

| TC-016 | FR-016 | TBD | |

| TC-017 | FR-017 | TBD | |

| TC-018 | FR-018 | TBD | |

| TC-019 | FR-019 | TBD | |

| TC-020 | FR-020 | TBD | |



\## Summary

\- \*\*Automated tests:\*\* PASS (syntax + CI)

\- \*\*Manual test cases:\*\* TBD — pending product baseline tag

\- \*\*Known issues:\*\* TBD



\## Notes

\- Syntax test PASS: 75 PHP files valid syntax

\- CI workflow `KaHood CI` hijau selepas fix MySQL TCP readiness (`e0fd2dc`)

\- Failed runs #1–#3 kekal dalam Actions tab sebagai evidence (jangan padam)

\- Manual testing akan dijalankan selepas Aiman tag `v1.0.0-prod`


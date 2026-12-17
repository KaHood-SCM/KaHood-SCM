# KaHood Tracker — Test Cases

**Document ID:** KH-TST-001  
**Version:** 0.1 (Draft)  
**Date:** 17 December 2026  
**Author:** Muhammad Aliff Hazran bin Zaidi (QA Lead)  
**Status:** Draft — pending code baseline v1.0.0

## Test Case Specification

| TC ID | Requirement | Module | Steps / input | Expected result | Added by |
|-------|-------------|--------|---------------|-----------------|----------|
| TC-001 | FR-001 | Authentication | Login sebagai store admin dengan kredential valid | Akses ke admin dashboard | v1.0.0 |
| TC-002 | FR-002 | Authentication | Logout sebagai store admin | Session tamat, protected page perlu login semula | v1.0.0 |
| TC-003 | FR-003 | Customer menu | Buka `menu.php` sebagai customer | Menu item dipaparkan | v1.0.0 |
| TC-004 | FR-004 | Order management | Store admin cipta order baru | Order record dicipta dengan ID | v1.0.0 |
| TC-005 | FR-005 | Order management | Store admin update status order | Status berubah dan dipaparkan | v1.0.0 |
| TC-006 | FR-006 | Order tracking | Customer masukkan order reference valid | Status order dipaparkan | v1.0.0 |
| TC-007 | FR-007 | Order tracking | Customer cancel eligible order | Order cancelled | v1.0.0 |
| TC-008 | FR-008 | Menu management | Store admin add/update/remove menu item | Perubahan disimpan | v1.0.0 |
| TC-009 | FR-009 | Category management | Store admin manage food categories | Operasi berjaya | v1.0.0 |
| TC-010 | FR-010 | Store management | System admin manage store records | Operasi berjaya | v1.0.0 |
| TC-011 | FR-011 | Authentication | Login dengan invalid credentials | Ditolak, protected page tak boleh akses | v1.0.0 |
| TC-012 | FR-012 | System administration | System admin login | Akses ke protected functions | v1.0.0 |
| TC-013 | FR-013 | Cart management | Store admin add item ke cart | Item ditambah dengan quantity | v1.0.0 |
| TC-014 | FR-014 | Cart management | Update quantity, remove item, clear cart | Cart contents berubah | v1.0.0 |
| TC-015 | FR-015 | Checkout | Submit valid cart sebagai order | Order record dicipta | v1.0.0 |
| TC-016 | FR-016 | Order management | Store admin view orders | Order dipaparkan, order store lain tak nampak | v1.0.0 |
| TC-017 | FR-017 | Store profile | Store admin update profile | Profile disimpan | v1.0.0 |
| TC-018 | FR-018 | Order tracking | Customer submit invalid order reference | Response understandable, tak expose order lain | v1.0.0 |
| TC-019 | FR-019 | System administration | System admin logout | Session tamat | v1.0.0 |
| TC-020 | FR-020 | Order feedback | Customer submit rating (if confirmed) | Rating direkod | v1.0.0 |
| TC-NFR-001 | NFR-001 | Security | Akses protected function tanpa session | Access denied | v1.0.0 |
| TC-NFR-002 | NFR-002 | Performance | 30 requests menu & tracking | 95% within 3 seconds | v1.0.0 |
| TC-NFR-003 | NFR-003 | Usability | Login attempt, order submission, status change | Feedback understandable | v1.0.0 |
| TC-NFR-004 | NFR-004 | Compatibility | Smoke tests on Chrome & Edge | Essential workflows berfungsi | v1.0.0 |
| TC-NFR-005 | NFR-005 | Maintainability | Identify modules & reproduce setup | Modules identifiable, setup reproducible | v1.0.0 |
| TC-NFR-006 | NFR-006 | Data integrity | Valid & invalid operations | Data konsisten, invalid ditolak | v1.0.0 |
| TC-NFR-007 | NFR-007 | Reliability | Submit invalid/incomplete data | Takde unintended persistent change | v1.0.0 |
| TC-NFR-008 | NFR-008 | Confidentiality | Review public repo & unauthorized access | Secrets tak exposed | v1.0.0 |
| TC-DR-001 | DR-001 | Data | Check admin & store records | Data maintained | v1.0.0 |
| TC-DR-002 | DR-002 | Data | Check menu & categories | Data maintained | v1.0.0 |
| TC-DR-003 | DR-003 | Data | Check orders & order items | Data maintained | v1.0.0 |
| TC-DR-004 | DR-004 | Data | Check store profile | Data maintained | v1.0.0 |
| TC-DR-005 | DR-005 | Data | Check data consistency | Valid relationships preserved | v1.0.0 |
| TC-DR-006 | DR-006 | Data | Check test data | Sample data authorized, no live credentials | v1.0.0 |
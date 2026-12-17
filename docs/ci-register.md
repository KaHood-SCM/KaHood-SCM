# Configuration Item (CI) Register

**Project:** KaHood Tracker
**Prepared by:** Nur Izatul Wadiah Binti Tamin
**Role:** Configuration Manager (CM)
**Document Version:** 0.1
**Status:** Draft

## 1. Purpose

This register identifies and tracks the configuration items of the
KaHood Tracker project throughout the software development lifecycle.

## 2. Naming Convention

Format: KH-[TYPE]-[NNN]

- KH: KaHood Tracker
- TYPE: Configuration item category
- NNN: Three-digit unique number

| Type | Description |
|---|---|
| REQ | Requirement Document |
| DES | Design Document |
| SRC | Source Code |
| DB | Database Script |
| CFG | Configuration File |
| TST | Testing Document |
| DOC | Project Documentation |

## 3. Versioning Convention

- 0.1: Initial draft
- 1.0: First approved baseline
- 1.1: Approved minor change
- 2.0: Major change

Product baseline tags:

- v1.0.0-req: Requirement Baseline
- v1.0.0-des: Design Baseline
- v1.0.0-prod: Product Baseline
- v1.1.0: Updated Product Release

## 4. Configuration Item Register

| CI ID | Name | Path | Owner | Target Baseline | v1.0.0 | v1.1.0 (CR) | Status | Last Commit |
|---|---|---|---|---|---|---|---|---|
| KH-REQ-001 | Software Requirements Specification | docs/requirements/SRS.md | PM | req | - | - | Draft | - |
| KH-DES-001 | System Architecture Diagram | docs/design/architecture.png | PM | des | - | - | Draft | - |
| KH-DES-002 | Entity Relationship Diagram | docs/design/ERD.png | Developer | des | - | - | Draft | - |
| KH-DES-003 | Use Case Diagram | docs/design/use_case.png | QA | des | - | - | Draft | - |
| KH-DES-004 | Software Design Description | docs/design/SDD.md | PM | des | - | - | Draft | - |
| KH-SRC-001 | Homepage | public/index.php | Developer | prod | - | - | Draft | - |
| KH-SRC-002 | Menu Module | public/menu.php | Developer | prod | - | - | Draft | - |
| KH-SRC-003 | Order Submission Module | public/insert.php | Developer | prod | - | - | Draft | - |
| KH-SRC-004 | Order Tracking Module | public/tracking.php | Developer | prod | - | - | Draft | - |
| KH-SRC-005 | Order Cancellation Module | public/tracking_cancel.php | Developer | prod | - | - | Draft | - |
| KH-DB-001 | Database Schema | database/schema.sql | Developer | prod | - | - | Draft | - |
| KH-CFG-001 | Database Configuration | config/database.php | Developer | prod | - | - | Draft | - |
| KH-CFG-002 | Environment Configuration | .env.example | Developer | prod | - | - | Draft | - |
| KH-CFG-003 | CI/CD Workflow | .github/workflows/ci.yml | QA | prod | - | - | Draft | - |
| KH-CFG-004 | Change Request Template | .github/ISSUE_TEMPLATE/change_request.yml | CM | prod | - | - | Draft | - |
| KH-DOC-001 | Pull Request Template | .github/pull_request_template.md | CM | prod | - | - | Draft | - |
| KH-TST-001 | Test Case Specification | docs/qa/test-cases.md | QA | prod | - | - | Draft | - |
| KH-TST-002 | Test Results | docs/qa/test-results.md | QA | prod | - | - | Draft | - |

## 5. Configuration Item Status

| Status | Description |
|---|---|
| Draft | Planned or under development; not yet baselined |
| Baselined | Formally approved and included in a baseline |
| Changed | Modified through an approved change request |
| New | Newly introduced after the initial baseline |

## 6. Maintenance Rules

- Every configuration item must have a unique CI ID.
- Every approved change must be recorded in this register.
- CI versions must be updated after approved changes.
- The latest commit hash must be recorded for traceability.
- The Configuration Manager is responsible for maintaining this register.

## 7. Revision History

| Version | Description | Author |
|---|---|---|
| 0.1 | Initial draft of CI Register | Configuration Manager |

## 8. Notes

This register is an initial draft. Proposed file paths and owners
will be confirmed as team members complete their deliverables.

Baseline versions, change request references and commit hashes
will be updated after verification and formal approval.

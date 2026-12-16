# KaHood-SCM Change Control Policy

## Document Information

| Attribute | Details |
|---|---|
| Document ID | KH-POL-001 |
| Version | 0.1 |
| Document Owner | Configuration Manager |
| Approval Authority | Project Manager and CCB |
| Status | Draft |

## 1. Purpose

The purpose of this policy is to ensure that all changes to the
KaHood Tracker system are systematically identified, evaluated,
authorized, implemented and verified.

## 2. Scope

This policy applies to all project members and Configuration Items,
including:

- Source code
- Requirements documents
- Design documents
- Database configurations
- Test documents
- CI/CD pipeline configurations

## 3. Roles and Responsibilities

| Role | Responsibility |
|---|---|
| Project Manager | Approves minor changes |
| Configuration Manager | Maintains configuration records and baselines |
| Lead Developer | Implements approved changes |
| QA Lead | Tests and verifies changes |
| CCB | Evaluates and approves high-impact changes |

## 4. Approval Authority

### Tier 1: Project Manager Approval

Minor changes with low risk and minimal impact.

### Tier 2: Configuration Control Board Approval

Changes involving significant functionality, resources,
security or architectural modifications.

## 5. Change Control Procedure

1. Submit a change request through GitHub Issues.
2. Perform impact analysis.
3. Determine the approval tier.
4. Obtain formal approval.
5. Create a dedicated working branch.
6. Implement the approved change.
7. Submit a pull request.
8. Conduct peer review and testing.
9. Merge approved changes.
10. Update configuration records and close the request.

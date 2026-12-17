# Software Requirements Specification (SRS)
## KaHood Tracker System

> **Document status: Draft — not yet approved or baselined.**
>
> This specification describes the intended requirements of the existing KaHood Tracker system for the SCM assignment. The draft is based on an inspection of the original repository structure and database connection file, not a complete execution or functional audit. All requirements, user permissions, acceptance criteria and source mappings must be confirmed by the project team before approval.

## Document Control

| Attribute | Details |
| --- | --- |
| Project | KaHood-SCM |
| System | KaHood Tracker |
| Document ID | KH-SRS-001 |
| Configuration Item ID | To be assigned or confirmed in the CI Register |
| Version | 0.1 |
| Date | 17 December 2026 |
| Prepared by | Project Manager |
| Document custodian | Configuration Manager |
| Approval authority | Project Manager, following team review |
| Status | Draft |
| Target product baseline | v1.0.0 |
| Planned requirement baseline tag | v1.0.0-req |

### Revision History

| Version | Date | Author / role | Description | Status |
| --- | --- | --- | --- | --- |
| 0.1 | 17 December 2026 | Project Manager (draft for review) | Initial SRS draft based on the existing KaHood Tracker project | Draft |

### Review and Approval

| Role | Review responsibility | Name | Decision | Date |
| --- | --- | --- | --- | --- |
| Project Manager | Scope, completeness and approval | TBD | Pending | TBD |
| Configuration Manager | Identification, versioning and baseline consistency | TBD | Pending | TBD |
| Lead Developer / System-Security Architect | Technical accuracy and feasibility | TBD | Pending | TBD |
| QA Lead | Verifiability, completeness and testability | TBD | Pending | TBD |

Record actual review decisions, names, dates and the approval evidence in GitHub before updating the document to version 1.0. The role combination shown is a suggestion for a four-member team and should match the final approved role assignment.

---

## Table of Contents

1. [Introduction](#1-introduction)
2. [Overall Description](#2-overall-description)
3. [User Requirements](#3-user-requirements)
4. [External Interface Requirements](#4-external-interface-requirements)
5. [Functional Requirements](#5-functional-requirements)
6. [Non-Functional Requirements](#6-non-functional-requirements)
7. [Data Requirements](#7-data-requirements)
8. [Requirements Traceability Matrix](#8-requirements-traceability-matrix)
9. [Acceptance and Baseline Management](#9-acceptance-and-baseline-management)
10. [Open Items for Review](#10-open-items-for-review)
11. [References](#11-references)

---

## 1. Introduction

### 1.1 Purpose

This Software Requirements Specification (SRS) defines the intended functional, non-functional, user and interface requirements of the KaHood Tracker system. It establishes a common reference for the project team, supports software design and verification and provides the basis for the formal Requirement Baseline managed under Software Configuration Management (SCM).

The document enables the team to evaluate proposed changes against an agreed system scope, identify affected requirements and Configuration Items, and maintain traceability between requirements, implementation, testing and releases.

### 1.2 Scope

KaHood Tracker is a web-based food ordering and order tracking management system. It is intended to facilitate menu browsing and order tracking for customers, order and menu management for store administrators, and store-related management for system administrators.

The scope of this specification is the initial existing application to be reviewed and frozen as product baseline v1.0.0. It does not authorize new features or claim that all requirements have already been implemented correctly.

**Within scope (subject to team verification):**

- Customer access to menus and order tracking.
- Customer cancellation of eligible orders and order-related feedback, where supported.
- Store administrator authentication and logout.
- Order creation, cart management, checkout and order status updates.
- Food menu, category and store profile management.
- System administrator authentication and store management.
- Database access and configuration required to operate the application.

**Outside the initial baseline scope:**

- New PDF order report export capability (a possible CR-002 enhancement).
- Complete online payment gateway integration.
- Native mobile application development.
- Migration to a different software framework or a Node.js backend.
- Any new feature or material alteration not approved through the Change Control Policy.

The presence of existing order QR or store QR files does not establish the exact QR functionality. Confirm the existing behavior separately; only genuinely new functionality may be proposed through a change request.

### 1.3 Intended Audience

- Project Manager (PM)
- Configuration Manager (CM)
- Lead Developer
- QA Lead
- System / Security Architect or the member assigned this responsibility
- Project stakeholders and the course lecturer

### 1.4 Definitions and Abbreviations

| Term | Definition |
| --- | --- |
| SRS | Software Requirements Specification |
| SCM | Software Configuration Management |
| CI | Configuration Item |
| CR | Change Request |
| CCB | Configuration Control Board |
| CSA | Configuration Status Accounting |
| FR | Functional Requirement |
| NFR | Non-Functional Requirement |
| UR | User Requirement |
| DR | Data Requirement |
| QA | Quality Assurance |
| TC | Test Case |
| PHP | Server-side programming language used by KaHood Tracker |
| MySQL | Database technology compatible with the observed mysqli connection |
| Requirement Baseline | Formally reviewed and approved set of requirements used as the controlled reference for subsequent changes |
| TBD | To be determined and confirmed by the project team |

## 2. Overall Description

### 2.1 Product Perspective

KaHood Tracker is an existing web application using PHP for server-side processing, HTML/CSS for the user interface, JavaScript for browser-side behavior, and a MySQL-compatible relational database. The original repository contains separate customer-facing PHP files, an `admin/` module, a `dev/` module, shared components, and database files.

The application is accessed through a web browser. A PHP-compatible web server processes requests and communicates with the database for persistent data. The original `database/connect.php` uses PHP's `mysqli` interface.

Git and GitHub are used by the project team for configuration management, version control and collaborative development. They are not required by the end user to operate the application. Node.js is not established as a runtime dependency of the existing PHP application.

### 2.2 Product Functions

| Function group | Intended function |
| --- | --- |
| Customer access | Browse menus, track orders and perform supported order-related actions |
| Authentication | Allow authorized administrators to access protected functions |
| Order management | Create orders, manage a cart, complete order submission and update order status |
| Menu management | Manage food items and categories |
| Store profile management | View and maintain store profile information and related supported settings |
| System administration | Manage store records and administrator access |
| Data management | Persist and retrieve application records using a relational database |

### 2.3 User Classes and Characteristics

| User class | Description | Expected access |
| --- | --- | --- |
| Customer | A person who uses the customer-facing functionality to browse menus or track an order | Public customer functions and authorized order-specific actions |
| Store Administrator | A person responsible for operating a food store within the application | Authenticated access to the store's order, menu, category and profile functions |
| System Administrator | A person responsible for the system-level store management functions | Authenticated access to authorized system administration functions |

The name System Administrator is used provisionally for the role suggested by the original `dev/` module. Confirm role names, access boundaries, account types and login mechanisms with the original developer.

### 2.4 Operating Environment

| Component | Requirement / assumption |
| --- | --- |
| Client | Supported web browser on a desktop or mobile-capable device, subject to validation |
| Server | PHP-compatible web server |
| Server runtime | PHP with the mysqli extension enabled; compatible version to be confirmed |
| Database | MySQL or compatible MariaDB version; exact version and compatibility to be confirmed |
| Local development | XAMPP or Laragon, or another agreed PHP/MySQL environment |
| Version control | Git and GitHub for project members |

### 2.5 Design and Implementation Constraints

- The initial project shall retain the existing PHP-based architecture unless a change is separately approved.
- The system shall use the approved database schema as the basis for storing information.
- Database credentials and other sensitive environment-specific values shall not be committed to the public repository.
- Any changes to approved requirements, architecture, database schema or other baseline items shall follow the project's Change Control Policy.
- Supported runtime versions, database setup and dependencies shall be documented to enable consistent local testing.

### 2.6 Assumptions and Dependencies

- The PHP server and database are reachable and appropriately configured.
- Required test accounts and representative, non-sensitive sample data are available.
- Users have access to a compatible browser and network connection when required.
- The original developer or a team member familiar with the system can confirm the behavior of ambiguous or undocumented modules.
- Any local files excluded by the existing .gitignore are supplied or safely replaced where required for testing.

## 3. User Requirements

The following user requirements express stakeholder needs in non-technical language. They are candidates for review and approval.

| ID | Stakeholder | User requirement |
| --- | --- | --- |
| UR-001 | Customer | I need to view the food menus offered by available stores. |
| UR-002 | Customer | I need to locate my order and monitor its current status. |
| UR-003 | Customer | I need to perform the order-related actions that are available to me, subject to order eligibility and authorization. |
| UR-004 | Store Administrator | I need secure access to store administration functions. |
| UR-005 | Store Administrator | I need to create, manage and update customer orders. |
| UR-006 | Store Administrator | I need to maintain my store's menu, food categories and profile information. |
| UR-007 | System Administrator | I need to manage authorized store records through the system administration functions. |
| UR-008 | All users | I need a reliable, understandable system that protects information and preserves correct order records. |

## 4. External Interface Requirements

### 4.1 User Interfaces

| Interface | Intended content or interaction |
| --- | --- |
| Customer home and menu pages | Navigation and food menu information |
| Order tracking page | Order identifier input, current order information and supported order actions |
| Store administrator login page | Authentication input and login feedback |
| Store administrator dashboard | Access to order, menu and store operations |
| Order management interface | Cart, checkout, order details and order status controls |
| Store profile interface | Supported profile and menu editing controls |
| System administration interface | Authentication, dashboard and store-management controls |

The precise layout and visual design belong to the approved design documentation (SDD), not this requirements specification.

### 4.2 Software Interfaces

- The system shall exchange application data with the configured MySQL-compatible database through the server-side PHP application.
- The client-facing application shall communicate with the server through HTTP requests (HTTPS in an appropriately configured deployed environment).
- The software shall handle responses from any supported asynchronous order status updates without compromising the consistency of order information.

No external payment or reporting-service integration is assumed as part of the initial baseline.

### 4.3 Hardware and Communication Interfaces

The initial application does not require dedicated hardware beyond its hosting environment and a user device capable of running a supported web browser. Confirm any QR display, scanning or audio-related requirements against the existing application before baselining them.

## 5. Functional Requirements

Each functional requirement has a unique ID and a proposed acceptance criterion. The word **shall** defines the intended behavior once approved. The criteria below are not completed test results.

Priorities: **High** = essential core behavior; **Medium** = supporting behavior. All priorities are provisional and shall be reviewed by the team.

| ID | Module | Requirement | Priority | Proposed acceptance criterion |
| --- | --- | --- | --- | --- |
| FR-001 | Authentication | The system shall allow an authorized store administrator to log in using valid credentials. | High | A valid test account gains access to its permitted administrator functions. |
| FR-002 | Authentication | The system shall allow an authenticated store administrator to log out. | High | Logout terminates the authenticated session and protected pages require authentication again. |
| FR-003 | Customer menu | The system shall allow customers to view available food menu information. | High | A stored test menu item is displayed in the relevant customer menu. |
| FR-004 | Order management | The system shall allow authorized store administrators to create new orders. | High | A valid new order is submitted and assigned an identifiable order record. |
| FR-005 | Order management | The system shall allow an authorized store administrator to update the status of an order belonging to the administrator's permitted store. | High | An allowed status change is saved and displayed in the relevant order views. |
| FR-006 | Order tracking | The system shall allow customers to retrieve and view the current status of an order through the supported tracking mechanism. | High | With a valid test order reference, the displayed status matches the stored order status. |
| FR-007 | Order tracking | The system shall allow a customer to cancel an eligible order, subject to the approved cancellation and authorization rules. | Medium | An eligible order is cancelled; an ineligible or unauthorized cancellation is refused. |
| FR-008 | Menu management | The system shall allow authorized store administrators to add, update and remove permitted food menu items. | High | Menu changes are stored and reflected in subsequent applicable views. |
| FR-009 | Category management | The system shall allow authorized store administrators to manage food categories according to supported operations. | Medium | Each approved category operation produces the expected persistent result. |
| FR-010 | Store management | The system shall allow authorized system administrators to manage store records. | High | Permitted store creation, viewing, update and removal operations behave according to agreed business rules. |
| FR-011 | Authentication | The system shall reject invalid store administrator credentials without granting an authenticated session. | High | Invalid credentials are rejected and protected administrator functions remain inaccessible. |
| FR-012 | System administration | The system shall authenticate authorized system administrators before allowing access to protected system administration functions. | High | A valid privileged test account gains permitted access; invalid or unauthorized access is rejected. |
| FR-013 | Cart management | The system shall allow authorized store administrators to add items to an order cart. | High | A selected item is added and displayed with the expected quantity. |
| FR-014 | Cart management | The system shall allow authorized store administrators to update item quantities, remove individual items and clear the cart. | High | Each supported modification produces the expected cart contents and values. |
| FR-015 | Checkout | The system shall allow authorized store administrators to submit a valid cart as an order through the supported checkout procedure. | High | A valid checkout creates the expected order record and displays a successful submission outcome. |
| FR-016 | Order management | The system shall allow authorized store administrators to view and retrieve orders belonging to their permitted store. | High | Authorized test orders can be viewed; orders outside the permitted store are not disclosed. |
| FR-017 | Store profile | The system shall allow authorized store administrators to view and update supported store profile information. | Medium | A valid profile update is saved and shown when the profile is reloaded. |
| FR-018 | Order tracking | The system shall provide an appropriate response when a customer submits an invalid or unavailable order reference. | High | An invalid reference does not expose another order and returns an understandable response. |
| FR-019 | System administration | The system shall allow authenticated system administrators to log out. | High | Logging out terminates the privileged session and blocks subsequent protected access without reauthentication. |
| FR-020 | Order feedback | If the existing order rating function is confirmed, the system shall allow authorized submission of an eligible order rating according to the approved rating rules. | Medium | An eligible rating is recorded once or according to confirmed rules; an invalid submission is refused. |

FR-007, FR-009, FR-010 and FR-020 require particular confirmation of the application's supported operations and business rules. FR-020 is conditional pending inspection of the existing `tracking_star.php` behavior: confirm, revise or remove it before formal approval.

## 6. Non-Functional Requirements

The following quality requirements define proposed acceptance targets. Security and data-integrity outcomes may be intended requirements even if the current system fails them; report actual failures in QA records. Numeric performance and browser compatibility targets must be agreed and tested, not claimed as existing capabilities.

| ID | Quality attribute | Requirement | Proposed verification / acceptance criterion |
| --- | --- | --- | --- |
| NFR-001 | Security | Protected administration functions shall require valid authentication and appropriate authorization. | Attempt protected access without an authenticated session and using an unauthorized test role; access shall be denied. |
| NFR-002 | Performance | Under the agreed normal load and test environment, at least 95% of sampled menu and tracking page requests shall complete within three seconds. | Run at least 30 representative requests under a documented test environment, dataset and load; verify the proposed threshold. |
| NFR-003 | Usability | The system shall provide understandable feedback after login attempts, order submissions, status changes and failed user actions. | QA verifies that the relevant success and failure flows communicate their outcomes clearly. |
| NFR-004 | Compatibility | The system shall support the agreed versions of Chrome and Microsoft Edge for essential workflows. | Execute the authentication, menu and order tracking smoke tests on the recorded supported browser versions. |
| NFR-005 | Maintainability | The system shall have identifiable application modules and documented environment setup and database schema. | A team member can identify the relevant modules and reproduce the test setup using the approved installation documentation. |
| NFR-006 | Data integrity | Order creation, checkout and status updates shall preserve consistent stored order information and reject invalid operations. | Inspect affected test records after valid and invalid operations; verify expected data and relationships. |
| NFR-007 | Reliability | The system shall prevent unintended order creation or modification when required input is absent or invalid. | Submit invalid or incomplete data and confirm that no unintended persistent change occurs. |
| NFR-008 | Confidentiality | Credentials, environment-specific secrets and non-authorized personal or order information shall not be exposed through normal user functions or the public source repository. | Review the approved public repository and exercise unauthorized access tests using non-sensitive sample data. |

The three-second target, 95% threshold and browser selection are suggested for the team's small-scale test plan. Adjust them before approval if requirements elicitation or an initial measurement indicates that another target is more appropriate.

## 7. Data Requirements

The initial data model must be verified against the approved database schema and ERD. The entities below describe expected logical data rather than asserting exact table names, column names, foreign keys or storage types.

| ID | Data group | Requirement |
| --- | --- | --- |
| DR-001 | Administrator and store records | The system shall maintain the data necessary to identify authorized administrators and their permitted stores. |
| DR-002 | Menu and categories | The system shall maintain food menu items and their associated store and category information where applicable. |
| DR-003 | Orders and order items | The system shall maintain identifiable orders, relevant order items, order status and information needed for order processing. |
| DR-004 | Store profile | The system shall maintain the supported store profile information required by the store management module. |
| DR-005 | Data consistency | The system shall preserve valid relationships between applicable store, menu and order records and apply the approved rules when records are modified or removed. |
| DR-006 | Test data | The test environment shall use authorized, representative sample data without exposing live customer data or real credentials. |

Exact fields, constraints, identifiers and relationships belong to the design documentation and database schema. The team must reconcile them with these requirements.

## 8. Requirements Traceability Matrix

This preliminary matrix connects user requirements to functional requirements, original source files and planned test cases. Source locations refer to the original repository and may change during restructuring. Update the mapping using the actual KaHood-SCM repository paths and approved CI IDs before baselining. No test result or approval is asserted by this table.

| Requirement | User requirement | Candidate source / related area | Planned test case |
| --- | --- | --- | --- |
| FR-001 | UR-004 | `admin/login.php`, `admin/login_act.php` | TC-001 |
| FR-002 | UR-004 | `admin/logout.php` | TC-002 |
| FR-003 | UR-001 | `menu.php`, `store_menu.php` | TC-003 |
| FR-004 | UR-005 | `admin/order_new.php`, order checkout files | TC-004 |
| FR-005 | UR-005 | `admin/order_update.php`, `admin/order_update_status_ajax.php` | TC-005 |
| FR-006 | UR-002 | `tracking.php` | TC-006 |
| FR-007 | UR-003 | `tracking_cancel.php` | TC-007 |
| FR-008 | UR-006 | `admin/profile_menu.php`, menu add/update/delete files | TC-008 |
| FR-009 | UR-006 | `admin/categories.php`, `admin/category-foods.php` | TC-009 |
| FR-010 | UR-007 | `dev/dev_store.php`, store new/update/delete files | TC-010 |
| FR-011 | UR-004 | `admin/login_act.php`, `admin/validation.php` | TC-011 |
| FR-012 | UR-007 | `dev/login.php`, `dev/login_act.php`, `dev/dev_validation.php` | TC-012 |
| FR-013 | UR-005 | `admin/order_cart_add.php`, `admin/order_cart.php` | TC-013 |
| FR-014 | UR-005 | `admin/order_cart_update.php`, `admin/order_cart_remove.php`, `admin/order_cart_clear.php` | TC-014 |
| FR-015 | UR-005 | `admin/order_checkout.php`, `admin/order_checkout_act.php` | TC-015 |
| FR-016 | UR-005 | `admin/order_tracker.php`, order update files | TC-016 |
| FR-017 | UR-006 | `admin/profile.php`, `admin/profile_about_update_act.php` | TC-017 |
| FR-018 | UR-002 | `tracking.php` and related lookup/validation logic | TC-018 |
| FR-019 | UR-007 | `dev/logout.php` | TC-019 |
| FR-020 | UR-003 | `tracking_star.php` (behavior unconfirmed) | TC-020 |
| NFR-001 | UR-004, UR-007 | Authentication and authorization modules | TC-NFR-001 |
| NFR-002 | UR-008 | Menu, tracking and database access modules | TC-NFR-002 |
| NFR-003 | UR-008 | Customer and administration interfaces | TC-NFR-003 |
| NFR-004 | UR-008 | Customer and administration interfaces | TC-NFR-004 |
| NFR-005 | UR-008 | Source structure, setup documentation, schema | TC-NFR-005 |
| NFR-006 | UR-005, UR-008 | Order management, `database/schema.sql` | TC-NFR-006 |
| NFR-007 | UR-005, UR-008 | Input validation and order management | TC-NFR-007 |
| NFR-008 | UR-008 | Authentication, access control, configuration and repository | TC-NFR-008 |
| DR-001 through DR-005 | UR-004–UR-008 | `database/schema.sql` and related PHP modules; reconcile with approved ERD | TC-DR-001 through TC-DR-005 |
| DR-006 | UR-008 | Test data and QA environment configuration | TC-DR-006 |

The Configuration Manager and QA Lead shall update the matrix with approved CI IDs, actual test case locations, change-request references, implementation references, verification evidence and release versions as the project progresses.

### 8.1 Future Change Control Example

The following is an illustration of how a baseline requirement may be referenced by later change requests; it is not a record of actual approvals or implementations.

| CR ID | Assignment scenario | Potentially affected baseline requirement | Treatment |
| --- | --- | --- | --- |
| CR-001 | Valid administrator login fails | FR-001, FR-011, NFR-001 | Corrective change; restore the approved authentication behavior |
| CR-002 | New PDF order-report export | FR-016 and proposed new requirement | New functionality; requires impact analysis, CCB approval and a controlled SRS revision |
| CR-003 | Slow order or menu response | NFR-002 and affected functional requirement | Performance change; verify actual bottleneck and acceptance target |
| CR-004 | High-risk online payment proposal | Proposed new requirement outside baseline scope | Retain the recorded decision and rationale even if rejected or deferred |

The actual scenarios, impact analyses, priorities, approvals and affected CI IDs must be established through the team's formal change control process after the product baseline is frozen.

## 9. Acceptance and Baseline Management

### 9.1 SRS Review Criteria

Before approving this document, the team shall:

- Confirm each user role and all supported software functions with the existing application or original developer.
- Validate that the requirements are necessary, clear, consistent, uniquely identified and testable.
- Resolve all material TBDs and conditional requirements.
- Agree upon the non-functional thresholds and supported environment.
- Check consistency with the SDD, database schema, ERD, CI Register and QA test plan.
- Record each review and approval decision in the project's GitHub pull request or approved review record.

### 9.2 Requirement Baseline Procedure

1. The Project Manager prepares and submits the draft SRS through a dedicated documentation branch and pull request.
2. The Configuration Manager reviews identification, versioning and traceability.
3. The Lead Developer reviews technical validity and the QA Lead reviews acceptance criteria.
4. The team resolves all review findings and obtains documented approval.
5. The SRS revision is updated to version 1.0 with actual approval and revision history information.
6. The Configuration Manager integrates the approved document into the agreed baseline branch and tags the exact approved commit as `v1.0.0-req` in accordance with the project baseline procedure.
7. The approved SRS is recorded in the CI Register and Baseline Register.

Do not create or claim the baseline tag until the approved document and corresponding artifacts have been committed and reviewed. Requirement approval is distinct from QA acceptance of the complete product: known implementation defects may be documented separately without falsely claiming they are resolved.

### 9.3 Subsequent Requirement Changes

Following establishment of the Requirement Baseline, proposed modifications to approved requirements shall be submitted as formal Change Requests referencing affected requirement IDs and CI IDs. Impact analysis, authorization, implementation, testing and documentation updates shall follow the approved Change Control Policy.

The original baseline shall be retained. Approved changes shall create a controlled new revision; rejected or deferred requests shall remain recorded in CSA records without altering the approved requirements.

## 10. Open Items for Review

| ID | Item to confirm before formal approval | Suggested owner |
| --- | --- | --- |
| OI-001 | Confirm the exact customer, store administrator and system administrator role names and access boundaries. | Project Manager / Lead Developer |
| OI-002 | Confirm whether customers can create orders directly and the purpose of `insert.php` and `insert_autofill.php`. | Lead Developer |
| OI-003 | Document valid order statuses, allowed status transitions and customer cancellation eligibility. | Project Manager / Lead Developer |
| OI-004 | Verify whether `tracking_star.php` represents rating/feedback functionality and confirm its rules. | Lead Developer / QA Lead |
| OI-005 | Confirm available category and store operations, including record deletion rules. | Lead Developer |
| OI-006 | Verify existing QR code, upload and audio behavior; determine whether requirements must be added to the initial baseline. | Lead Developer / QA Lead |
| OI-007 | Confirm database schema, supported PHP/database versions and required environment settings. | Configuration Manager / Lead Developer |
| OI-008 | Confirm supported browsers, representative test dataset, load and measurable performance target. | QA Lead |
| OI-009 | Verify access control and the intended distinction between the admin and dev modules. | System / Security Architect |
| OI-010 | Assign the actual SRS CI ID and align requirement traceability with the approved CI Register and Test Plan. | Configuration Manager / QA Lead |
| OI-011 | Identify the authoritative system snapshot, verify the reorganized repository paths and confirm the planned requirement baseline tag naming. | Configuration Manager |
| OI-012 | Record reviewer identities, decisions, actual approval dates and evidence before updating version 1.0. | Project Manager |

## 11. References

1. Original KaHood Tracker source repository: [KaHood-Tracker-Demo](https://github.com/isweartodomyhomework/KaHood-Tracker-Demo). Reference for observed directory and file names, language usage and database connection technology. Functional behavior still requires verification.
2. DEQ3093 Group Assignment 1, Software Configuration Management, Parts A–C. Reference for the Requirement Baseline, configuration identification, change control and requirements traceability expectations.
3. KaHood-SCM Change Control Policy (KH-POL-001), CI Register, SDD, ERD, and QA Test Plan — related project documents to be confirmed and cross-referenced using their actual approved paths and versions.

---

**End of document — Draft v0.1**

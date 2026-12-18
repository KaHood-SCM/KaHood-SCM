# Software Requirements Specification (SRS)
## KaHood Tracker System

>
> Version 0.3 describes the application at [develop commit b305e23](https://github.com/KaHood-SCM/KaHood-SCM/commit/b305e238124cbcf3b4e3aee7b863bcccb835a840). Functional descriptions reflect source inspection and technical decisions. Acceptance criteria are QA targets, not test results. Sections 5 and 6 identify known gaps.

## Document Control

| Attribute | Details |
| --- | --- |
| Project | KaHood-SCM |
| System | KaHood Tracker |
| Document ID | KH-REQ-001 (formerly KH-SRS-001) |
| Configuration Item ID | KH-REQ-001 · `docs/requirements/srs.md` · [CI Register v0.2](../ci-register.md) |
| Version | 0.4 |
| Date | 18 December 2026 |
| Prepared by | Naufal — Lead Developer and System / Security Architect |
| Document custodian | Configuration Manager |
| Approval authority | Project Manager, following team review |
| Status | Draft for review |
| Target release | v1.1.0 |
| Original requirement baseline tag | v1.0.0-req |

### Revision History

| Version | Date | Author / role | Description | Status |
| --- | --- | --- | --- | --- |
| 0.1 | 17 December 2026 | Project Manager | Initial SRS based on the existing KaHood Tracker project | Merged to `develop` in PR #5 |
| 0.2 | 17 December 2026 | Lead Developer and System / Security Architect | Corrected scope, identifiers and traceability. Proposed supporting behaviours and security requirements. See Appendix A. | Merged to `develop` in [PR #8](https://github.com/KaHood-SCM/KaHood-SCM/pull/8) |
| 0.3 | 17 December 2026 | Naufal — Lead Developer and System / Security Architect | Clarified item-level behaviour, included FR-021–026, deferred NFR-009–010, specified QA targets and recorded technical decisions and future changes. | Pending baseline approval |
| 0.4 | 18 December 2026 | Lead Developer | Added FR-027 for tracker CR-001 (#23). | Draft |

### Review and Approval

`ikanemas` [approved PR #8](https://github.com/KaHood-SCM/KaHood-SCM/pull/8#pullrequestreview-6390344448) on 17 December 2026. PRs #5 and #8 cover v0.1 and v0.2 respectively. Neither establishes approval of v0.3 or the requirement baseline.

**v0.3 review record:** Enter names and dates against actual review evidence. Authorship does not count as approval.

| Role | Review responsibility | Name | Decision | Date |
| --- | --- | --- | --- | --- |
| Project Manager | Scope, completeness and approval | — | Pending | — |
| Configuration Manager | Identification, versioning and baseline consistency | — | Pending | — |
| Lead Developer and System / Security Architect | Technical accuracy and feasibility | — | Pending | — |
| QA Lead | Verifiability, completeness and testability | — | Pending | — |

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
12. [Appendix A: Changes from v0.1 to v0.2](#appendix-a-changes-from-v01-to-v02)
13. [Appendix B: Future change candidates](#appendix-b-future-change-candidates)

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
- Customer cancellation of a referenced item and rating through the tracking page.
- Store administrator authentication and logout.
- Order creation, cart management, checkout and order status updates.
- Food menu and store profile management.
- System administrator authentication and store management.
- Database access and configuration required to operate the application.

**Outside the initial baseline scope:**

- Deferred NFR-009 and NFR-010 and the changes in Appendix B.
- New PDF order report export capability.
- Complete online payment gateway integration.
- Native mobile application development.
- Migration to a different software framework or a Node.js backend.
- Any new feature or material alteration not approved through the Change Control Policy.

The tracking QR generated by `quickchart.io` after checkout (FR-024) is separate from the store-uploaded QR image (FR-026).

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
| Order | Items grouped by store ID and order number. Each cart line becomes one item row with its own ID, quantity and status. |
| Item reference | Row ID passed as `ref` for tracking, cancellation or rating. It differs from the store's order number. |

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
| Menu management | Manage food items |
| Store profile management | View and maintain store profile information and related supported settings |
| System administration | Create, edit and delete store records (a store's cashier login is created with the store) |
| Data management | Persist and retrieve application records using a relational database |

### 2.3 User Classes and Characteristics

| User class | Description | Expected access |
| --- | --- | --- |
| Customer | A person who uses the customer-facing functionality to browse menus or track an order | Public customer functions and authorized order-specific actions |
| Store Administrator | A person responsible for operating a food store within the application. The code and database call this role `cashier`. | Authenticated access to the store's order, menu and profile functions |
| System Administrator | A person responsible for the system-level store management functions | Authenticated access to authorized system administration functions |

Customers can look up orders but cannot create them. Store administrators use `public/admin/` (session key `userName`); system administrators use `public/dev/` (session key `admin`). There is no system administrator account-management screen. These are intended access boundaries; see section 6 for enforcement gaps.

### 2.4 Operating Environment

| Component | Requirement / assumption |
| --- | --- |
| Client | Desktop Chrome and Edge; mobile Chrome and Safari for customers (NFR-004) |
| Server | Web server with `public/` as document root |
| Server runtime | PHP 8.2 with `mysqli` |
| Database | MySQL 8 with `database/schema.sql` |
| Local testing | Load `database/seed.sql` into an isolated test database. Create local `database/connect.php` from `database/connect.example.php` per the README. |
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
| UR-006 | Store Administrator | I need to maintain my store's menu and profile information. |
| UR-007 | System Administrator | I need to create, edit and delete store records through the system administration functions. |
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

For FR-024, the browser requests a QR image from `https://quickchart.io/qr`. The request shares the tracking URL, including the host, `storeID` and `orderID`, with QuickChart. If offline or the service fails, the image may not load. Customers can still use manual lookup if the application is reachable. No external payment or reporting service is required.

### 4.3 Hardware and Communication Interfaces

QR testing needs a scanner or camera and a tracking URL reachable from the scanning device. A phone cannot reach the test server through the server's `localhost` address. Audio alerts are outside scope.

## 5. Functional Requirements

Each functional requirement has a unique ID and a proposed acceptance criterion. The word **shall** defines the intended behavior once approved. The criteria below are not completed test results.

Priorities: **High** = essential core behavior; **Medium** = supporting behavior. All priorities are provisional and shall be reviewed by the team.

| ID | Module | Requirement | Priority | Proposed acceptance criterion |
| --- | --- | --- | --- | --- |
| FR-001 | Authentication | The system shall allow an authorized store administrator to log in using valid credentials. | High | A valid test account gains access to its permitted administrator functions. |
| FR-002 | Authentication | The system shall allow an authenticated store administrator to log out. | High | Logout terminates the authenticated session and protected pages require authentication again. |
| FR-003 | Customer menu | The system shall allow customers to view available food menu information. | High | A stored test menu item is displayed in the relevant customer menu. |
| FR-004 | Order management | The system shall allow authorized store administrators to create new orders. | High | A valid new order is submitted and assigned an identifiable order record. |
| FR-005 | Order management | Store administrators shall be able to change their store's Ordered or Preparing items to any of Ordered, Preparing, Done or Cancelled. The interface locks Done and Cancelled items. | High | Verify Preparing → Ordered and Ordered → Done, then check that Done and Cancelled controls are disabled. Test server authorization separately under NFR-001. |
| FR-006 | Order tracking | Customers shall be able to view item statuses and an overall status using a valid item reference or a store ID and order number. | High | Both lookup methods show the same items and overall status under the rules in section 5.2. |
| FR-007 | Order tracking | The Cancel Order action shall cancel only the referenced item row while it is Ordered. | Medium | With two Ordered items, cancel one and verify the other stays Ordered. A referenced item in any other status stays unchanged. |
| FR-008 | Menu management | The system shall allow authorized store administrators to add, update and remove permitted food menu items. | High | Menu changes are stored and reflected in subsequent applicable views. |
| FR-009 | Category management | **Withdrawn in v0.2.** The baseline application has no category feature: the schema has no category table and the live code has no category page. The category pages exist only in `archive/prototypes/`. The ID is kept so that other IDs do not change. | n/a | n/a |
| FR-010 | Store management | System administrators shall be able to create a store with a cashier login, view and edit the store and request permanent deletion. | High | In an isolated database, create, view, edit and delete a test store. Verify store and cashier removal and check related rows separately under DR-005. |
| FR-011 | Authentication | The system shall reject invalid store administrator credentials without granting an authenticated session. | High | Invalid credentials are rejected and protected administrator functions remain inaccessible. |
| FR-012 | System administration | The system shall authenticate authorized system administrators before allowing access to protected system administration functions. | High | A valid privileged test account gains permitted access; invalid or unauthorized access is rejected. |
| FR-013 | Cart management | The system shall allow authorized store administrators to add items to an order cart. | High | A selected item is added and displayed with the expected quantity. |
| FR-014 | Cart management | The system shall allow authorized store administrators to update item quantities, remove individual items and clear the cart. | High | Each supported modification produces the expected cart contents and values. |
| FR-015 | Checkout | The system shall allow authorized store administrators to submit a valid cart as an order through the supported checkout procedure. | High | A valid checkout creates the expected order record and displays a successful submission outcome. |
| FR-016 | Order management | The system shall allow authorized store administrators to view and retrieve orders belonging to their permitted store. | High | Authorized test orders can be viewed; orders outside the permitted store are not disclosed. |
| FR-017 | Store profile | The system shall allow authorized store administrators to view and update supported store profile information. | Medium | A valid profile update is saved and shown when the profile is reloaded. |
| FR-018 | Order tracking | The system shall provide an appropriate response when a customer submits an invalid or unavailable order reference. | High | An invalid reference does not expose another order and returns an understandable response. |
| FR-019 | System administration | System administrator logout shall destroy the session and redirect to the store administrator login page. | High | Verify the destination is `public/admin/login.php` and the prior session cannot reopen protected system pages. |
| FR-020 | Order feedback | The tracking page shall offer 1–5 stars when the overall status is Done and the displayed rating is zero. Submission writes to the referenced item. | Medium | For a single Done item, submit a rating, verify its stored value and confirm the form is hidden on reload. Check that unfinished orders have no form. See section 5.2 for multi-item limits. |

### 5.1 Supporting behaviours

FR-021 through FR-026 are included in the proposed initial baseline. They describe existing functionality.

| ID | Module | Requirement | Priority | Proposed acceptance criterion |
| --- | --- | --- | --- | --- |
| FR-021 | Store search | The application shall suggest up to six stores by name prefix, sorted by name. | Medium | Enter a known prefix, verify the matches and select the intended store by name and ID. |
| FR-022 | Order identification | Checkout shall assign all cart lines the same store-specific number, starting at 1 or one above the store's current maximum, and display it after checkout. | High | Check two sequential orders at one store and an independent sequence at another. Concurrent uniqueness is not guaranteed. |
| FR-023 | Order tracking | Tracking shall sum item totals, show the longest item estimate for Ordered and Preparing orders and request a refresh every 10 seconds while Ordered. | Medium | Compare the total and estimate against two rows. Change the status to Preparing and verify the next refresh shows it and stops automatic reloads. |
| FR-024 | Tracking QR | Checkout shall request a QuickChart QR image for the store and order tracking URL. | Medium | With connectivity, scan the code and verify the order. With QuickChart unavailable, record image failure and verify manual lookup independently. |
| FR-025 | Store profile | Store administrators shall set opening hours and the Open or Closed state independently. | Medium | Change each setting and verify the customer store page reflects the saved values. |
| FR-026 | Store QR upload | Store administrators shall be able to upload a file to the store's single QR image field. | Medium | Upload a valid PNG and verify the profile and checkout image. A `.txt` file is rejected. The extension check accepts `jpg`, `png`, `jpeg`, `gif`, `webp` and `pdf`; it does not verify content or guarantee PDF display. |

### 5.2 Order rules and limitations

- **Overall status:** Any Preparing item takes priority, followed by any Ordered item. All Done or all Cancelled gives that status. A mix of only Done and Cancelled falls back to Ordered. Item statuses remain visible.
- **Cancellation:** The tracking page disables cancellation when any item is Preparing or Done and hides it when all are cancelled. Store-and-order lookup selects one row without a defined sort order. The customer cannot choose a line; the handler checks only the referenced row's status (FC-001).
- **Rating:** The page uses the last row read for the displayed rating, which can differ from the row being updated. The handler does not independently enforce Done status, range or one submission per order (FC-004).
- **Status changes:** Skipping preparation and returning to Ordered are intentional. The interface lock on final items does not guarantee server-side enforcement (FC-008).

### 5.3 Selected order reports (v1.1.0)

**FR-027 · Medium · UR-005, UR-008.** A signed-in cashier shall be able to select orders in the Order Tracker and download a printable PDF for their own store. The report shall show the store ID, UTC generation time, order numbers, item names, quantities, statuses, line amounts and per-order quantities and totals in RM, including cancelled lines as displayed in the tracker.

Each selected order shall appear once, with all its items. Reject empty, malformed or unavailable selections and requests exceeding 100 orders or 250 items. Unauthorized access and generation failures shall return no report. Export shall not change order records.

## 6. Non-Functional Requirements

NFR-001 through NFR-008 remain active acceptance targets. QA should record failures against them even where the limitation is already known. The reference environment and test protocol await QA confirmation.

| ID | Quality attribute | Requirement | Proposed verification / acceptance criterion |
| --- | --- | --- | --- |
| NFR-001 | Security | Protected administration functions shall require valid authentication and appropriate authorization. | Attempt protected access without an authenticated session and using an unauthorized test role; access shall be denied. |
| NFR-002 | Performance | At least 95% of requests to each of the menu and tracking pages shall succeed within three seconds. | In the local section 2.4 environment with seed data and one user, make 30 sequential requests to `public/menu.php` and 30 to `public/tracking.php` for a valid seeded order. Measure request start to complete HTML response. Require correct content within 3 seconds for at least 29 of 30 on **each** page. Count errors and timeouts as failures. |
| NFR-003 | Usability | The system shall provide understandable feedback after login attempts, order submissions, status changes and failed user actions. | QA verifies that the relevant success and failure flows communicate their outcomes clearly. |
| NFR-004 | Compatibility | Support current stable desktop Chrome and Edge for core workflows and mobile Chrome and Safari for customer workflows. | Record browser version, device and OS at test time. Check menu, store search, lookup, QR tracking, cancellation and rating on all four. Also test both administrator logins, checkout, status updates, store management and logout on desktop. |
| NFR-005 | Maintainability | The system shall have identifiable application modules and documented environment setup and database schema. | A team member can identify the relevant modules and reproduce the test setup using the approved installation documentation. |
| NFR-006 | Data integrity | Order creation, checkout and status updates shall preserve consistent stored order information and reject invalid operations. | Inspect affected test records after valid and invalid operations; verify expected data and relationships. |
| NFR-007 | Reliability | The system shall prevent unintended order creation or modification when required input is absent or invalid. | Submit invalid or incomplete data and confirm that no unintended persistent change occurs. |
| NFR-008 | Confidentiality | Credentials, environment-specific secrets and non-authorized personal or order information shall not be exposed through normal user functions or the public source repository. | Review the approved public repository and exercise unauthorized access tests using non-sensitive sample data. |

### 6.1 Known gaps against active targets

| Target | Source finding | QA check |
| --- | --- | --- |
| NFR-001 | The two status handlers mapped to FR-005 do not verify the cashier session or scope the update to that cashier's store. | Verify that unauthenticated and cross-store changes are denied and the original row is unchanged. |
| NFR-006, DR-005 | `public/dev/dev_store_delete.php` disables foreign key checks, deletes the store and separately attempts cashier deletion without checking its result. Schema cascades alone do not establish what remains. Checkout also allocates numbers using the current maximum. | Inspect cashier, menu and order rows after deletion in disposable data. Record any orphaned rows. Check concurrent checkouts for number collisions separately from sequential FR-022 tests. |
| NFR-007 | The rating handler writes before checking for zero; the status handlers do not both enforce the same input rules. | Check invalid or incomplete submissions for unintended persistent changes. |
| NFR-008 | Login scripts compare readable passwords. Public tracking uses identifiers without independent proof of customer ownership; the QR provider receives the tracking URL. | Use fictional records to assess unauthorized disclosure and inspect what leaves the application. Keep live secrets and identifying data out of evidence. |

### 6.2 Deferred security requirements

These IDs are retained for traceability **outside the initial baseline**. They do not replace the active acceptance targets above.

| ID | Future requirement | Verification if approved |
| --- | --- | --- |
| NFR-009 | Store only salted one-way password hashes (FC-005). | Check both account types for unreadable stored values, distinct hashes for equal passwords and correct login outcomes. |
| NFR-010 | Prevent user values from changing the meaning of database queries (FC-006). | Review query construction and verify that special characters are handled as data without unintended access, writes or database error disclosure. |

## 7. Data Requirements

The initial data model must be verified against the approved database schema and ERD. The entities below describe expected logical data rather than asserting exact table names, column names, foreign keys or storage types.

| ID | Data group | Requirement |
| --- | --- | --- |
| DR-001 | Administrator and store records | The system shall maintain the data necessary to identify authorized administrators and their permitted stores. |
| DR-002 | Menu | The system shall maintain food menu items and their associated store information. |
| DR-003 | Orders and order items | The system shall maintain identifiable orders, relevant order items, order status and information needed for order processing. |
| DR-004 | Store profile | The system shall maintain the supported store profile information required by the store management module. |
| DR-005 | Data consistency | The system shall preserve valid relationships between applicable store, menu and order records and apply the approved rules when records are modified or removed. |
| DR-006 | Test data | The test environment shall use authorized, representative sample data without exposing live customer data or real credentials. |

Exact fields, constraints, identifiers and relationships belong to the design documentation and database schema. The team must reconcile them with these requirements.

## 8. Requirements Traceability Matrix

Paths are relative to the repository root. The [test cases v0.1](../../tests/Test_Cases.md) predate this revision. QA should retire TC-009, remove categories from TC-DR-002, revise affected scenarios and add TC-021 through TC-026. Deferred test IDs are reserved only. No test execution is implied.

| Requirement | User requirement | Candidate source / related area | Planned test case |
| --- | --- | --- | --- |
| FR-001 | UR-004 | `public/admin/login.php`, `public/admin/login_act.php` | TC-001 |
| FR-002 | UR-004 | `public/admin/logout.php` | TC-002 |
| FR-003 | UR-001 | `public/menu.php`, `public/store_menu.php` | TC-003 |
| FR-004 | UR-005 | `public/admin/order_new.php`, `public/admin/order_checkout*.php` | TC-004 |
| FR-005 | UR-005 | `public/admin/order_tracker.php`, `public/admin/order_update.php`, `public/admin/order_update_act.php`, `public/admin/order_update_status_ajax.php` | TC-005 |
| FR-006 | UR-002 | `public/tracking.php` | TC-006 |
| FR-007 | UR-003 | `public/tracking.php`, `public/tracking_cancel.php` | TC-007 |
| FR-008 | UR-006 | `public/admin/profile_menu*.php` (add, update, delete) | TC-008 |
| FR-009 | UR-006 | Withdrawn (prototype files only, `archive/prototypes/admin/`) | not applicable |
| FR-010 | UR-007 | `public/dev/dev_store*.php`, `public/dev/dev_new*.php` | TC-010 |
| FR-011 | UR-004 | `public/admin/login_act.php`, `app/admin_core/validation.php` | TC-011 |
| FR-012 | UR-007 | `public/dev/login.php`, `public/dev/login_act.php`, `app/dev_core/dev_validation.php` | TC-012 |
| FR-013 | UR-005 | `public/admin/order_cart_add.php`, `public/admin/order_cart.php` | TC-013 |
| FR-014 | UR-005 | `public/admin/order_cart_update.php`, `public/admin/order_cart_remove.php`, `public/admin/order_cart_clear.php` | TC-014 |
| FR-015 | UR-005 | `public/admin/order_checkout.php`, `public/admin/order_checkout_act.php` | TC-015 |
| FR-016 | UR-005 | `public/admin/order_tracker.php`, `public/admin/dashboard.php` | TC-016 |
| FR-017 | UR-006 | `public/admin/profile.php`, `public/admin/profile_about_update_act.php` | TC-017 |
| FR-018 | UR-002 | `public/tracking.php`, `public/insert.php` | TC-018 |
| FR-019 | UR-007 | `public/dev/logout.php` | TC-019 |
| FR-020 | UR-003 | `public/tracking.php`, `public/tracking_star.php` | TC-020 |
| FR-021 | UR-002 | `public/index.php`, `public/insert.php`, `public/insert_autofill.php` | TC-021 |
| FR-022 | UR-005 | `public/admin/order_checkout_act.php`, `public/admin/order_success.php` | TC-022 |
| FR-023 | UR-002 | `public/tracking.php` | TC-023 |
| FR-024 | UR-002 | `public/admin/order_success.php`, `public/tracking.php`, QuickChart | TC-024 |
| FR-025 | UR-001, UR-006 | `public/index.php`, `public/store_menu.php`, `public/admin/profile_about_update*.php` | TC-025 |
| FR-026 | UR-006 | `public/admin/upload.php`, `public/admin/profile_qr_update.php`, `public/admin/profile.php`, `public/admin/order_success.php` | TC-026 |
| FR-027 | UR-005, UR-008 | SDD §4.4 · KH-SRC-003 · `public/admin/order_tracker.php`, `public/admin/order_report.php` | TC-027a–d |
| NFR-001 | UR-004, UR-007 | Authentication and authorization modules | TC-NFR-001 |
| NFR-002 | UR-008 | Menu, tracking and database access modules | TC-NFR-002 |
| NFR-003 | UR-008 | Customer and administration interfaces | TC-NFR-003 |
| NFR-004 | UR-008 | Customer and administration interfaces | TC-NFR-004 |
| NFR-005 | UR-008 | Source structure, setup documentation, schema | TC-NFR-005 |
| NFR-006 | UR-005, UR-008 | Order management, `database/schema.sql` | TC-NFR-006 |
| NFR-007 | UR-005, UR-008 | Input validation and order management | TC-NFR-007 |
| NFR-008 | UR-008 | Authentication, access control, configuration and repository | TC-NFR-008 |
| NFR-009 | UR-004, UR-007 | `public/admin/login_act.php`, `public/dev/login_act.php`, `database/schema.sql` | TC-NFR-009 (deferred) |
| NFR-010 | UR-004, UR-008 | Database queries in login, tracking and administration handlers | TC-NFR-010 (deferred) |
| DR-001 through DR-005 | UR-004–UR-008 | `database/schema.sql` and related PHP modules; reconcile with approved ERD | TC-DR-001 through TC-DR-005 |
| DR-006 | UR-008 | `database/seed.sql`, `database/connect.example.php` | TC-DR-006 |

The Configuration Manager and QA Lead shall update the matrix with approved CI IDs, actual test case locations, change-request references, implementation references, verification evidence and release versions as the project progresses.

### 8.1 Change control and traceability

FR-027 follows [tracker CR-001, issue #23](https://github.com/KaHood-SCM/KaHood-SCM/issues/23#issuecomment-7836313144), mapped to DEQ3093 Part B CR-002 (new requirement). The original baseline excludes this feature. Appendix B uses separate candidate IDs.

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

1. The Project Manager prepares and submits the SRS through a dedicated documentation branch and pull request.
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

Technical decisions below describe the proposed scope. The remaining review actions belong to the indicated roles. A known defect may remain open after the intended behaviour has been clarified.

| ID | v0.3 disposition and remaining action | Responsible role |
| --- | --- | --- |
| OI-001 | **Defined:** Section 2.3 distinguishes customer, cashier and system administrator. Confirm intended permissions during scope review. | Project Manager |
| OI-002 | **Resolved:** Only store administrators create orders. `public/insert.php` supports lookup; `public/insert_autofill.php` supplies suggestions. | Lead Developer |
| OI-003 | **Resolved:** Skipping and reversing preparation are intentional. Done and Cancelled are locked in the interface (FR-005, FC-008). | Lead Developer |
| OI-004 | **Resolved:** Rating is confirmed. Test the visible FR-020 behaviour separately from the handler limitations in section 5.2. | Lead Developer / QA Lead |
| OI-005 | **Verification pending:** FR-009 stays withdrawn. Test deletion under DR-005 before drawing conclusions about related records. Deactivation is a future option (FC-002). | Lead Developer / QA Lead |
| OI-006 | **Scope proposed:** Include FR-021–026, including two distinct QR flows and one store upload field. No audio requirement. Review acceptance coverage. | Project Manager / QA Lead |
| OI-007 | **Defined:** PHP 8.2, `mysqli`, MySQL 8 and the setup in section 2.4. Verify reproducibility against the candidate snapshot. | Configuration Manager / Lead Developer |
| OI-008 | **QA confirmation pending:** Review the seeded, single-user protocol in NFR-002 and browser coverage in NFR-004. Record exact versions and results at execution. | QA Lead |
| OI-009 | **Gaps documented:** Verify session, ownership and final-status enforcement against sections 5.2 and 6.1. Retain NFR-001 and NFR-008; defer only NFR-009 and NFR-010. | System / Security Architect / QA Lead |
| OI-010 | **Partly resolved:** KH-REQ-001 and the path match the register. Update its SRS revision, source mappings and QA references against section 8. | Configuration Manager / QA Lead |
| OI-011 | **Baseline pending:** Source review used `b305e23`. Confirm the eventual approved commit and `v1.0.0-req` tag under section 9.2. | Configuration Manager |
| OI-012 | **Review pending:** Collect v0.3 reviewer identities, decisions, dates and GitHub evidence before advancing to v1.0. | Project Manager |
| OI-013 | **Resolved:** The system logout redirect is intentional (FR-019). Cancellation affects one referenced item (FR-007); whole-order cancellation is deferred to FC-001. | Lead Developer / QA Lead |

## 11. References

1. Original KaHood Tracker source repository: [KaHood-Tracker-Demo](https://github.com/isweartodomyhomework/KaHood-Tracker-Demo). Reference for observed directory and file names, language usage and database connection technology. Functional behavior still requires verification.
2. DEQ3093 Group Assignment 1, Software Configuration Management, Parts A–C. Reference for the Requirement Baseline, configuration identification, change control and requirements traceability expectations.
3. [Change Control Policy](../policies/change-control-policy.md) and [CI Register v0.2](../ci-register.md), neither yet baselined. Reconcile the SDD, ERD and QA Test Plan when available.
4. [Setup instructions](../../README.md), [schema](../../database/schema.sql), [seed data](../../database/seed.sql) and [CI workflow](../../.github/workflows/ci.yml). PHP lint and schema import are not functional acceptance tests.

---

## Appendix A. Changes from v0.1 to v0.2

| Section | Change | Reason |
| --- | --- | --- |
| Document control | ID aligned with the CI Register, version 0.2, approvals note | Register uses KH-REQ-001. PR #5 approvals cover v0.1 |
| 1.2, 2.2, 2.3, UR-006, UR-007, DR-002 | Category wording removed. Store administrator role noted as `cashier` in code. System administrator wording narrowed | Matches the code and schema |
| FR-007 | Eligibility rule stated (item must be Ordered) | Confirmed in `tracking_cancel.php` |
| FR-009 | Withdrawn, ID kept | No category feature in the baseline |
| FR-020 | Confirmed | `tracking_star.php` records ratings |
| 5.1 (FR-021 to FR-026) | Added as proposed | Existing behaviour with no requirement |
| NFR-009, NFR-010 | Added as proposed | No requirement covered password storage or query safety |
| Section 8 | Paths corrected and prefixed with `public/` or `app/`; new rows added | Paths did not match the repository |
| OI-002 to OI-006, OI-009 | Updated with findings; OI-013 added | Code review |

## Appendix B. Future change candidates

**Outside the initial baseline.** These local IDs identify possible improvements, not submitted CRs or implementation approvals. If advanced, link the formal request and impact analysis to the affected requirements. Deferring a fix does not waive an active acceptance criterion.

| Candidate | Related requirements | Current limitation and proposed change |
| --- | --- | --- |
| FC-001 | FR-007, NFR-006 | The button describes an order but changes one row. Cancel all items together only if every item is still Ordered; otherwise change none. |
| FC-002 | FR-010, DR-001, DR-005 | Permanent deletion risks loss or orphaning of records. Deactivate the store instead, preserving its cashier, menu and order history. |
| FC-003 | FR-024, NFR-008 | External QR rendering requires connectivity and shares the tracking URL. Generate the QR locally to remove that dependency and disclosure. |
| FC-004 | FR-020, NFR-007 | The form alone cannot prevent invalid or repeat submissions. Enforce Done status, a 1–5 rating and one submission per order on the server. |
| FC-005 | NFR-009, NFR-008 | Replace readable passwords with salted one-way hashes for both administrator roles. Plan migration or resets for existing accounts. |
| FC-006 | NFR-010, NFR-006 | Some queries interpolate input. Use parameter binding to keep user data separate from query logic. |
| FC-007 | FR-005, FR-016, NFR-001 | Require a valid session, correct role and permitted store for each protected operation, including status updates. |
| FC-008 | FR-005, NFR-006 | Enforce Done and Cancelled as final on the server while retaining the flexible Ordered and Preparing transitions. |

---

**End of document — v0.4**

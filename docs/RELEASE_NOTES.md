# KaHood Tracker v1.0.0 — Initial Product Baseline

**Proposed Tag:** `v1.0.0-prod`  
**Status:** Candidate — Awaiting Team Decision  
**Release Type:** Initial Product Baseline

## 1. Release Overview

KaHood Tracker v1.0.0 represents the initial product baseline before the implementation of the four Part B change scenarios.

This release captures the integrated application and its existing functionality, including:

- Customer menu browsing
- Store search
- Order tracking
- Customer ratings
- Cashier authentication and login
- Shopping cart management
- Order checkout
- Tracking QR code generation
- Store administration

This baseline serves as the reference point for tracking and controlling future modifications.

## 2. Release Contents

The v1.0.0 candidate includes the following configuration items:

- **Application:** Application source code under `public/` and `app/`.
- **Database:** Database schema and seed scripts. The tested seed data is from PR #19.
- **Local Configuration:** `database/connect.example.php` for local database setup.
- **Documentation:** References to `v1.0.0-req`, `v1.0.0-des`, and the Configuration Item (CI) Register.
- **Quality Assurance:** Test case specifications, test results, and test execution evidence.

## 3. Testing and Verification

The local candidate commit `7c3b92b5` recorded the following test outcomes:

| Test Result | Total |
|---|---:|
| Passed | 23 |
| Failed | 4 |
| Partial | 10 |
| Pending | 2 |

The menu and order tracking performance tests each met the required timing target across 30 out of 30 local requests.

The web verification was conducted using PHP 8.5 and MariaDB. This differs from the reference technology stack specified in the SRS.

Browser compatibility and confidentiality checks remain outstanding.

## 4. Known Issues and Limitations

The following issues and limitations were identified during verification:

1. **Login Handler Logging:** Valid login credentials successfully reached the respective dashboards. However, both login handlers logged errors after redirecting. This does not indicate that valid passwords were rejected.

2. **Store Deletion and Data Integrity:** Deleting a store containing existing records left 4 menu rows and 11 order rows without an associated store.

3. **Outstanding Verification:** Browser compatibility and confidentiality checks have not yet been completed.

4. **Environment Difference:** Testing was performed using PHP 8.5 and MariaDB rather than the reference stack specified in the SRS.

**Demonstration precaution:** Avoid permanent deletion of populated stores during demonstrations. Use a disposable database for testing destructive operations.

## 5. Future Enhancements

Future modifications and enhancements will be evaluated and managed through the formal Configuration Change Control Process.

All approved changes must be documented, reviewed, and tracked through the relevant Change Requests (CRs) and Configuration Items (CIs). The CI Register must also be updated to maintain version and change traceability.

The four Part B change scenarios will be managed as subsequent changes against this initial product baseline.

## 6. Baseline Decision and Approval

Before creating the `v1.0.0-prod` tag, the team must:

- Confirm that the integrated application and database scripts match the tested candidate.
- Retest any areas affected by changes made after the candidate was tested.
- Record the final commit hash.
- Obtain the team's baseline decision and reviewer confirmation.
- Record the approval date in the baseline pull request.

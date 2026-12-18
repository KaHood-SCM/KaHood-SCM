# KaHood Tracker v1.0.0 — initial product baseline

**Proposed tag:** `v1.0.0-prod` · **Status:** Candidate awaiting team decision

This version records the application before the four Part B change scenarios.
It includes the customer menu, store search, order tracking and ratings, cashier
login, cart and checkout, tracking QR generation, and store administration.

## Release contents

- Application: `public/` and `app/`; [local setup](README.md) uses `database/connect.example.php`.
- Database: [schema](database/schema.sql) and [seed](database/seed.sql).
  The tested seed is from [PR #19](https://github.com/KaHood-SCM/KaHood-SCM/pull/19).
- References: `v1.0.0-req`, `v1.0.0-des` and the [CI register](docs/ci-register.md).
- QA: [test cases](tests/Test_Cases.md), [results](docs/qa/Test_Results_v1.0.0.md)
  and [execution evidence](evidence/qa/7c3b92b5/).

## Verification and known limitations

Local candidate `7c3b92b5`: 23 passed, 4 failed, 10 partial and 2 pending.
Menu and tracking each met the timing target on 30/30 local requests.
The web checks used PHP 8.5 and MariaDB, not the SRS reference stack.
Browser compatibility and confidentiality checks remain outstanding.

- Valid logins reached dashboards, but both login handlers logged errors after
  redirecting. This is not evidence of valid passwords being rejected.
- Deleting a populated store left 4 menu and 11 order rows without a store.
  Avoid permanent deletion in the demonstration. Use a disposable database.

## Baseline decision

Before tagging, confirm the integrated application and database scripts match
the tested candidate or retest changed areas. Record the final commit, decision,
reviewers and date in the baseline PR. If accepted, describe this as an
assignment snapshot with known limitations, not a fully passed QA release.

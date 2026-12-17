# SRS v0.3 — Post-review findings

These findings arose after the team reviewed KH-REQ-001 v0.3 on 17 December 2026. They are outside the reviewed [SRS](../../requirements/srs.md) and its Appendix B. The IDs below are local follow-up references, not approved changes or formal CRs.

Source review: [develop at b305e23](https://github.com/KaHood-SCM/KaHood-SCM/commit/b305e238124cbcf3b4e3aee7b863bcccb835a840). The observations below come from code inspection; the QA checks have not been run.

## FC-009 — Inconsistent order status across views

**Trace:** FR-005, FR-006 · KH-SRC-003, KH-SRC-004

The [customer tracker](../../../public/tracking.php#L86-L91) prioritizes Preparing over Ordered. The [store tracker](../../../public/admin/order_tracker.php#L137-L156) prioritizes Ordered and labels it Pending. The views also disagree when all items are final but have different statuses.

| Item statuses | Customer tracking status | Store badge |
| --- | --- | --- |
| Ordered + Preparing | Preparing | Pending |
| Done + Cancelled | Ordered | Completed |

**Decision:** Agree on one rule for summarizing mixed statuses, including when tracking should stop refreshing. Preserve the agreed flexibility of individual item transitions.

**QA check:** Compare both views for the same two-item order in each state above, then repeat with all items Done and all Cancelled as controls.

## FC-010 — Partial checkout after a failed item insert

**Trace:** FR-015, NFR-006, NFR-007 · KH-SRC-003

The [checkout handler](../../../public/admin/order_checkout_act.php#L40-L71) inserts cart lines separately without an explicit transaction. With autocommit enabled, an earlier line can persist if a later insert fails. A retry could duplicate part of the purchase.

**Candidate change:** Commit the order only when every line succeeds. On failure, roll back the entire order and retain the cart for retry.

**QA check:** In an isolated database, simulate failure on the second line. Inspect persisted rows and cart contents, then retry. The proposed outcome is zero partial rows after failure and exactly one complete order after retry.

## FC-011 — Meaning of the total after cancellation

**Trace:** FR-007, FR-023 · KH-SRC-003, KH-SRC-004

Both [customer tracking](../../../public/tracking.php#L71-L84) and the [store tracker](../../../public/admin/order_tracker.php#L137-L145) sum all lines, including cancelled ones. For an RM 8 completed item and an RM 3 cancelled item, both calculate RM 11.

**Decision:** Ask the Project Manager whether the display should show the original order total (RM 11), the remaining amount (RM 8), or both with explicit labels. The current calculation is not a confirmed defect.

**QA check:** Compare the two views before cancellation, after one cancellation and after all items are cancelled. Check labels and amounts against the agreed rule.

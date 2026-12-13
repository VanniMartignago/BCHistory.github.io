# Requested URL review batches

- Scope: preserve the requested count through intermediate saves and require a progress check before concluding a review.
- Workbook: V220 on main, unchanged. No catalog, register or scheduling changes.
- Added features: 0.
- Modified features: 0.
- Other changes: updated the project and source archive instructions. Added a read-only count check and regression test.
- Verification: replayed the manual register change from e93f8e9 to d3397c2. The check credited 26 distinct reviews, excluded 26 aliases, ignored repeated entries and returned CONTINUE with 2,474 remaining toward 2,500. A target of 26 passed. The same register as both baseline and result credited zero.
- Outstanding: the separate manual review remains incomplete. This check measures recorded outcomes and does not perform research.

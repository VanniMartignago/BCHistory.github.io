# Business Central research checkpoint

## Resume the December 13 batch

- Target: 500 canonical content reviews. Verified: 293 completed, 207 remaining.
- Starting commit: `b6f87c3994265d4644e73b00b11086c8ecaf76ac`. Catalog: `Business_Central_Updates_V225.xlsx`.
- Next pending URL (`review` queue): https://learn.microsoft.com/en-us/previous-versions/business-applications-release-notes/April19/dynamics365-business-central/application-enhancements
- Working ledger: `.work/reviews-500-dec13.txt`. Restore it if missing from the [changelog ledger](log_pr/reviews-500-dec13.txt); do not start a new count. Follow the [batch procedure](source_archive/README.md#complete-a-requested-number-of-reviews).

## Open evidence

- Registration No.: compare the customer/vendor change in BC 14.46, the contacts change in 14.48 and the BC 22.1 contacts record before deciding whether to add a separate feature.
- IRS 1099: verify the eligible changes and release versions for 2018, 2020 and 2022. Compare the two similar BC 25.2 e-filing records before consolidating them.
- Shopify Connector: verify the introduction release and catalog coverage for expiring offline tokens and refresh token rotation.
- Quality management: verify on-premises availability of the checklist separately from the online-only Install Demo Data action.

For earlier evidence gaps and independent batch handoffs, consult the [pre-compaction checkpoint in Git history](https://github.com/VanniMartignago/BCHistory.github.io/blob/8ae3e5f483231ff38f64c48dffea8e57b1544690/Checkpoint.md) only when resuming that work.

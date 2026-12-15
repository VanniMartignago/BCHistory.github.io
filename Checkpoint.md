# Business Central research checkpoint

## Audit PBC checklist integration V233

- Integrated the explicitly requested historical PBC audit checklist record from `bchistory/audit-pbc-checklist`. Microsoft describes guidance using existing reports and pages, not an identifiable newly introduced product capability. Major/minor version and release dates remain unknown; availability and change type are not inferred. Further evidence is needed before attributing a release.

## 2026-12-15 — Manual 50-URL batch

- Target 50; baseline `357c143`; completed 50; remaining 0. Ledger `.work/reviews-50-manual-dec15.txt`; archival copy `log_pr/reviews-50-manual-dec15.txt`. Target reached. Resume other work from pending review queue. Width property for page fields and labels is documented from runtime 4.4 and remains queued for release and duplicate verification. XMLport index added 41 distinct linked property pages to queue. Potential BC26 candidates AutoSplitKey negative keys and AutoFormatExpression .NET numeric formats require deeper release and duplicate verification.

## 2026-12-15 — Manual 200-URL batch

- Target 200, baseline `d785afd3ce5d63f3dc55dd1ad77236c137467649`, completed 42, remaining 158. Ledger `.work/reviews-200-manual-dec15.txt`; archival copy `log_pr/reviews-200-manual-dec15.txt`. Candidates remain queued: AutoSplitKey negative keys in BC26, RunObject query support BC23 and Role Center descriptions BC26, and AutoFormatExpression .NET formatting BC26 need comparison and release verification. Starting queue: 10,507 to review, 4 retries. Next: review queue.

## 2026-12-15 — Scheduled 2,500 URL batch

- Target: 2,500; baseline `a9f3864`; completed: 11; remaining: 2,489. Ledger: `.work/reviews-2500-2026-12-15.txt`; archived copy `log_pr/reviews-2500-dec15.txt`. Next: review queue.
- Four external pages returned HTTP 403 on access and are queued for one retry; membership-only article excerpts were not counted. Yun Zhu article https://yzhums.com/75370/ describes database export history moving to Operations and endpoint deprecation in August 2026; Microsoft documentation confirms the behavior but release association and separate-entry vs existing export feature need verification. Article remains queued. Yun Zhu https://yzhums.com/38375/ describes a historical limitation of Analysis Mode on hierarchical lists; verify Microsoft evidence before updating the existing record.
- Queue at start: 10,522 awaiting content review, none unopened or awaiting retry. The older checkpoint mentions a 10,000 queue after a separate batch; this main register still reports 10,522 and is the current baseline.

## 2026-12-14 — Manual 522-URL batch

Target 522 completed reviews, starting queue 10,522, final queue 10,000. Baseline `ef7f9199d43c133f673fd067b3dbad5bd7c8469b`; ledger `.work/reviews-522-dec14.txt`. Separate from scheduled and December 13 work.

## 2026-12-14 — Cloud availability audit V229

- Applied the BC 15+ cloud convention to the 89 previously empty values: 84 default Yes and five No for on-premises Help Server, Server Administration tool, and Sync-NAVApp / Sync-NAVTenant administration. Preserved all existing Yes/No values and all pre-15 records. Yes is the user-requested default, not proof of separate source verification. Details and Microsoft references are in the V229 changelog. Future/planned records remain planned.

## 2026-12-14 — SaaS availability convention

- From BC 15, assume cloud availability unless the feature description or official Microsoft documentation explicitly excludes it; distinguish assumptions from verified evidence. Applied to the newly added BC 19 Item References record in V228. Other existing blank cloud fields require review against their descriptions and official evidence, especially on-premises-specific features, before applying the default.

## 2026-12-14 — Scheduled batch of 2,500

- Baseline `8ae3e5f483231ff38f64c48dffea8e57b1544690`; completed 34/2,500; remaining 2,466. Review list: `.work/reviews-2500-2026-12-14.txt`. Next: pending review queue.
- Completed URLs:
  - https://msdynamicsworld.com/story/metafile-launches-microsoft-dynamics-partner-program
  - https://msdynamicsworld.com/story/2012-salary-survey-microsoft-dynamics-professionals-looks-pay-demographics-sentiment
  - https://msdynamicsworld.com/story/microsoft-announces-dynamics-customer-excellence-awards-ahead-convergence-2013
  - https://msdynamicsworld.com/story/kcentric-azox-merge-form-k-ecommerce
  - https://msdynamicsworld.com/story/microsoft-beats-q2-estimates-rising-profits
  - https://msdynamicsworld.com/story/former-mbs-exec-quentin-clark-joins-sap-new-cto

  - https://msdynamicsworld.com/story/microsoft-reports-commercial-segment-growth-third-quarter-results
  - https://msdynamicsworld.com/story/join-our-new-survey-fall-2013-microsoft-dynamics-community-trends-and-outlook
  - https://msdynamicsworld.com/story/7-sharepoint-online-upgrades-large-customers
  - https://msdynamicsworld.com/story/microsoft-reports-fourth-quarter-loss-continued-mbs-and-dynamics-revenue-growth
  - https://msdynamicsworld.com/story/microsofts-third-quarter-earnings-beat-expectations-continued-dynamics-revenue-growth
  - https://msdynamicsworld.com/story/microsoft-unlocks-dynamics-erp-knowledge-base
  - https://msdynamicsworld.com/story/two-new-microsoft-data-center-regions-norway-will-support-azure-office-365-dynamics-365
  - https://msdynamicsworld.com/story/global-software-acquires-globe-makers-atlas-reporting-solution
  - https://msdynamicsworld.com/story/former-microsoft-dynamics-gm-fred-studer-jumps-netsuite-cmo
  - https://msdynamicsworld.com/story/german-event-microsoft-dynamics-awarded-jack-morton-worldwide
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/properties/devenv-optioncaption-property
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/properties/devenv-entityname-property
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/properties/devenv-entitysetname-property
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/properties/devenv-clustered-property
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/methods-auto/executioncontext/executioncontext-option
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/properties/devenv-ellipsis-property
  - https://msdynamicsworld.com/story/sps-commerce-makes-100-million-acquisition-edi-vendor-data-masons
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/properties/devenv-calcformula-property
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/properties/devenv-maintainsiftindex-property
  - https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/developer/properties/devenv-maintainsqlindex-property
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365-release-plan/2021wave2/smb/dynamics365-business-central/bank-payment-reconciliations
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365-release-plan/2021wave2/smb/dynamics365-business-central/enable-or-disable-item-reference-inventory-setup
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365-release-plan/2021wave2/smb/dynamics365-business-central/extend-general-ledger-posting-aggregations-invoice-post-buffer-refactoring
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365-release-plan/2021wave2/smb/dynamics365-business-central/improved-user-experience-keep-posting-setup-dimension-issues-going-wrong
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365-release-plan/2020wave2/smb/dynamics365-business-central/business-central-teams
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365-release-plan/2020wave2/smb/dynamics365-business-central/delete-extension-data
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365-release-plan/2021wave1/smb/dynamics365-business-central/data-clean-up-tasks-page
  - https://learn.microsoft.com/en-us/previous-versions/dynamics365/release-plan/2024wave1/smb/dynamics365-business-central/improve-approval-processes-via-power-automate

- Unresolved: BC 24 Power Automate approvals description mentions single-record lookup, which is not in its linked release note; check whether this is a distinct capability.
- Unresolved: BC 16.19 BCLicense format support may overlap with the existing BC 22 FLF retirement record; BC 14.33 includes ELSTER, Italian e-invoicing, Digipoort and CFDI changes needing comparison. Both support pages remain queued.
- Unresolved: BC 17.0 and 17.4 Teams app records may overlap; the historical preview and GA records were retained pending a decision about consolidation.
- Unresolved: BC 19 demand forecasts by variant versus existing BC 20 redesigned forecast entry; decide if separate features or release-specific enhancement before changing. URL remains queued: https://learn.microsoft.com/en-us/previous-versions/dynamics365-release-plan/2021wave2/smb/dynamics365-business-central/item-variant-code-demand-forecasts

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

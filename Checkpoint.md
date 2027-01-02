# Business Central research checkpoint

## 2027-01-02 — Nightly review and V257

- Baseline 5c640a4 (V256). Twenty approved Microsoft sources accessed; four source reviews complete and sixteen require further version or duplicate comparison. Two linked references queued. Ledgers: `log_pr/selected-nightly-2027-01-02.txt` and `log_pr/reviews-nightly-2027-01-02.txt`. Queue: 195 unopened, 10,105 awaiting review, zero access retries.
- V257 consolidates the exact duplicate BC21.5 DataTransfer.CopyRows SystemId/audit-fields entries, preserving the fuller record and Microsoft source; no new feature. Excel/JSON parity: 1,199. Excel table now covers the entire catalog. Potential BC23/24 synthetic-relations overlap and newer TextConst, GUID and DataTransfer methods still require release-history verification.
- Quota counters unavailable; the 20-URL fallback does not establish quota compliance. No PR or merge.

## 2027-01-01 — Nightly source review

- Baseline 572bcdd (V256). Accessed 20 approved queued pages; completed three content reviews and left 17 pending for feature, duplicate or version comparison. Three relevant links were queued. Selection and completed-review ledgers: `log_pr/selected-nightly-2027-01-01.txt` and `log_pr/reviews-nightly-2027-01-01.txt`. Queue: 193 unopened, 10,109 awaiting review, zero access retries.
- Priority unresolved examples: VAT posting-preview BC23.4/24 attribution; basic authentication removal in BC22 SaaS sandbox; request-page teaching tips; BC23 table move properties. No catalog cards added or changed; Excel/JSON parity: 1,200.
- Quota counters unavailable; the 20-URL fallback does not establish quota compliance. No PR or merge.

## 2026-12-31 — Nightly source review

- Baseline c4425ec (V256). Accessed 20 queued URLs; completed 11 content reviews. Nine redirected update-note pages remain pending at their canonical destinations; one duplicate alias was reconciled and two relevant linked sources queued. Selection and review ledgers are in `log_pr/selected-nightly-2026-12-31.txt` and `log_pr/reviews-nightly-2026-12-31.txt`. Queue: 190 unopened, 10,112 awaiting review, zero access retries.
- No features added or modified; reviewed AL background-task, PromptDialog and fully qualified page-name components are already cataloged. Excel/JSON parity: 1,200. Quota counters unavailable; the fallback does not establish quota compliance. No PR or merge.

## 2026-12-30 — Nightly review and V256

- Baseline 22cbae8, including the pending 2026-12-29 review branch. Twenty URL pages accessed; 16 full reviews completed and four remain pending: AllowScheduling introduction, report settings, Page.Activate removal and Page.RunModal FieldRef introduction. Five linked sources were queued. Selection and review ledgers: `log_pr/selected-nightly-2026-12-30.txt`, `log_pr/reviews-nightly-2026-12-30.txt`. Queue: 208 unopened, 10,104 awaiting review, zero access retries.
- V256 adds Run page background tasks asynchronously for BC15.0: Microsoft identifies runtime 4.0 and documents 2019 wave 2 availability. The minor is a fallback; preview and GA dates are not inferred. Cloud/on-premises use project defaults. No modified cards. Excel/JSON parity: 1,200.
- Quota counters unavailable; the 20-URL fallback cannot establish quota compliance. No PR or merge.

## 2026-12-29 — Nightly source review

- Baseline b286e70 (V255). Of 20 queued URL attempts, one completed review; 16 redirected to canonical destinations and three other pages need feature/version comparison. No redirect was credited. Twenty-six relevant links registered, and five duplicate aliases reconciled. See `log_pr/2026-12-29-nightly-review.md` and its selection/review ledgers.
- Review regulatory feature entries in the canonical BC16/17 update notes individually; do not treat bug fixes as new capabilities. The Page data type index, SaveValues property and RecordRef.Count security-filter change need further comparison. Queue: 223 unopened, 10,100 awaiting review, zero access retries.
- No feature added or modified; Excel/JSON parity: 1,199. Account usage counters unavailable, so quota thresholds could not be verified. No PR or merge.

## 2026-12-28 — Nightly 20-URL batch and V255

- Baseline f17b326, V254 on the unmerged update branch. Accessed 20 queued URLs, with 15 full content comparisons completed and five still pending; selection and review ledgers are in `log_pr/selected-nightly-2026-12-28.txt` and `log_pr/reviews-nightly-2026-12-28.txt`. Three newly discovered sources were queued. Queue: 217 unopened, 10,086 awaiting review, zero access retries.
- V255 adds no features and updates two existing cards: PTE administration and Payables Agent Known Senders. Microsoft release plans establish their GA dates; specific blog references added. Excel/JSON parity: 1,199. Service feature version and PTE on-prem availability need further confirmation; no on-prem value changed. The five incomplete sources include two indexes, a preview lifecycle announcement, database export history, and RecordRef.LockTable behavior.
- Usage counters are unavailable; 20 URL attempts use the prescribed fallback and do not establish quota compliance. No pull request or merge in this scheduled run.

## 2026-12-26 — Nightly 20-URL batch

- Baseline 2dd7ba7; 20 queued approved Yun Zhu URLs accessed, 19 complete. Remaining https://yzhums.com/49092/ mentions VAT date in posting preview already present in BC23.4, while the Microsoft BC24 release plan has a later availability date; attribution requires confirmation. Ledger `log_pr/reviews-nightly-2026-12-26.txt`; selection `log_pr/selected-nightly-2026-12-26.txt`. Queue: 221 unopened, 10,094 awaiting review, zero access retries. Two Microsoft release-plan URLs were normalized to their observed archived canonical destinations.
- V254 adds seven BC24 feature records and updates nine existing records with feature-specific blog links. Excel/JSON parity: 1,199; deduplication and six source-archive tests passed. Commit ac6c663 is on `update/bc-features-v254`, based on unmerged V252/V253. No PR or merge. Usage counters unavailable; the 20-URL fallback cannot establish quota compliance. An updated 2026 blog link https://yzhums.com/76918/ on the AL Table Proxy Generator packaging may merit future feature comparison; do not infer a release.

## 2026-12-26 — BC24 feature review V254

- V254 adds seven verified capabilities: multiline configuration-package text, deferrals in sales/purchase journals, Dataverse synthetic relations, safe company copies, service/project page improvements, archived incoming documents, and AL Table Proxy Generator Entra app changes. Nine existing features gain dedicated blog links. Microsoft release plans confirm six additions and the AL extension changelog confirms the generator change. GA for the generator is unverified; cloud/on-prem use project defaults. Excel/JSON parity: 1,199.

## 2026-12-25 — Nightly batch after V251 integration

- Baseline 79b6ad6; 20 queued Yun Zhu URLs accessed, 17 content reviews completed. Three remain pending: 47285 (large release-plan roundup), 48672 (preview rollout and delayed Copilot capability require full lifecycle comparison), and 48766 (BC23 Microsoft-only table-move properties versus BC26 general refactoring capability require attribution review). Ledger `log_pr/reviews-nightly-2026-12-25-b.txt`; selection `log_pr/selected-nightly-2026-12-25-b.txt`. Queue: 221 unopened, 10,113 awaiting review, zero access retries. Three new Microsoft source URLs registered.
- V252 adds BC24 shareable errors, employee foreign-currency posting, Create AL Project button, and AL using-directive folding; adds four focused blog links and expands the same-app extension description. V253 adds BC24 G/L currency revaluation. Excel/JSON parity: 1,192; changes published on `update/bc-features-v253` in separate version commits. No PR or merge. Usage counters unavailable; the 20-URL fallback does not prove quota compliance.

## 2026-12-25 — BC24 general ledger revaluation

- V253 adds G/L currency revaluation, including source currency data and journal adjustments. Microsoft 2024 wave 1 release plan confirms preview and GA dates. Cloud/on-prem are project defaults. Excel/JSON parity: 1,192.

## 2026-12-25 — BC24 feature review V252

- V252 adds shareable error details, foreign-currency employee transactions, the Create AL Project Explorer button, and automatic folding of AL using directives. Four existing BC24 records gained feature-specific blog links; the extension-object entry also describes multiple extensions of the same target. Release plans and Microsoft AL extension changelog confirm the changes. Cloud/on-prem are project defaults, and GA status of the two AL tooling entries is unverified. Excel/JSON parity: 1,191.

## 2026-12-25 — Catalog and source review reconciliation

- Prepared the V251 catalog and the accumulated nightly source-review register together for integration. Excel/JSON parity: 1,187 records. Queue: 220 unopened, 10,128 awaiting review, no access errors. Catalog version commits remain separate; earlier references to the review and catalog branches being separate describe their historical state. Outstanding candidate release/version questions remain in the dated checkpoints below.

## 2026-12-25 — BC18 contextual help

- V251 adds BC18 in-app contextual help and teaching tips. Microsoft release plan confirms preview February 1 and GA April 1, 2021. Existing BC19/20 records describe later improvements. Cloud/on-prem are project defaults. Excel/JSON parity: 1,187. Based on pending V250 and predecessors.

## 2026-12-25 — Multiple file upload version correction

- V250 corrects Drag and drop multiple files from BC24.0 to BC25.0: the specific Microsoft 2024 wave 2 release plan confirms GA October 4, 2024. Replaces the non-specific BC24 source and adds the focused approved blog. Excel/JSON parity: 1,186. Based on pending V249 and predecessors.

## 2026-12-25 — BC24 mobile worksheet pages

- V249 adds worksheet page access on Android and iPhone. The archived Microsoft 2024 wave 1 release plan confirms BC24.0 and April 2, 2024 dates, replacing the redirected older 2023 wave 2 source. Cloud/on-prem values use project defaults. Excel/JSON parity: 1,186. Based on pending V248 and predecessors.

## 2026-12-25 — BC25 date/time methods

- V248 adds AL date/time component methods. Microsoft method pages confirm runtime 14.0; Microsoft runtime mapping associates it with BC25, and approved blog https://yzhums.com/55408/ describes the feature. Minor 25.0 is the fallback; GA/status unverified and cloud/on-prem use project defaults. Excel/JSON parity: 1,185. Based on pending V247 and predecessors.

## 2026-12-25 — BC23.4 administrator role

- V247 adds the Business Central Administrator Entra role for administering online environments and the admin center. Microsoft update 23.4 confirms the capability; the feature-specific approved blog supplies context. SaaS only. Excel/JSON parity: 1,184; based on pending V246 and predecessors.

## 2026-12-24 — BC29 SQL column-limit warnings

- V246 adds AL0914/AL0915 warnings on tables with many fields. Microsoft diagnostic pages confirm behavior; approved feature-specific blog associates them with BC29 preview. 29.0 is the default minor, release status and GA remain unverified, and cloud/on-premises use project defaults. Excel/JSON parity: 1,183. Based on unmerged V245 and predecessors.

## 2026-12-24 — BC23 AL namespaces

- V245 adds AL namespaces, separately from later BC28/29 namespace improvements. Microsoft release plan confirms preview and GA dates; cloud/on-premises use project defaults. Excel/JSON parity: 1,182. Based on unmerged V244 and predecessor versions.

## 2026-12-24 — BC27 RecordRef fields by name

- V244 adds RecordRef.Field(Text) and FieldExist(Text) overloads for runtime 16.0, associated with BC27 by the approved feature-specific blog. Microsoft method documentation confirms both overloads and runtime. Minor defaults to 27.0; preview/GA status and dates are not inferred. Cloud/on-premises are project defaults. Excel/JSON parity: 1,181. Based on pending V243/V242/V241/V240 branches.

## 2026-12-22 — BC23 field groups

- V243 adds missing DropDown or Brick field groups through table extensions in BC23, with Microsoft release-plan preview and general availability dates and an approved feature-specific blog. Excel/JSON parity: 1,180; cloud/on-premises are project defaults. Based on pending V242/V241/V240 branches.

## 2026-12-22 — BC 21 attachment source

- V242 adds the specific Yun Zhu attachment/Power Automate tutorial https://yzhums.com/39365/ as the blog source for the existing BC21.3 connector attachment entry. Excel/JSON parity: 1,179. Based on pending V241/V240 branches.

## 2026-12-22 — BC 21 company-data search

- V241 adds one BC 21.0 feature, Search across company data, described as available in 2022 wave 2 by approved Yun Zhu article https://yzhums.com/30639/ and functionally documented by Microsoft https://learn.microsoft.com/en-us/dynamics365/business-central/ui-search-data. The BC23 record describes the later ability to start the search from anywhere and remains separate. The exact minor is unconfirmed and uses the project 21.0 default. Cloud and on-premises values use project defaults; no explicit deployment confirmation was found. Excel/JSON parity: 1,179. V241 is based on the pending V240 branch and has not been merged.

## 2026-12-19 — Report layout record corrected

- At the user's request, V240 replaces the unsupported 29.0 removal assertion with the 29.2 Obsoleted caption and notification documented by Microsoft Support. Microsoft currently describes removal as a future event. The separate 28.0 deprecation record is unchanged; V239's fixed-asset journal source remains included. Excel/JSON parity: 1,178 records. The BC29.2 blog roundup remains queued for full comparison.

## 2026-12-18 — Fixed asset journal approval source

- V239 adds https://yzhums.com/77891/ to the existing fixed asset journal approval record. Blog says unavailable in 29.1 and available in 29.2, whereas Microsoft 29.1 update lists the feature as GA. Release remains 29.1 pending clarification; keep the two sources and ask before changing it. Excel/JSON parity: 1,178.


## 2026-12-19 — BC 29.2 article and report layouts

- User-provided approved blog https://thinkaboutit.be/2026/12/quick-tip-whats-in-business-central-2026-release-wave-2-update-29-2/ has been read and remains pending feature-level comparison. It is a release roundup, not a feature-specific blog source. Microsoft Support update 29.2 entry 658846 says Custom Report Layouts is marked obsolete and displays a notification when opened; this conflicts with the catalog entry asserting removal in 29.0. Microsoft base application page describes ObsoleteState Pending from 28.0 and removal in a future version. User decision requested before changing the disputed 29.0 removal record.

## 2026-12-25 — Nightly 20-URL batch

- Baseline 84be255; 20 eligible approved Yun Zhu URLs selected and opened, 19 completed. Remaining https://yzhums.com/46364/ is a 2023 roundup requiring complete linked-feature comparison. Ledger `log_pr/reviews-nightly-2026-12-25.txt`, selection `log_pr/selected-nightly-2026-12-25.txt`. Queue: 220 unopened, 10,127 awaiting review, zero access errors. Five relevant Microsoft documentation URLs were registered, three already accessed for targeted evidence.
- V247 adds the BC23.4 Business Central Administrator role; V248 adds BC25 AL date/time component methods; V249 adds BC24 mobile worksheet pages; V250 corrects multiple-file drag and drop from BC24 to BC25; V251 adds BC18 in-app contextual help. Excel/JSON parity: 1,187. Final feature branch `update/bc-features-v251` is based on unmerged V246 and predecessors; registry branch remains separate. Commits 1434128, e8b38b6, f8f0f90, 682fa45, 6b70725. No PR or merge. Main advanced to 8f87620 with LLM/workspace changes; catalog, instructions, registry and checkpoint on main are unchanged from their earlier baseline. Usage counters unavailable; 20-URL fallback used without asserting quota compliance.

## 2026-12-24 — Nightly 20-URL batch

- Baseline 07641d1; 20 URLs selected and opened from the pending queue, 17 complete and three pending: 40817 (SystemId historical introduction), 41586 (report-request-page teaching-tip release attribution), and 44397 (large code sample and SystemId history). Ledger `log_pr/reviews-nightly-2026-12-24.txt`; selection `log_pr/selected-nightly-2026-12-24.txt`. Queue: 218 unopened, 10,143 awaiting review, zero retries for access errors. Three newly discovered Microsoft documents were registered, two already opened for limited feature evidence.
- V244 adds Find RecordRef fields by name in AL (BC27, runtime16), V245 adds Organize AL objects with namespaces (BC23), and V246 adds Warn when tables approach SQL column limits (BC29). Their commits f7eb523, 73df16c and 8038a1d are on `update/bc-features-v246`, based on unmerged V243 and predecessors. Workbook/JSON parity verified on 1,183 features. Registry changes remain on `update/nightly-compact-review`; reconcile both branches when authorized. No PR/merge. Usage counters unavailable; 20-URL fallback used without asserting quota compliance.

## 2026-12-22 — Nightly next 20 URL batch

- Baseline a0bfe61; selected 20 from pending approved Yun Zhu articles. Completed 19, one remains in review: https://yzhums.com/37488/ requires a decision about separately documenting SaaS production and sandbox Basic Auth removals, BC21/22; blog and Microsoft wording require lifecycle reconciliation. Ledger `log_pr/reviews-nightly-next-2026-12-22.txt`, selected list `log_pr/selected-nightly-next-2026-12-22.txt`. Queue: 217 unopened, 10,158 awaiting review, 0 access errors. One newly discovered Microsoft Learn URL was queued. The prior batch's unresolved items are preserved.
- V241 adds Search across company data, V242 adds a focused blog to Power Apps and Power Automate support for document attachments, V243 adds Add missing field groups through table extensions. Excel/JSON parity verified on 1,180 features. Final catalog branch `update/bc-features-v243` is based on unmerged V240; V241 and V242 commits are retained. This source-review branch is separate and both sets of changes must be reconciled when a future PR is authorized. No PR or merge was performed. Usage counters unavailable; 20 URLs were selected as the scheduled fallback, but quota compliance cannot be measured.

## 2026-12-22 — Five-URL follow-up

- Completed the BC on-premises cumulative-update index 26288; recorded 118 new distinct Microsoft Support URLs for independent content review. Nightly batch now 16 of 20 complete; four pending. Queue: 216 unopened, 10,177 awaiting review, no access errors.
- 22165: 2021 API tutorial shows production-to-sandbox copying predating BC19.0, while the BC19.0 catalog entry describes an improvement but marks it Addition; exact attribution remains ambiguous. 22189: geolocation tutorial does not establish introduction release. 22206: Microsoft deprecation guidance says removal in 2022 wave 1, but also gives October 1, 2022 as the SaaS enforcement date; release attribution needs further evidence. Official source: https://learn.microsoft.com/en-us/dynamics365/business-central/dev-itpro/upgrade/deprecated-features-platform#web-service-access-keys-basic-auth-for-business-central-online. 28748: CC/BCC article says a default mechanism will be deprecated without a release; later removal and whether it is a separate catalog record remain unverified. No catalog changes.

## 2026-12-22 — Follow-up on seven pending URLs

- Re-examined all seven. Completed 17290 (existing user time and Azure sign-in guidance) and 28730 (NAV download index outside BC 13+). Five remain in content review: 22165 (Admin Center API; existing production-copy release discrepancy), 22189 (geolocation module introduction unknown), 22206 (online basic-auth removal attribution), 26288 (BC download/release index, linked updates still need triage), and 28748 (CC/BCC default deprecation needs release evidence). No catalog records added or changed. Nightly batch now 15 fully reviewed of 20.

## 2026-12-22 — Nightly compact batch

- Usage counters unavailable; accessed 20 queued URLs, of which 13 received complete content/catalog reviews and seven remain pending. No features added or modified. See `log_pr/selected-nightly-2026-12-22.txt` and `log_pr/reviews-nightly-2026-12-22.txt`. Seven pages need deeper feature/version or full-index review (17290, 22165, 22189, 22206, 26288, 28730, 28748); the ten unfinished pages from the previous nightly batch also remain queued. Queue: 98 unopened, 10,180 awaiting review, zero access errors. This batch did not meet 20 completed reviews; no claim is made that usage limits were respected.

## 2026-12-21 — Nightly compact batch

- Quota counters unavailable; selected and retrieved 20 queued URLs. Nine fully reviewed, one duplicate translation excluded, and 10 of the original 20 remain pending feature/version comparison. Ledger `log_pr/reviews-nightly-compact.txt`; selected list `log_pr/selected-nightly-compact.txt`. No feature or catalog changes. Current queue: 98 unopened, 10,193 awaiting review, zero retries. Resume the 10 unfinished selected pages and replace the duplicate if a full 20 distinct reviews is required. Potential discrepancy: the 2020 Admin Center article shows production-to-sandbox copy already existed, while the BC19.0 catalog record calls it an addition; BC19.1 describes its later extension. User decision requested. The 2021 Jet Reports article mentions planned BC20 Basic Auth deprecation; Microsoft authentication guidance states access keys unsupported online starting October 2022, but exact release attribution and lifecycle need verification.

## 2026-12-18 — BC 29.2 lifecycle review

- V238 updates eight existing Expense Agent records to general availability, which Microsoft lists in update 29.2. Their introduction minor versions remain 29.0 or 29.1 based on the earlier release notes. The user-provided 29.2 Learn URL, previously marked dead, is accessible and reopened; both user-provided sources remain queued for further verification. Five 29.2 titles need comparison before adding, and Auto paste's exact introduction minor remains unconfirmed. See `log_pr/2026-12-18-update-bc-features-v238.md`. Excel/JSON parity: 1,178 records.

## 2026-12-17 — User-provided BC29 performance article

- Registered and read the approved Duilio Tacconi article `https://duiliotacconi.com/2026/12/17/dynamics-365-business-central-2026-wave-2-v29-performance-enhancements-in-the-application/`; comprehensive feature-level comparison is pending. Added 59 Microsoft BCApps pull/issue URLs for further review. The hidden concurrent general ledger posting is explicitly described as unfinished; do not treat it as available. SIFT index management is already in the catalog. Candidate retention-policy TruncateAll (#7437/#7942), Shopify sync controls (#6396) and Trial Balance by Period Excel performance (#13316) require lifecycle/version and bug-fix classification before catalog updates.

## 2026-12-16 — Scheduled 200-URL batch (new run)

- Baseline `2925c61ab36527e7411097755358c0df61a5d2e9`; 8 completed, 192 remaining. Ledger `log_pr/reviews-200-nightly-new.txt` (working copy `.work/nightly-dec17/reviews.txt`). Queue: 39 unopened, 10,200 awaiting review, 0 retries. Resume pending queue; TextConst runtime 15.1, FieldRef.CalcSum, Record.Copy and LockTable require version or change verification. V237 adds BC27 editable fields in profile customization; GA date is not inferred.

## 2026-12-16 — Compact review test (10 URLs)

- V236 adds BC 23 preview: add existing table fields to profile pages without code. Official release plan reviewed; its URL is archived separately and is not one of the ten test URLs. Excel and JSON match on 1,177 records. The test still has 2 completed and 8 pending. The 309 article suggests launch.json changed in BC 17.0; the existing 17.1 entry cites Microsoft 17.1 release notes, so user guidance was requested.

- One-time user-requested reconciliation: archived 217 queued URLs already cited in the catalog; 192 exact and 25 canonical Microsoft equivalents. See `log_pr/catalog-url-archive-2026-12-16.json` for previous state and linked features. This does not claim full page reviews and does not count towards the 10-URL test.

- Baseline `ec4983543e0492bdb0ccbd3e25cc2612dd06ae22`; 10 pages read, 2 content reviews completed, 8 still unresolved. Tracked ledger `log_pr/reviews-10-compact-test.txt`; local working files `.work/token-test-10/`. Resume the eight URLs in the register whose scope includes `Test: article read`. Topics needing dated evidence or comparison include AL launch configuration, end of Internet Explorer support, CodeCop, camera, page designer, administration and profile customizations. New approved-source links discovered were queued. No token usage counter was available.

## 2026-12-16 — Scheduled 200-URL batch

- Baseline `fcbb3d265a780307a1b2a22a6888a8af7dd6bd65`; completed 56 of 200; remaining 144. Ledger `.work/reviews-200-night-dec16.txt`, tracked copy `log_pr/reviews-200-night-dec16.txt`. Start: 11 unopened, 10,462 awaiting review, 4 retries. Current queue: 26 unopened, 10,427 awaiting review, 0 retries. V234 and V235 added ReadCommitted for queries and language apps independently of environment region. Next: eligible pending queue. RequiredTestIsolation runtime 16, Width on pages runtime 4.4, and the Permissions Mock reference remain pending release verification.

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
- Completed URL ledger: [reviews-2500-dec14.txt](log_pr/reviews-2500-dec14.txt). Restore the local working copy from this file if needed.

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

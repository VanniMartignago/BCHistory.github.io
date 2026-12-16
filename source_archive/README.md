# Source scan archive

Use [scanned_urls.json](scanned_urls.json) as the current register. Each entry represents one canonical URL.

## Resume a research session

1. Resume any pending queue first: open unvisited pages, finish evidence reviews using saved content where possible, and process eligible retries. On **every page scanned**, not just an index, [register newly discovered links](#discover-urls-and-record-them) before opening them. Process those links through the same queue; do not start a fresh index pass while eligible work remains.
2. When the queue is drained, resume discovery from the entry points supplied in [Business Central sources](../Business_Central_Sources.md), both official Microsoft and complementary sources. These are recurring discovery sources: a prior `processed` outcome covers the links visible then, not links added later. Revisit their general indexes for new links without resetting their status or counting a repeat visit as a newly reviewed URL. A failed or retired entry point remains on the source list; record the access gap and seek an approved alternative rather than repeatedly reopening a dead URL.
3. If an index yields new relevant URLs, enqueue them, save the next index as the discovery resumption point in the checkpoint, and return to the queue. Once drained, continue with that next index rather than restarting at the first one. After a full pass with no new work, do not loop over unchanged indexes in the same run; use the [stopping rule](../AGENTS.md#source-usage-and-stopping-rule) and revisit them on the next maintenance pass.

Treat approved URLs as entry points: follow relevant category and tag indexes, archives, pagination, KBs, feature pages and cited official references, including indexes outside the main navigation. Work in release order where known. An archive is complete only after its relevant indexes, articles and linked evidence have been reviewed and remaining gaps resolved. For an inaccessible page, record the gap, seek an approved alternative and continue elsewhere.

### Microsoft release notes

Check Microsoft Learn `whatsnew-update-{major}-{minor}` pages in order from 15.0 through 29.1. Check minor versions 0 through 5 for majors 15 through 28, then 29.0 and 29.1. Verify each URL because some pages may be unavailable or use another naming pattern. Use approved alternative Microsoft sources where needed. For versions 13 and 14, consult approved historical documentation and update archives. Extend the search as Microsoft publishes releases.

## Parallel review

1. **Assign.** The coordinator records queue counts and freezes a list of eligible canonical URLs against one current workbook and matching JSON. Split it into disjoint assignments by release, source or feature. Include the coordinator's own reviews in the allocation. For a fixed target, outstanding assignments plus verified completions must not exceed the target. Choose parallelism only where independent work and available capacity justify the extra coordination and token cost; otherwise review sequentially. Reassign unfinished URLs only after their previous assignment ends.
2. **Review.** Each reviewer follows the [evidence procedure](#open-urls-and-verify-the-evidence), reusing complete saved evidence. Write only to a separate `.work/<batch>/<reviewer>.jsonl` file, one JSON object per assigned URL: `url`, `outcome` (reviewed, unresolved or inaccessible), `scope` (brief English finding), `evidence` (paths or references, including official sources where available), `changes`, `issues` and `links` (new relevant URLs). Use empty lists for absent changes, issues or links. Report redirects and access errors in `issues`. Return the file path and a short summary, not full pages. Send discoveries to the coordinator for registration before anyone follows them.
3. **Consolidate.** Only the coordinator updates Excel, catalog JSON, register, checkpoint, review ledger and publication files. Validate each result against its assignment, evidence and current register. Register discoveries even from incomplete reviews. Reconcile redirects and duplicate URLs; compare proposed features across assignments and against the full catalog. Resolve conflicts under the [research rules](../AGENTS.md#research-decisions), leaving disputed work pending. Apply verified changes in release order to one workbook.
4. **Verify.** Follow [batch accounting](#complete-a-requested-number-of-reviews) after each consolidated group. Use credited URLs, not reviewer totals, to allocate the next group. Check the live queue separately: new discoveries can increase it. If an exact review cap conflicts with a requested final queue size, report the difference and ask before exceeding the cap. Never discard discoveries or credit incomplete reviews to reach a queue size.

## Discover URLs and record them

Before recording or opening an index, article, or linked reference, normalize it and match the `url` field exactly. Remove tracking parameters and heading fragments, preserve parameters that select content or pagination, and use the English Microsoft Learn URL for localized copies of the same article. When a redirect is known, check the final URL too. Keep one record per canonical URL.

Record relevant new URLs from approved sources as soon as they are discovered, including archive pages, pagination, articles, and official references. Set `status` to `retry` and leave `scanDate` and `lastAttemptDate` as `null` until you have evidence for those dates. Identify the parent page in `scope` when available. Apply the project's source approval rules before adding a new source.

## Open URLs and verify the evidence

For one registered canonical URL, run `python source_archive/review_context.py "$URL"` from the repository root. For a group, save one exact registered URL per line and run `python source_archive/review_context.py --urls-file .work/urls.txt`. The helper loads the register and catalog once, produces one packet per distinct URL in input order, and rejects the whole group if any URL is missing or duplicated in the register. Use a batch no larger than the allocated work. `--query "Registration No."` applies the same phrase to every input; omit it to search each URL separately, or rerun individual URLs with alternate wording. Increase `--limit` for more candidates.

This offline, read-only helper reports register status, a short excerpt and path for available evidence, and possible matches across versions. It does not update the register, read or compare entire pages, establish feature version, or decide whether a review is complete. `matched` can exceed the displayed shortlist. If an extract is missing, partial, has unknown completeness or is ambiguous, review the original source or other approved complete evidence. Register notes are not source text.

Keep the full register, catalog and downloaded page contents in local files; do not print them into the model context. Select a bounded group (20 URLs by default) and use `--urls-file` to prepare compact comparison packets. For a downloaded page, save its relevant plain text locally, omitting navigation, scripts and repeated boilerplate without omitting relevant article sections. Run `python source_archive/page_sections.py .work/page.txt` for a paginated index, then `python source_archive/page_sections.py .work/page.txt --section 1` for one bounded section at a time. Review every potentially relevant section, including tables and context; use the original source when extraction may be incomplete. A snippet, keyword match or successful download is not a completed review. Do not mark the page processed if its evidence or comparison is incomplete.

### Reusable extracts

Evidence can be stored in an explicitly chosen shared persistent directory accessible from future checkouts. After registering a canonical URL and retrieving its text through the approved access process, save it using `python source_archive/save_evidence.py --url "$URL" --text-file "$TEXT_FILE" --extract-root "$SHARED_EXTRACTS" --completeness partial --retrieved-at YYYY-MM-DD`. Set `--completeness` to `complete` only when the reviewer has actually checked the entire relevant source; use `partial` or `unknown` otherwise. The tool records the exact URL, retrieval date, completeness assertion and text digest; it never changes the scan register or review count, and it refuses to replace an existing extract unless `--replace` is explicitly supplied. Check source-access permissions before sharing or persisting content.

In another checkout, pass the same directory to `review_context.py --extract-root "$SHARED_EXTRACTS"`. The helper can locate the stable URL-derived file without changing the catalog or register; existing `.work/full-coverage-extracts` paths still work. A completeness flag is a reviewer assertion, not independent proof. Recheck URL, date, full relevant content and links before recording a final outcome. A shared path is only reusable if the actual storage is available to the next session; missing files remain pending. Do not commit copied source content to the repository by default.

A shortlist is not a verdict. Read the entire source or complete saved evidence, including every relevant section of a roundup, before crediting the URL. Compare each eligible change separately. Expand weak or empty matches against the full catalog, and consult the original if the saved text is incomplete or ambiguous. The helper neither marks pages reviewed nor decides what to catalog.

Use the register to resume pending work. Compare retrieved content with the catalog and confirm the change and version before updating a feature.

| Status | Action |
| --- | --- |
| `processed` | Reuse the completed review; do not requeue an unchanged feature page. Revisit approved source indexes for discovery as described above. |
| `retry` | Open a discovered URL or continue the remaining review of a page already opened. |
| `error` | Keep it in the queue after the first failed attempt. Retry once during a later scan. |
| `dead` | Two access attempts failed. Keep the record and skip the URL in future scans. |
| `excluded` | Record the evidence for confirmed inactivity, such as HTTP 410 Gone. Reopen only on explicit request. |

Use ISO dates (`YYYY-MM-DD`). Update `lastAttemptDate` when you attempt access and `scanDate` when you complete a review, including reviews that yield no feature. Keep unknown dates as `null`. Record the HTTP status or error details when available. Record failed attempts in `accessFailures`. A legacy `error` without a count is treated as one recorded failure. A successful retry returns the URL to content review. Preserve any earlier completed findings. If a page is fully reviewed and work remains on child pages, retain the parent's completed status and track the children separately. Record outstanding feature verification in the project checkpoint.

## List pending URLs

From the repository root, run the following commands. The lists are generated directly from the register and show the most recently registered entries first within each group.

| Command | Result |
| --- | --- |
| `python source_archive/pending_urls.py errors` | URLs that are eligible for a second access attempt. |
| `python source_archive/pending_urls.py unopened` | URLs registered for the first time or with no documented access attempt. |
| `python source_archive/pending_urls.py review` | URLs with a documented access attempt whose content or feature evidence still needs review. |
| `python source_archive/pending_urls.py --counts` | Totals for all three groups. |

Listings show at most 20 URLs per queue by default; use `--limit N` for another bounded group. Use `--all` only when explicitly necessary, redirecting its output to a local file instead of the model context. Archived URLs are omitted. Update the register after each batch so the next run reflects the current state.

Use `--record-access failure --url <canonical-url> --date YYYY-MM-DD` after an access failure, with `--http-status` when known. Use `--record-access success` with the same arguments after accessing a pending page. Record the review scope and mark the entry `processed` after evaluating the feature evidence.

After the full content and catalog comparison are complete, record the actual finding without printing the register: `python source_archive/pending_urls.py --record-review --url "$URL" --date YYYY-MM-DD --scope "Specific reviewed finding"`. This preserves the record and existing scope, sets `processed` and `scanDate`, and does not itself verify the evidence. Append the URL to the batch ledger only after the command succeeds. Never use this command for an unopened, partially reviewed, failed, or unresolved source.

From the project root, load the register locally and emit only the requested entry. Reuse the loaded register for other lookups in the same shell and reload it after updates.

```powershell
$canonicalUrl = 'https://example.com/article'
$register = Get-Content -LiteralPath source_archive/scanned_urls.json -Raw | ConvertFrom-Json
$register | Where-Object { $_.url -ceq $canonicalUrl } | ConvertTo-Json
```

The initial JSON preserves the processed URLs from the previous list and imports dates and access outcomes from the V100 [historical register](historical_register.jsonl). Use the JSON for routine lookups and consult the historical register only on explicit user request.
Historical evidence references to `Checkpoint_aggiornamento_2026-11-19.md` can be resolved against the [archived checkpoint in Git history](https://github.com/VanniMartignago/BCHistory.github.io/blob/c92f9c069301e370456f526e3a61b15f6b3295e7/Checkpoint_aggiornamento_2026-11-19.md).

## Complete a requested number of reviews

1. Before the first review, record the requested count and the output of `git rev-parse HEAD` in [Checkpoint.md](../Checkpoint.md). Start from a saved register. Use a unique file such as `.work/reviews-<batch>.txt` for the request. Start it empty once. Keep the same target, baseline and file when continuing. Keep unrelated work and scheduled runs separate.
2. Pull the next eligible group from the queues above, no larger than the remaining target. Read each page, compare its evidence with the catalog, and save the final finding in `scope` with `status=processed` and `scanDate`. Only then append its canonical URL to the file, one per line. Include verified no-change outcomes. Never populate the file from the fetch list or from queue shrinkage. Leave unresolved reviews pending. A redirect can lead to a separately reviewed destination, but the alias earns no credit.
3. After saving each group and before reporting completion, run the read-only check from the repository root. Set `TARGET` to the original requested count (not the remaining count), `START_COMMIT` to the starting commit and `REVIEW_FILE` to the ledger path recorded in the checkpoint.

   ```sh
   python source_archive/check_batch.py --target "$TARGET" --baseline "$START_COMMIT" --reviews "$REVIEW_FILE"
   ```

   The check counts distinct listed URLs newly processed since the baseline with a date and a changed review scope. It cannot judge the evidence itself. Handle exit 1 inside the review loop. It means **continue immediately** with the remaining count. Exit 0 means the target was reached. Exit 2 means correct the inputs and rerun. Check uncredited entries against the register. Never lower the target to match a partial result.
4. Keep the checkpoint to the active target, baseline, verified completed and remaining counts, next pending URL, unresolved evidence and ledger paths. Do not paste completed URLs or historical session reports there. Keep a plain-text copy of the credited URL list alongside the session changelog in `log_pr/`, link it from the changelog and refresh it when saving progress. Restore the local batch file from that copy if missing. Report queue totals separately using `pending_urls.py --counts`. If a group runs out, take the next group. If all queues run out, check approved sources for new material. Follow the [stopping rule](../AGENTS.md#source-usage-and-stopping-rule) if further work is impossible.

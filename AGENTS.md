# Project instructions

Once per session, before planning or editing, fetch `origin/main` and read its AGENTS.md. Use that revision for the relevant procedures below as each phase begins. Preserve the current branch and local edits; report differences and use the remote guidance. If fetch fails, identify the local or cached baseline as unverified.

## Research decisions

Maintain an English-language history of Business Central from version 13 onward. Research chronologically. Regular maintenance is on Saturdays.

- Include new capabilities, substantive enhancements and documented removals. Exclude fixes that merely restore intended behavior. A new tool for users to correct data can qualify; in mixed release notes include only the independently evidenced capability.
- Compare each candidate with the current catalog. Verify introduction and lifecycle: planned, preview, generally available, deprecated, removed or replaced. A mention is not proof of introduction. Recheck planned dates. If only the major version is established, use `major.0` as a placeholder, not a claim about the initial build; replace it when verified.
- Use [approved sources](Business_Central_Sources.md). Obtain user approval before adopting a new primary source or adding a non-Microsoft source. Do not rely on unapproved secondary sources. During unattended work, log proposals and continue elsewhere. Prefer specific official evidence when sources conflict. For a finding supported only by an approved secondary source, leave the primary source empty and seek official evidence on later reviews.
- Describe purpose, behavior, practical context and documented limits in English. Improve incomplete descriptions and correct obsolete details. Preserve distinct enhancements and localizations; if consolidation, updating an existing record or release assignment is uncertain, ask before applying the disputed change. Record missing evidence in the single [checkpoint](Checkpoint.md) and continue independent work.
- Consider [parallel review](source_archive/README.md#parallel-review) for large independent batches when available and when the expected benefit justifies the extra token and coordination cost. Use one researcher for small or interdependent tasks or when parallel execution is unavailable. Only the coordinator writes shared research records and publishes results.

### Source usage and stopping rule

For a request to examine N URLs, N is cumulative across dates and workbook versions. Continue in the same execution until the batch check confirms the target; a checkpoint, commit, push or lack of new features is not a stopping point. For bounded and open-ended research, pause early only on user request, a measured remaining token budget below 25% of its starting value, or a concrete blocker preventing all further eligible work. Never estimate an unavailable counter. For an incomplete run, report progress, shortfall where applicable, reason and resumption point. Respect explicit scheduling and publication constraints.

## Read only for the current phase

- Starting or resuming research: read the [checkpoint](Checkpoint.md) and follow the [source review procedure](source_archive/README.md) for queues, discovery, retries and batch accounting.
- Preparing or changing catalog records: follow [catalog maintenance](Workbook_Update.md) for field definitions, deployment, classification, workbook versioning, parity and duplicate checks.
- Saving a verified version or closing a research session (even without workbook changes): follow [publication and reporting](Publication.md) for branches, changelogs, pushes, queue counts and merge approval.
- AL development in VS Code: follow `.github/copilot-istructions.md` when present. Update the LLM knowledge base only on explicit request at session end, following [LLM/UPDATE.md](LLM/UPDATE.md).

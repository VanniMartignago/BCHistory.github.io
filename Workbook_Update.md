# Catalog maintenance

## Feature data and naming conventions

Maintain these fields for each feature: major version, full minor version, release wave, Microsoft product area, functional area, country or region when localization is supported by evidence, title, description, preview date, actual or planned general availability date, SaaS availability, on-premises availability, change type, release status, primary source, official documentation, and blog source.

- Use explicit Microsoft deployment guidance when available. For on-premises availability, default to `Yes` unless Microsoft documents an exclusion. Keep verified exclusions for online services such as built-in Copilot and Expense Agent. Review related development tooling for its own deployment scope. From Business Central version 15 onward, default SaaS/cloud availability to `Yes` unless the feature description or official Microsoft documentation explicitly states otherwise. Preserve documented exclusions and distinguish the default from verified availability. Record default assignments in the version changelog.
- When a country or region is specified and Microsoft has no more precise area, use `Country/region` as the product area. Keep an officially documented, more precise area when available.
- Product Area identifies the Business Central component or capability that changes, such as Development, User experience, database, server, or Copilot and agents. Functional Area identifies the business process or domain affected, such as Supply chain management, Finance, Sales, Purchasing, or Project Management. Prefer evidence and terminology from the linked Microsoft sources. Map a Microsoft release heading to the field its meaning supports. When Microsoft groups a user-interface change under Supply chain management, use User experience as Product Area and Supply chain management as Functional Area if the reference supports both. Reuse established English labels and leave a field empty when the linked evidence and existing catalog conventions do not support a classification. For classification audits, use the URLs already linked in the record.
- Before adding or changing a product area, compare existing labels with case-insensitive, whitespace- and punctuation-insensitive matching. Check singular, plural, translations, and clearly equivalent wording in both Product Area and Functional Area. Use English for canonical labels. Reuse one canonical label, preferring the latest verified Microsoft classification spelling or otherwise the established spelling used by most existing records. Update existing values when required. Keep genuinely distinct areas separate and leave unknown areas empty.
- Use the `https://learn.microsoft.com/en-us/` form for Microsoft Learn documentation and release note URLs in the workbook, JSON, and project documentation.

### Source fields

- `Primary source` links to the specific source establishing the feature or change. Do not add a secondary-source column.
- `Official documentation` is a separate link to detailed functional guidance from `https://learn.microsoft.com/en-us/dynamics365/business-central/`. Populate it only after verifying a relevant page.
- `Blog source` links to a non-official article only when it focuses exclusively or predominantly on that feature. Do not use general release roundups or brief mentions. Blog-only discoveries may have empty primary and official documentation fields until official references are verified.

## Workbook update and verification

For each update:

1. Use `Business_Central_Updates.xlsx` as the initial baseline. For later updates, use the highest numbered workbook in the project root. Exclude `archive` from baseline selection, current file counts, and feature searches.
2. Carry forward the baseline data and apply verified changes in the next sequential workbook, starting with `Business_Central_Updates_V1.xlsx`. Regenerate `Business_Central_Updates.json` from it.
3. Verify workbook-to-JSON parity. Before committing, compare new and modified records with all current records using normalized titles, descriptions, release history, country or region, and source references. Consolidate confirmed duplicates. For uncertain matches or release assignments, follow the [research decisions](AGENTS.md#research-decisions). Record the verification result in [Checkpoint.md](Checkpoint.md).
4. After verification, move older numbered workbooks and their inspection sidecars to `archive` without changing their contents. Keep only the newest numbered workbook in the project root.

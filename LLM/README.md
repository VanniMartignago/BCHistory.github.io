# Business Central History for agents

Use the feature Markdown files as the knowledge source for semantic search in Copilot Studio or another agent. Each feature has its own file under its major-version folder, such as [bc28/](bc28/) or [bc29/](bc29/). Each file contains separate major and minor version properties, other catalog metadata, a description, and a final Sources section. The files are generated from the repository's published JSON catalog.

Records without a major version are kept in [unversioned/](unversioned/index.md); no release is inferred for them.

Use the indexes to browse the collection or narrow a search. The catalog files contain the full descriptions.

- [Versions](index-versions.md), with an index of features in each major-version folder
- [Product areas](index-productArea.md), with a feature index for each product area
- [Functional areas](index-functionalArea.md), with a feature index for each functional area
- [Countries and regions](index-countryRegion.md)
- [Change types](index-changeType.md)

See the [search instructions](AGENTS.md) and the [knowledge base update instructions](UPDATE.md).

For Copilot Studio, use the [Copilot agent instructions](API/COPILOT.md) and the [Power Automate setup guide](API/POWER_AUTOMATE.md). A [hosted API](API/QUERY.md) is also available for environments that use custom connectors.

## Example questions

- «Mi serve la fatturazione elettronica per la Germania. Da quale versione è disponibile?» Search for German localization, invoicing and e-documents. Check the applicable workflow and use its release and availability metadata.
- «Quale versione devo usare per gestire il conto lavoro?» Search for subcontracting. If the records cover several workflows, clarify whether the user means the core process or a specific improvement, such as copying instructions to purchase orders.

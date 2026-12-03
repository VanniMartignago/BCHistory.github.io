# Business Central History for agents

Use [catalog/](catalog/) as the knowledge source for semantic search in Copilot Studio or another agent. Each file covers a major release, and each feature has its own heading, version metadata, description, and available source links. The content is generated from the repository's published JSON catalog.

Use the indexes to browse the collection or narrow a search. The catalog files contain the full descriptions.

- [Versions](indexes/versions.md)
- [Product areas](indexes/productArea.md)
- [Functional areas](indexes/functionalArea.md)
- [Countries and regions](indexes/countryRegion.md)
- [Change types](indexes/changeType.md)

See [LLM instructions](AGENTS.md) for semantic search and for refreshing these files.

## Example questions

- «Mi serve la fatturazione elettronica per la Germania. Da quale versione è disponibile?» Search for German localization, invoicing and e-documents. Check the applicable workflow and use its release and availability metadata.
- «Quale versione devo usare per gestire il conto lavoro?» Search for subcontracting. If the records cover several workflows, clarify whether the user means the core process or a specific improvement, such as copying instructions to purchase orders.

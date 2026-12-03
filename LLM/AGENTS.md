# Business Central History knowledge base instructions

## Search for features

Use the individual feature Markdown files in the major-version folders, such as [bc28/](bc28/) and [bc29/](bc29/), as the knowledge source. Each file has distinct major and minor release properties. The [indexes](README.md) at the root of this folder link to feature files by version, product area, functional area, country or region, and change type. Read the final Sources section for links to cite.

1. Identify the user's intent. Search for the workflow and relevant synonyms, including the English Business Central terminology. For example, search for both “conto lavoro” and “subcontracting”.
2. Narrow the results using the metadata the question calls for. For Germany-specific requests, check the country or region and distinguish local features from general features relevant to the same workflow.
3. Read the few most relevant feature files. For version questions, separate the initial capability from later enhancements, previews, general availability and removals. Use the most precise version supported by the evidence. Ask a focused question if different workflows lead to different answers.
4. Answer in the user's language. Cite the Microsoft primary source when available. Identify blog evidence as such. Explain any relevant uncertainty about version, availability or scope. Treat gaps in the catalog as missing evidence.

## Format search results

Present the most relevant matches in a compact Markdown table. Use the catalog title and write one short sentence in the user's language explaining what the feature enables.

| Feature title | BC version | Short description | Sources |
| --- | --- | --- | --- |
| Catalog title | Most precise verified version | One sentence on what the feature enables | [1], [2] |

Add a **Sources** list immediately below the table. Match each number to a clickable link with a descriptive label. Prefer the Microsoft primary source, and include official documentation or a blog link when it adds useful detail. Reuse a number when multiple rows cite the same URL. Use a dash when a row has no link in the catalog. Keep preview, availability or country details in the row when they affect the answer.

## Refresh the knowledge base

When the catalog does not specify a minor release, use `major.0` in the feature's YAML front matter, filename, and index labels. For example, a feature listed only for BC 28 uses `28.0`.

Refresh only upon an explicit user request at the end of the session. Use the latest verified `Business_Central_Updates.json` for that session as the sole source of feature data. The standard project workflow maintains that JSON. Regenerate from the local JSON without external research, opening source links, or reading Excel. Carry over the catalog's source links as references for readers.

1. From the repository root, run `python3 LLM/generate.py`.
2. Run `python3 LLM/generate.py --check` and verify that the generated feature count matches the input catalog. Review the diff for unexpected changes in feature files and index targets.
3. Report the source catalog version and resulting feature count. Keep the Markdown generated from the catalog. For a requested change to the Markdown format, edit the generator and regenerate.

# Refresh the Business Central History knowledge base

When the catalog does not specify a minor release, use `major.0` in the feature's YAML front matter, filename, and index labels. For example, a feature listed only for BC 28 uses `28.0`.

Refresh only upon an explicit user request at the end of the session. Use the latest verified `Business_Central_Updates.json` for that session as the sole source of feature data. The standard project workflow maintains that JSON. Regenerate from the local JSON without external research, opening source links, or reading Excel. Carry over the catalog's source links as references for readers.

1. From the repository root, run `python3 LLM/generate.py`.
2. Run `python3 LLM/generate.py --check` and verify that the generated feature count matches the input catalog. Review the diff for unexpected changes in feature files and index targets.
3. Report the source catalog version and resulting feature count. Keep the Markdown generated from the catalog. For a requested change to the Markdown format, edit the generator and regenerate.

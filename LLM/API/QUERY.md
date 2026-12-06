# Query the catalog in Copilot Studio

The catalog action reads the local JSON on the server. It returns counts, grouped totals, or a page of matching feature records. The agent receives only the result.

## Connect the action

1. Deploy `LLM/API/query.py` as a WSGI application using `LLM.API.query:application` from the repository root and deploy `Business_Central_Updates.json` in the parent folder of `LLM/`. Serve the application at an HTTPS endpoint reachable from Copilot Studio.
2. In [catalog-api.json](catalog-api.json), replace `catalog.example.com` with that endpoint's host. Import the Swagger definition as a custom connector in Power Platform and add **Query Business Central History** as a tool in the agent.
3. Use the feature Markdown folders as the semantic knowledge source. Adapt the [Copilot instructions](COPILOT.md) to the connector fields and pagination described below.

The GitHub Pages site serves static files. The query service needs its own runtime. For a local test, run `python3 LLM/API/query.py` and open the query below.

```sh
curl -G http://127.0.0.1:8765/catalog \
  --data-urlencode mode=count \
  --data-urlencode fromVersion=26 \
  --data-urlencode toVersion=30 \
  --data-urlencode functionalArea=Finance \
  --data-urlencode changeType=Addition,Enhancement
```

## Input and output

- Combine filters across fields with AND. Separate alternative values in the same field with commas. Matching is case-insensitive.
- Use inclusive `fromVersion` and `toVersion` bounds. A major-only bound includes all documented releases for that major. A minor-specific bound excludes unknown minors in the corresponding major.
- Use `text` for word matching on titles and descriptions. For conceptual terms or translations, use semantic search to find the catalog terminology first. Text matching alone cannot establish that all semantic matches were found.
- Use `mode=count` for the total, `mode=group` with `groupBy` for a breakdown, or `mode=list` for feature records with version, description and source links. Fetch further pages using `nextOffset`. A null group value means the catalog lacks that property.

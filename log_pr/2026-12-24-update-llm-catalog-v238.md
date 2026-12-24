# Refresh LLM knowledge base from catalog V238

- Scope: regenerate the LLM knowledge base from the published V238 JSON catalog. Baseline and resulting workbook: V238 (unchanged).
- Catalog features added: 0. Catalog features modified: 0.
- Other changes: refresh 1,178 individual feature documents and indexes; preserve records with an unspecified major version in an unversioned index; update the generator and README to support them.
- Verification: `python3 LLM/generate.py --check` passes with 1,178 feature documents and 85 indexes. Checked 4,258 local index links; none were broken. `git diff --check` passes.
- Outstanding items: none for this refresh. No source reviews were conducted.

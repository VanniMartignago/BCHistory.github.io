# Query the SharePoint JSON with Power Automate

Keep the feature Markdown folder as the agent's semantic knowledge source. Place a current copy of the original catalog JSON in SharePoint and give the flow's SharePoint connection read access. The flow reads the file and returns filtered results to the agent.

## Configure the flow

1. Create an agent flow with **When an agent calls the flow** and **Respond to the agent**. Give the flow the display name you intend to use in [COPILOT.md](COPILOT.md).
2. Add text inputs for **Mode**, **Functional area**, **Product area**, **Minor release**, **Country/region**, **Change types**, **Cloud**, **On-premises**, and **Search text**. Add numeric inputs for **From major**, **To major**, **Offset**, and **Limit**. Use blank text for unused filters, zero for unused bounds and for the first offset, and a page size from 1 to 25. Send `count` or `list` as Mode.
3. Add SharePoint **Get file content using path**. Set **Site Address** to `<SHAREPOINT_SITE>` and **File Path** to `<CATALOG_JSON_PATH>`. Use your own file name and path.
4. Add **Parse JSON** named `Parse_catalog`. Use the decoded file body as Content. If the SharePoint action exposes a base64 `$content` property, decode it with `base64ToString(body('Get_file_content_using_path')?['$content'])`. Generate the schema from the actual array and allow null for optional strings. The catalog uses string versions such as `"29"` and `"29.0"`.
5. Add **Filter array** named `Filter_catalog`, using `body('Parse_catalog')` as From. Use the predicate below as a starting point. Add Compose actions with the exact names referenced below and populate them with the corresponding trigger inputs. Normalize text inputs with `toLower(trim(coalesce(..., '')))`, substituting the trigger's dynamic input for `...`. Send change types comma-separated without spaces.
6. In **Respond to the agent**, return the numeric total and the text outputs described below. Publish the flow and add it as a tool in Copilot Studio. Describe the available filters in the tool so the agent can populate them.

## Filter array predicate

Use this in advanced mode.

```text
@and(
  or(equals(outputs('From_major'), 0), greaterOrEquals(int(item()?['majorVersion']), outputs('From_major'))),
  or(equals(outputs('To_major'), 0), lessOrEquals(int(item()?['majorVersion']), outputs('To_major'))),
  or(empty(outputs('Functional_area')), equals(toLower(trim(coalesce(item()?['functionalArea'], ''))), outputs('Functional_area'))),
  or(empty(outputs('Product_area')), equals(toLower(trim(coalesce(item()?['productArea'], ''))), outputs('Product_area'))),
  or(empty(outputs('Minor_release')), equals(coalesce(item()?['minorVersion'], ''), outputs('Minor_release'))),
  or(empty(outputs('Country')), equals(toLower(trim(coalesce(item()?['countryRegion'], ''))), outputs('Country'))),
  or(empty(outputs('Change_types')), contains(split(outputs('Change_types'), ','), toLower(trim(coalesce(item()?['changeType'], ''))))),
  or(empty(outputs('Cloud')), equals(toLower(trim(coalesce(item()?['cloud'], ''))), outputs('Cloud'))),
  or(empty(outputs('On_premises')), equals(toLower(trim(coalesce(item()?['onPrem'], ''))), outputs('On_premises'))),
  or(empty(outputs('Search_text')), contains(toLower(concat(coalesce(item()?['feature'], ''), ' ', coalesce(item()?['description'], ''))), outputs('Search_text')))
)
```

Search text is a literal substring over the English catalog. Use the metadata filters alone for a complete count whenever they fully express the question. For a specific minor release, pass its full value, such as `29.0`. Use major bounds for major-version ranges.

## Return results

- **Total** (number) is `length(body('Filter_catalog'))`.
- **Items** (text) is `[]` for count mode. For list mode, it is `string(take(skip(body('Filter_catalog'), outputs('Offset')), outputs('Limit')))`. The rows include the description and source links.
- **Next offset** (text) is blank in count mode and on the last page. For list mode, return `if(less(add(outputs('Offset'), outputs('Limit')), length(body('Filter_catalog'))), string(add(outputs('Offset'), outputs('Limit'))), '')`.

Test in count mode with From major `26`, To major `30`, Functional area `Finance`, and Change types `Addition,Enhancement`. The catalog used for the local test returned `34`. Then test list mode with a small limit and confirm that the next page contains distinct rows while the total stays the same.

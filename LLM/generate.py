"""Generate the Markdown knowledge base from the published catalog."""

import argparse
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CATALOG = ROOT.parent / "Business_Central_Updates.json"


def inline(value):
    """Keep Markdown syntax in catalog text from breaking headings and lists."""
    value = " ".join(str(value).split())
    return re.sub(r"([\\`*_{}\[\]<>])", r"\\\1", value)


def terms(record):
    words = " ".join(record[field] or "" for field in ("feature", "description"))
    result = []
    if re.search(r"\bsubcontract", words, re.IGNORECASE):
        result.extend(("subcontracting", "conto lavoro", "lavorazione conto terzi"))
    if re.search(r"\binvoic", words, re.IGNORECASE):
        result.append("fatturazione")
    if record["countryRegion"] == "Germany":
        result.extend(("Germany", "German localization", "Germania"))
    return result


def feature_section(record, anchor):
    lines = [f'<a id="{anchor}"></a>', f"## {inline(record['feature'])}"]
    metadata = (
        ("BC version", record["minorVersion"] or record["majorVersion"]),
        ("Release wave", record["releaseWave"]),
        ("Change", record["changeType"]),
        ("Product area", record["productArea"]),
        ("Functional area", record["functionalArea"]),
        ("Country/region", record["countryRegion"]),
        ("Status", record["releaseStatus"]),
        ("Preview", record["previewDate"]),
        ("GA", record["gaDate"]),
        ("Cloud", record["cloud"]),
        ("On-premises", record["onPrem"]),
    )
    lines.extend(["", " · ".join(f"**{label}** {inline(value)}" for label, value in metadata if value)])
    if record["description"]:
        lines.extend(["", inline(record["description"])])
    keywords = terms(record)
    if keywords:
        lines.extend(["", "**Search terms** " + ", ".join(keywords)])
    sources = []
    for field, label in (
        ("primarySource", "Primary source"),
        ("officialDocumentation", "Official documentation"),
        ("blogSource", "Blog source"),
    ):
        url = record[field]
        if url and url.startswith(("https://", "http://")):
            url = url.replace(" ", "%20").replace("<", "%3C").replace(">", "%3E")
            sources.append(f"[{label}](<{url}>)")
    if sources:
        lines.extend(["", " · ".join(sources)])
    return "\n".join(lines)


def render(catalog):
    versions = defaultdict(list)
    indexes = {}
    for field in ("productArea", "functionalArea", "countryRegion", "changeType"):
        indexes[field] = defaultdict(list)
    for record in catalog:
        versions[int(record["majorVersion"])].append(record)

    files = {}
    version_links = []
    for version, records in sorted(versions.items()):
        filename = f"catalog/bc-{version}.md"
        sections = [f"# Business Central {version} feature history"]
        version_links.append(f"- [BC {version}](../{filename}) ({len(records)})")
        for number, record in enumerate(records, 1):
            anchor = f"bc-{version}-feature-{number}"
            sections.append(feature_section(record, anchor))
            label = inline(record["minorVersion"] or record["majorVersion"])
            title = inline(record["feature"])
            link = f"- [BC {label} · {title}](../{filename}#{anchor})"
            for field, groups in indexes.items():
                if record[field]:
                    groups[record[field]].append(link)
        files[filename] = "\n\n".join(sections) + "\n"

    files["indexes/versions.md"] = "# Versions\n\n" + "\n".join(version_links) + "\n"
    for field, name in (
        ("productArea", "Product areas"),
        ("functionalArea", "Functional areas"),
        ("countryRegion", "Countries and regions"),
        ("changeType", "Change types"),
    ):
        sections = [f"# {name}"]
        for label, links in sorted(indexes[field].items(), key=lambda pair: pair[0].casefold()):
            sections.append(f"## {inline(label)}\n\n" + "\n".join(links))
        files[f"indexes/{field}.md"] = "\n\n".join(sections) + "\n"
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check that generated files match the catalog.")
    args = parser.parse_args()
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    files = render(catalog)
    existing = {str(path.relative_to(ROOT)) for path in (ROOT / "catalog").glob("bc-*.md")}
    obsolete = existing - files.keys()
    if args.check:
        mismatches = [
            name for name, content in files.items()
            if not (ROOT / name).is_file() or (ROOT / name).read_text(encoding="utf-8") != content
        ]
        if mismatches or obsolete:
            parser.exit(1, "Regenerate Markdown: " + ", ".join(sorted(set(mismatches) | obsolete)) + "\n")
    else:
        for name, content in files.items():
            path = ROOT / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        for name in obsolete:
            (ROOT / name).unlink()
    print(f"{len(catalog)} features across {len(files) - 5} versions, {len(files)} Markdown files.")


if __name__ == "__main__":
    main()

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


def feature_document(record):
    lines = [f"# {inline(record['feature'])}", "", "## Properties", ""]
    metadata = (
        ("BC major version", record["majorVersion"]),
        ("BC minor release", record["minorVersion"] or "Unspecified"),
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
    lines.extend(f"- **{label}** {inline(value)}" for label, value in metadata if value)
    if record["description"]:
        lines.extend(["", "## Description", "", inline(record["description"])])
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
    lines.extend(["", "## Sources", ""])
    lines.extend(f"- {source}" for source in sources)
    if not sources:
        lines.append("No source links listed in the catalog.")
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
        version_links.extend(["", f"## BC {version} ({len(records)})", ""])
        for number, record in enumerate(records, 1):
            slug = re.sub(r"[^a-z0-9]+", "-", record["feature"].lower()).strip("-")
            filename = f"bc{version}/feature-{number:03d}-{slug[:100].rstrip('-')}.md"
            files[filename] = feature_document(record) + "\n"
            label = inline(record["minorVersion"] or record["majorVersion"])
            title = inline(record["feature"])
            link = f"- [BC {label} · {title}]({filename})"
            version_links.append(link)
            for field, groups in indexes.items():
                if record[field]:
                    groups[record[field]].append(link)

    files["index-versions.md"] = "# Versions\n" + "\n".join(version_links) + "\n"
    for field, name in (
        ("productArea", "Product areas"),
        ("functionalArea", "Functional areas"),
        ("countryRegion", "Countries and regions"),
        ("changeType", "Change types"),
    ):
        sections = [f"# {name}"]
        for label, links in sorted(indexes[field].items(), key=lambda pair: pair[0].casefold()):
            sections.append(f"## {inline(label)}\n\n" + "\n".join(links))
        files[f"index-{field}.md"] = "\n\n".join(sections) + "\n"
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check that generated files match the catalog.")
    args = parser.parse_args()
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    files = render(catalog)
    generated_paths = (*ROOT.glob("bc[0-9]*/feature-*.md"),
                       *ROOT.glob("catalog/**/bc-*.md"),
                       *ROOT.glob("index-*.md"),
                       *(ROOT / "indexes" / Path(name.removeprefix("index-"))
                         for name in files if name.startswith("index-")))
    existing = {path.relative_to(ROOT).as_posix() for path in generated_paths if path.is_file()}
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
    print(f"{len(catalog)} features across {len(files) - 5} individual feature files and 5 indexes.")


if __name__ == "__main__":
    main()

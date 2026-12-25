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
    metadata = (
        "minorVersion",
        "releaseWave",
        "productArea",
        "countryRegion",
        "functionalArea",
        "releaseStatus",
        "previewDate",
        "gaDate",
    )
    lines = ["---", f"majorVersion: {int(record['majorVersion']) if record['majorVersion'] is not None else 'null'}"]
    lines.extend(
        f"{field}: {json.dumps(record[field], ensure_ascii=False)}"
        for field in metadata
        if record[field]
    )
    tags = []
    for field in ("cloud", "onPrem"):
        if record[field] == "Yes":
            tags.append(field.lower())
    if record["changeType"]:
        tags.append(record["changeType"].lower().replace(" ", "-"))
    if tags:
        lines.append("tags:")
        lines.extend(f"  - {tag}" for tag in tags)
    lines.extend(["---", "", f"# {inline(record['feature'])}"])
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
        version = int(record["majorVersion"]) if record["majorVersion"] is not None else None
        versions[version].append(record)

    files = {}
    version_links = ["# Versions", ""]
    for version, records in sorted(versions.items(), key=lambda item: (item[0] is None, item[0] or 0)):
        folder = f"bc{version}" if version is not None else "unversioned"
        version_index = f"{folder}/index-BC{version}.md" if version is not None else f"{folder}/index.md"
        heading = f"BC {version}" if version is not None else "Version unspecified"
        version_links.append(f"- [{heading} ({len(records)})]({version_index})")
        feature_links = ["---", f"majorVersion: {'BC' + str(version) if version is not None else 'null'}", "---", "", f"# {heading}", ""]
        for record in records:
            slug = re.sub(r"[^a-z0-9]+", "-", record["feature"].lower()).strip("-")
            release = record["minorVersion"] or (f"{version}.0" if version is not None else None)
            prefix = f"bc{release}" if release else "unversioned"
            basename = f"feature-{prefix}-{slug[:100].rstrip('-')}.md"
            filename = f"{folder}/{basename}"
            if filename in files:
                raise ValueError(f"Duplicate feature filename: {filename}")
            files[filename] = feature_document(dict(record, minorVersion=release)) + "\n"
            title = inline(record["feature"])
            link_label = f"BC {inline(release)} · {title}" if release else f"Version unspecified · {title}"
            feature_links.append(f"- [{link_label}]({basename})")
            for field, groups in indexes.items():
                if record[field]:
                    groups[record[field]].append((link_label, filename))
        files[version_index] = "\n".join(feature_links) + "\n"

    files["index-versions.md"] = "\n".join(version_links) + "\n"
    for field, name in (
        ("productArea", "Product areas"),
        ("functionalArea", "Functional areas"),
        ("countryRegion", "Countries and regions"),
        ("changeType", "Change types"),
    ):
        sections = [f"# {name}"]
        area_links = []
        for label, links in sorted(indexes[field].items(), key=lambda pair: pair[0].casefold()):
            heading = inline(label)
            if field in ("productArea", "functionalArea"):
                slug = re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")
                area_index = f"{field}/index-{slug}.md"
                if area_index in files:
                    raise ValueError(f"Duplicate area index filename: {area_index}")
                property_value = json.dumps(label, ensure_ascii=False)
                files[area_index] = "\n".join([
                    "---", f"{field}: {property_value}", "---", "", f"# {heading}", "",
                    *(f"- [{title}](../{path})" for title, path in links),
                ]) + "\n"
                area_links.append(f"- [{heading} ({len(links)})]({area_index})")
            else:
                sections.append(f"## {heading}\n\n" + "\n".join(
                    f"- [{title}]({path})" for title, path in links
                ))
        if area_links:
            sections.append("\n".join(area_links))
        files[f"index-{field}.md"] = "\n\n".join(sections) + "\n"
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check that generated files match the catalog.")
    args = parser.parse_args()
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    files = render(catalog)
    generated_paths = (*ROOT.glob("bc[0-9]*/feature-*.md"),
                       *ROOT.glob("unversioned/feature-*.md"),
                       *ROOT.glob("unversioned/index.md"),
                       *ROOT.glob("bc[0-9]*/index.md"),
                       *ROOT.glob("bc[0-9]*/IndexBC[0-9]*.md"),
                       *ROOT.glob("bc[0-9]*/index-BC[0-9]*.md"),
                       *ROOT.glob("catalog/**/bc-*.md"),
                       *ROOT.glob("index-*.md"),
                       *ROOT.glob("productArea/index-*.md"),
                       *ROOT.glob("functionalArea/index-*.md"),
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
    feature_count = sum(Path(name).name.startswith("feature-") for name in files)
    print(f"{len(catalog)} features across {feature_count} individual feature files and "
          f"{len(files) - feature_count} indexes.")


if __name__ == "__main__":
    main()

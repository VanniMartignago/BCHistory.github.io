"""Read-only catalog query endpoint. Run with python3 LLM/API/query.py locally."""

import json
import re
import unicodedata
from collections import Counter
from pathlib import Path
from urllib.parse import parse_qs
from wsgiref.simple_server import make_server

CATALOG = Path(__file__).resolve().parents[2] / "Business_Central_Updates.json"
FILTERS = (
    "majorVersion", "minorVersion", "releaseWave", "productArea", "countryRegion",
    "functionalArea", "releaseStatus", "cloud", "onPrem", "changeType",
)
GROUPS = set(FILTERS)
OUTPUT = (*FILTERS, "feature", "description", "previewDate", "gaDate",
          "primarySource", "officialDocumentation", "blogSource")


def normalize(value):
    return " ".join(unicodedata.normalize("NFKC", str(value or "")).casefold().split())


def version(value):
    if not re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", value):
        raise ValueError(f"Invalid version {value!r}. Use a major or major.minor value.")
    parts = value.split(".")
    return int(parts[0]), int(parts[1]) if len(parts) == 2 else -1


def query(records, params):
    unknown = params.keys() - set(FILTERS) - {
        "fromVersion", "toVersion", "text", "groupBy", "mode", "limit", "offset",
    }
    if unknown:
        raise ValueError("Unknown parameters: " + ", ".join(sorted(unknown)))
    mode = params.get("mode", "list")
    group = params.get("groupBy")
    if mode not in {"count", "list", "group"} or (mode == "group" and group not in GROUPS):
        raise ValueError("Use mode=count, list, or group with a supported groupBy field.")
    if group and mode != "group":
        raise ValueError("groupBy requires mode=group.")
    limit, offset = int(params.get("limit", "20")), int(params.get("offset", "0"))
    if not 1 <= limit <= 100 or offset < 0:
        raise ValueError("Use limit between 1 and 100 and a nonnegative offset.")
    start = version(params["fromVersion"]) if "fromVersion" in params else (0, -1)
    end = version(params["toVersion"]) if "toVersion" in params else None
    if end and (start[0] > end[0] or start[0] == end[0] and 0 <= end[1] < start[1]):
        raise ValueError("fromVersion must precede or equal toVersion.")
    filters = {field: {normalize(v) for v in params[field].split(",")}
               for field in FILTERS if field in params}
    keywords = re.findall(r"\w+", normalize(params.get("text")))
    matches = []
    for row in records:
        release = version(row["minorVersion"] or row["majorVersion"])
        if release < start or (end and (release[0] > end[0] or
                                        end[1] >= 0 and release[0] == end[0] and release > end)):
            continue
        if end and end[1] >= 0 and release == (end[0], -1):
            continue
        if any(normalize(row.get(field)) not in values for field, values in filters.items()):
            continue
        if keywords:
            haystack = set(re.findall(r"\w+", normalize(
                f"{row.get('feature') or ''} {row.get('description') or ''}"
            )))
            if not all(word in haystack for word in keywords):
                continue
        matches.append((release, row))
    result = {"total": len(matches)}
    if mode == "group":
        counts = Counter(row.get(group) or None for _, row in matches)
        ordered = sorted(counts, key=lambda value: (
            version(str(value)) if value and group in {"majorVersion", "minorVersion"} else (0, -1),
            normalize(value)
        ))
        result["groups"] = [{"value": value, "total": counts[value]} for value in ordered]
    elif mode == "list":
        matches.sort(key=lambda pair: (pair[0], normalize(pair[1]["feature"])))
        result["items"] = [{field: row.get(field) for field in OUTPUT}
                           for _, row in matches[offset:offset + limit]]
        result["nextOffset"] = offset + limit if offset + limit < len(matches) else None
    return result


def application(environ, start_response):
    if environ["PATH_INFO"] != "/catalog":
        status, result = "404 Not Found", {"error": "Use /catalog."}
    elif environ["REQUEST_METHOD"] != "GET":
        status, result = "405 Method Not Allowed", {"error": "Use GET."}
    else:
        try:
            values = parse_qs(environ["QUERY_STRING"], keep_blank_values=True, max_num_fields=25)
            if any(len(value) != 1 for value in values.values()):
                raise ValueError("Use comma-separated values for filters instead of repeating parameters.")
            params = {key: value[0] for key, value in values.items()}
            result = query(json.loads(CATALOG.read_text(encoding="utf-8")), params)
            status = "200 OK"
        except ValueError as error:
            status, result = "400 Bad Request", {"error": str(error)}
    body = json.dumps(result, ensure_ascii=False).encode("utf-8")
    headers = [("Content-Type", "application/json; charset=utf-8"),
               ("Content-Length", str(len(body)))]
    if status.startswith("405"):
        headers.append(("Allow", "GET"))
    start_response(status, headers)
    return [body]


if __name__ == "__main__":
    with make_server("127.0.0.1", 8765, application) as server:
        server.serve_forever()

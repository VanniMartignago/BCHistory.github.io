"""Show read-only local evidence and possible catalog matches for registered URLs."""

import argparse
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

SOURCES = ('primarySource', 'officialDocumentation', 'blogSource')
STOP = set('the a an and of for from with to on in use business central dynamics microsoft update release notes new how en us'.split())
EXTRACT_PREFIX = Path('.work/full-coverage-extracts')


def load(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def words(text):
    return re.findall(r'[^\W_]+', text.casefold())


def excerpt(text, terms, size):
    positions = [pos for term in terms if (pos := text.lower().find(term.lower())) >= 0]
    start = max(0, min(positions, default=0) - size // 4)
    return text[start:start + size]


def evidence(root, record, query, extract_root=None):
    ref = record.get('extract')
    base = (extract_root or root / EXTRACT_PREFIX).resolve()
    candidates = []
    if ref:
        try:
            relative = Path(ref).relative_to(EXTRACT_PREFIX)
        except (ValueError, TypeError):
            return {'state': 'unsupported extract path'}
        path = (base / relative).resolve()
        if not path.is_relative_to(base) or path.suffix != '.json':
            return {'state': 'unsupported extract path'}
        candidates.append(path)
    # A stable URL-derived name lets another checkout find an explicitly shared extract.
    shared = (base / (hashlib.sha256(record['url'].encode('utf-8')).hexdigest() + '.json')).resolve()
    if not shared.is_relative_to(base):
        return {'state': 'unsupported extract path'}
    candidates.append(shared)
    path = next((path for path in candidates if path.is_file()), None)
    if path is None:
        return {'state': 'missing', 'path': ref} if ref else {'state': 'not recorded'}
    try:
        data = load(path)
    except (OSError, ValueError):
        return {'state': 'unreadable', 'path': str(path)}
    if not isinstance(data, dict):
        return {'state': 'unreadable', 'path': str(path)}
    if data.get('url') != record['url']:
        return {'state': 'URL mismatch'}
    text = data.get('text') or ''
    if not isinstance(text, str):
        return {'state': 'unreadable', 'path': str(path)}
    if data.get('sha256') and data['sha256'] != hashlib.sha256(text.encode('utf-8')).hexdigest():
        return {'state': 'digest mismatch', 'path': str(path)}
    # Completeness is an explicit producer assertion, never inferred from length.
    complete = data.get('complete') if type(data.get('complete')) is bool else None
    return {'state': 'saved' if text else 'no text', 'path': str(path),
            'title': data.get('title', ''), 'complete': complete,
            'retrievedAt': data.get('retrievedAt'),
            'excerpt': excerpt(text, [query] if query else [], 800), 'characters': len(text)}


def prepare_catalog(rows):
    prepared = []
    for row in rows:
        fields = []
        for field, weight in [('feature', 4), ('description', 1)] + [(k, 1) for k in SOURCES]:
            value = row.get(field) or ''
            if field in SOURCES:
                value = unquote(urlsplit(value).path.rsplit('/', 1)[-1])
            tokens = words(value)
            fields.append((field, weight, set(tokens), ' '.join(tokens)))
        prepared.append((row, fields))
    return prepared


def context(record, root, catalog, query, limit, extract_root):
    url = record['url']
    saved = evidence(root, record, query, extract_root)
    slug = unquote(urlsplit(url).path.rstrip('/').split('/')[-1])
    query = query or saved.get('title') or slug
    tokens = set(words(query)) - STOP
    phrase = ' '.join(words(query))
    ranked = []
    for row, fields in catalog:
        reasons = [k + ': exact URL' for k in SOURCES if row.get(k) == url]
        score = 1000 * len(reasons)
        for field, weight, terms, joined in fields:
            hits = sorted(tokens.intersection(terms))
            if hits:
                exact = (' ' + phrase + ' ') in (' ' + joined + ' ')
                score += weight * (len(hits) + 3 * exact)
                reasons.append(field + ': ' + ', '.join(hits))
        if reasons:
            ranked.append((score, {k: row.get(k) for k in ('feature', 'minorVersion', 'countryRegion', *SOURCES)} |
                           {'descriptionExcerpt': excerpt(row.get('description') or '', [query, *sorted(tokens)], 300), 'reasons': reasons}))
    ranked.sort(key=lambda pair: -pair[0])
    return {'register': {k: record[k] for k in ('url', 'status', 'scope', 'scanDate', 'lastAttemptDate') if k in record},
            'evidence': saved, 'query': query, 'matched': len(ranked),
            'candidates': [row for _, row in ranked[:limit]]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('url', nargs='?', help='Exact canonical URL in the register')
    group.add_argument('--urls-file', type=Path, help='UTF-8 file with one exact registered URL per line')
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--extract-root', type=Path, help='Optional shared directory containing full-coverage-extracts files')
    parser.add_argument('--query', help='Feature phrase (applied to each URL); rerun with alternative wording')
    parser.add_argument('--limit', type=int, default=5)
    args = parser.parse_args()
    if args.limit < 1:
        parser.error('--limit must be positive')
    root = args.root.resolve()
    urls = list(dict.fromkeys(line.strip() for line in args.urls_file.read_text(encoding='utf-8-sig').splitlines() if line.strip())) if args.urls_file else [args.url]
    if not urls:
        parser.error('--urls-file must contain at least one URL')
    register = {}
    duplicates = set()
    for row in load(root / 'source_archive/scanned_urls.json'):
        url = row['url']
        if url in register:
            duplicates.add(url)
        register[url] = row
    invalid = [url for url in urls if url not in register or url in duplicates]
    if invalid:
        parser.error('expected one exact registered canonical URL for each input: ' + ', '.join(invalid))
    catalog = prepare_catalog(load(root / 'Business_Central_Updates.json'))
    results = [context(register[url], root, catalog, args.query, args.limit, args.extract_root) for url in urls]
    print(json.dumps(results if args.urls_file else results[0], indent=2))


if __name__ == '__main__':
    main()

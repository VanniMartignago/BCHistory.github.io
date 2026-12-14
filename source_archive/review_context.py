"""Show local evidence and possible catalog matches for one exact registered URL."""

import argparse
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit


SOURCES = ('primarySource', 'officialDocumentation', 'blogSource')
STOP = set('the a an and of for from with to on in use business central dynamics microsoft update release notes new how en us'.split())


def load(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def words(text):
    return re.findall(r'[^\W_]+', text.casefold())


def excerpt(text, terms, size):
    positions = [pos for term in terms if (pos := text.lower().find(term.lower())) >= 0]
    start = max(0, min(positions, default=0) - size // 4)
    return text[start:start + size]


def evidence(root, record, query):
    ref = record.get('extract')
    if not ref:
        return {'state': 'not recorded'}
    path = (root / ref).resolve()
    if not path.is_relative_to(root / '.work/full-coverage-extracts') or path.suffix != '.json':
        return {'state': 'unsupported extract path'}
    if not path.is_file():
        return {'state': 'missing', 'path': ref}
    data = load(path)
    if data.get('url') != record['url']:
        return {'state': 'URL mismatch'}
    text = data.get('text') or ''
    return {'state': 'saved' if text else 'no text', 'path': ref, 'title': data.get('title', ''),
            'excerpt': excerpt(text, [query] if query else [], 800), 'characters': len(text)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('url', help='Exact canonical URL in the register')
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--query', help='Feature phrase; rerun with alternative wording')
    parser.add_argument('--limit', type=int, default=5)
    args = parser.parse_args()
    if args.limit < 1:
        parser.error('--limit must be positive')
    root = args.root.resolve()
    records = [r for r in load(root / 'source_archive/scanned_urls.json') if r['url'] == args.url]
    if len(records) != 1:
        parser.error('expected one exact registered canonical URL')
    record = records[0]
    saved = evidence(root, record, args.query)
    slug = unquote(urlsplit(args.url).path.rstrip('/').split('/')[-1])
    query = args.query or saved.get('title') or slug
    tokens = set(words(query)) - STOP
    phrase = ' '.join(words(query))
    ranked = []
    for row in load(root / 'Business_Central_Updates.json'):
        reasons = [k + ': exact URL' for k in SOURCES if row.get(k) == args.url]
        score = 1000 * len(reasons)
        for field, weight in [('feature', 4), ('description', 1)] + [(k, 1) for k in SOURCES]:
            value = row.get(field) or ''
            if field in SOURCES:
                value = unquote(urlsplit(value).path.rsplit('/', 1)[-1])
            terms = words(value)
            hits = sorted(tokens.intersection(terms))
            if hits:
                exact = (' ' + phrase + ' ') in (' ' + ' '.join(terms) + ' ')
                score += weight * (len(hits) + 3 * exact)
                reasons.append(field + ': ' + ', '.join(hits))
        if reasons:
            ranked.append((score, {k: row.get(k) for k in ('feature', 'minorVersion', 'countryRegion', *SOURCES)} |
                           {'descriptionExcerpt': excerpt(row.get('description') or '', [query, *sorted(tokens)], 300), 'reasons': reasons}))
    ranked.sort(key=lambda pair: -pair[0])
    print(json.dumps({'register': {k: record[k] for k in ('url', 'status', 'scope', 'scanDate', 'lastAttemptDate') if k in record},
                      'evidence': saved, 'query': query, 'matched': len(ranked),
                      'candidates': [row for _, row in ranked[:args.limit]]}, indent=2))


if __name__ == '__main__':
    main()

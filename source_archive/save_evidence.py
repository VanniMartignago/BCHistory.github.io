"""Save an explicitly classified local source extract in a shared evidence directory."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--url', required=True, help='Exact canonical URL already in the register')
    parser.add_argument('--text-file', type=Path, required=True, help='UTF-8 source text already retrieved')
    parser.add_argument('--extract-root', type=Path, required=True, help='Explicit persistent shared evidence directory')
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--completeness', required=True, choices=('complete', 'partial', 'unknown'), help='Reviewer assertion; not proof of completeness')
    parser.add_argument('--retrieved-at', required=True, help='Retrieval timestamp or date')
    parser.add_argument('--title', default='')
    parser.add_argument('--replace', action='store_true', help='Replace existing evidence for this exact URL')
    args = parser.parse_args()
    register = json.loads((args.root / 'source_archive/scanned_urls.json').read_text(encoding='utf-8-sig'))
    if sum(row.get('url') == args.url for row in register) != 1:
        parser.error('expected one exact registered canonical URL')
    text = args.text_file.read_text(encoding='utf-8-sig')
    if not text.strip():
        parser.error('source text must not be empty')
    base = args.extract_root.resolve()
    base.mkdir(parents=True, exist_ok=True)
    output = base / (hashlib.sha256(args.url.encode('utf-8')).hexdigest() + '.json')
    # Never silently replace evidence; partial and complete extracts are both user data.
    if output.exists() and not args.replace:
        parser.error('evidence already exists; use --replace only after reviewing it')
    data = {'url': args.url, 'title': args.title, 'text': text, 'retrievedAt': args.retrieved_at,
            'complete': {'complete': True, 'partial': False, 'unknown': None}[args.completeness],
            'sha256': hashlib.sha256(text.encode('utf-8')).hexdigest()}
    with tempfile.NamedTemporaryFile('w', encoding='utf-8', dir=base, delete=False) as tmp:
        tmp_path = Path(tmp.name)
        try:
            json.dump(data, tmp, ensure_ascii=False, indent=2)
            tmp.write('\n')
        except BaseException:
            tmp_path.unlink(missing_ok=True)
            raise
    try:
        if args.replace:
            tmp_path.replace(output)
        else:
            # Atomic create without overwriting a concurrently created extract.
            os.link(tmp_path, output)
            tmp_path.unlink()
    except BaseException:
        tmp_path.unlink(missing_ok=True)
        raise
    print(json.dumps({'url': args.url, 'path': str(output), 'complete': data['complete'], 'sha256': data['sha256']}))


if __name__ == '__main__':
    main()

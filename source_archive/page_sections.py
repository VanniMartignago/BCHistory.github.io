"""Inspect a locally saved page as bounded sections without printing it all."""

import argparse
import re
from pathlib import Path


def sections(text, size):
    # Consecutive chunks cover every character. No semantic filtering is done.
    return [text[i:i + size] for i in range(0, len(text), size)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('text_file', type=Path, help='Previously retrieved plain-text source')
    parser.add_argument('--size', type=int, default=2400, help='Characters per section (max 4000)')
    parser.add_argument('--section', type=int, help='Print one 1-based section')
    parser.add_argument('--offset', type=int, default=0, help='Number of index entries to skip')
    parser.add_argument('--limit', type=int, default=20, help='Maximum index entries')
    args = parser.parse_args()
    if not 1 <= args.size <= 4000 or args.offset < 0 or not 1 <= args.limit <= 100:
        parser.error('size must be 1..4000, offset nonnegative and limit 1..100')
    chunks = sections(args.text_file.read_text(encoding='utf-8'), args.size)
    if args.section is not None:
        if not 1 <= args.section <= len(chunks):
            parser.error('section number out of range')
        print(chunks[args.section - 1], end='')
        return
    print(f'sections={len(chunks)}; index offset={args.offset}; page size={args.limit}')
    for i, chunk in enumerate(chunks[args.offset:args.offset + args.limit], args.offset + 1):
        preview = re.sub(r'\s+', ' ', chunk).strip()[:90]
        print(f'{i}: {preview}')


if __name__ == '__main__':
    main()

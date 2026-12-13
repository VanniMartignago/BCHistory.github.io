"""Check a requested URL review count against the register without modifying it."""

import argparse
import json
import re
import subprocess
from pathlib import Path


def completed_reviews(baseline, current, reviewed):
    """Only credit explicitly reviewed destinations newly completed in this batch."""
    previous = {row["url"]: row for row in baseline}
    completed = set()
    for row in current:
        url = row["url"]
        if url not in reviewed or row["status"] != "processed" or not row.get("scanDate"):
            continue
        if any(row.get(key) and row[key] != url for key in ("redirectUrl", "finalUrl")):
            continue
        old = previous.get(url)
        if old and old["status"] not in {"retry", "error"}:
            continue
        scope = (row.get("scope") or "").strip()
        if not scope or (old and scope == (old.get("scope") or "").strip()):
            continue
        completed.add(url)
    return completed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", required=True, type=int, help="Requested number of reviews")
    parser.add_argument("--baseline", required=True, help="Commit hash before the first review")
    parser.add_argument("--reviews", required=True, type=Path, help="One reviewed canonical URL per line")
    args = parser.parse_args()
    if args.target < 1 or not re.fullmatch(r"[a-fA-F0-9]{7,40}", args.baseline):
        parser.error("Supply a positive target and the original commit hash.")
    register = Path(__file__).resolve().with_name("scanned_urls.json")
    try:
        baseline = json.loads(subprocess.check_output(
            ["git", "show", f"{args.baseline}:source_archive/scanned_urls.json"],
            cwd=register.parent,
        ))
        current = json.loads(register.read_text(encoding="utf-8"))
        reviewed = {line.strip() for line in args.reviews.read_text(encoding="utf-8").splitlines()
                    if line.strip()}
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.error(str(error))

    completed = completed_reviews(baseline, current, reviewed)
    remaining = max(0, args.target - len(completed))
    print(f"target={args.target} completed={len(completed)} remaining={remaining} "
          f"uncredited={len(reviewed - completed)}")
    if remaining:
        print("CONTINUE")
        return 1
    print("TARGET REACHED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

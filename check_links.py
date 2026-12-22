"""Check relative file links in Markdown documentation."""

import argparse
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

LINK = re.compile(r"!?\[[^\]\n]*\]\(\s*(?:<([^>\n]+)>|([^\s)]+))")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")


def missing_links(file):
    fence = None
    for number, line in enumerate(file.read_text(encoding="utf-8").splitlines(), 1):
        marker = FENCE.match(line)
        if marker:
            run, tail = marker.groups()
            if fence is None:
                fence = run
            elif run.startswith(fence) and not tail.strip():
                fence = None
            continue
        if fence:
            continue
        line = re.sub(r"(`+)\S.*?\1", "", line)
        for match in LINK.finditer(line):
            target = match.group(1) or match.group(2)
            url = urlsplit(target)
            if url.scheme or url.netloc or not url.path or url.path.startswith("/"):
                continue
            if not (file.parent / unquote(url.path)).exists():
                yield number, target


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", type=Path, default=Path("."))
    args = parser.parse_args()
    if not args.path.exists():
        parser.error(f"path does not exist: {args.path}")
    files = sorted(args.path.rglob("*.md")) if args.path.is_dir() else [args.path]
    count = 0
    for file in files:
        for line, target in missing_links(file):
            print(f"{file}:{line}: missing target {target}")
            count += 1
    print(f"Checked {len(files)} Markdown file(s), found {count} missing target(s).")
    return int(count > 0)


if __name__ == "__main__":
    raise SystemExit(main())

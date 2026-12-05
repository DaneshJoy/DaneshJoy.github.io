#!/usr/bin/env python3
"""Check internal links of an assembled site directory (stdlib only, offline).

Walks every *.html under --root and resolves each href/src that is
root-relative or relative. A target that ends in "/" (or resolves to a
directory) must contain index.html. Also asserts every course url in
courses/data/registry.json resolves to an index.html, which covers course
pages even though the Portal renders its cards with JS.

    python3 website/orchestrator/check-links.py --root dist
"""
import argparse
import html.parser
import json
import os
import pathlib
import sys

EXTERNAL = ("http://", "https://", "mailto:", "tel:", "javascript:", "data:", "//")


class Collector(html.parser.HTMLParser):
    """Collect href/src attribute values from one page."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.refs = []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in ("href", "src") and value:
                self.refs.append(value)


def clean(ref):
    """Strip #fragment and ?query; None if the rest is external or empty."""
    ref = ref.split("#", 1)[0].split("?", 1)[0]
    if not ref or ref.startswith(EXTERNAL):
        return None
    return ref


def resolve(root, page, ref):
    """Site path a reference points at, from a root-relative or relative ref."""
    if ref.startswith("/"):
        return root / ref.lstrip("/")
    return page.parent / ref


def broken(target, trailing_slash):
    """True if target is missing, or is a dir (or had a trailing /) with no index.html."""
    if trailing_slash or target.is_dir():
        return not (target / "index.html").is_file()
    return not target.is_file()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=pathlib.Path,
        default=pathlib.Path(__file__).resolve().parents[2] / "dist",
        help="Assembled site directory to check",
    )
    root = parser.parse_args().root.resolve()
    if not (root / "index.html").is_file():
        print(f"ERROR: {root}/index.html is missing; run assemble.py first.", file=sys.stderr)
        return 1

    pages = links = 0
    broken_refs = []  # (page, ref)
    for dirpath, dirs, files in os.walk(root):
        dirs.sort()
        for name in files:
            if not name.endswith(".html"):
                continue
            page = pathlib.Path(dirpath) / name
            pages += 1
            try:
                text = page.read_text(encoding="utf-8", errors="replace")
            except OSError as exc:
                broken_refs.append((page, f"<unreadable: {exc}>"))
                continue
            collector = Collector()
            collector.feed(text)
            for ref in collector.refs:
                kept = clean(ref)
                if kept is None:
                    continue
                links += 1
                if broken(resolve(root, page, kept), ref.endswith("/")):
                    broken_refs.append((page, ref))

    registry = root / "courses" / "data" / "registry.json"
    if not registry.is_file():
        print("ERROR: courses/data/registry.json is missing.", file=sys.stderr)
        print("Run: python3 website/orchestrator/build-registry.py --root <root>", file=sys.stderr)
        return 1
    data = json.loads(registry.read_text(encoding="utf-8"))
    for course in data.get("courses", []):
        url = course.get("url", "")
        links += 1
        target = root / url.strip("/")
        if not (target / "index.html").is_file():
            broken_refs.append((registry, f"registry url {url} (course {course.get('id')})"))

    for page, ref in broken_refs:
        print(f"BROKEN: {ref}  (referenced in {page})")
    print(f"checked {pages} pages, {links} links, {len(broken_refs)} broken")
    return 1 if broken_refs else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Build courses/data/registry.json from sibling course manifests.

Collects course.json from the course checkouts under --root, validates them
against courses/data/centers.json, and writes the Portal registry. The file is
generated at build time and never committed.

    python3 website/orchestrator/build-registry.py --root .
"""
import argparse
import json
import pathlib
import re
import sys

KEBAB = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def fail(msg):
    print(f"ERROR: {msg}", file=sys.stderr)
    sys.exit(1)


def load_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except OSError as exc:
        fail(f"{path}: cannot read ({exc})")
    except json.JSONDecodeError as exc:
        fail(f"{path}: invalid JSON ({exc})")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=pathlib.Path,
        default=pathlib.Path(__file__).resolve().parents[2],
        help="Directory containing website/, courses/ and course checkouts",
    )
    root = parser.parse_args().root.resolve()
    data = root / "courses" / "data"

    centers_doc = load_json(data / "centers.json")
    centers = centers_doc.get("centers", [])
    if not centers:
        fail("centers.json has no centers")
    center_ids = set()
    for c in centers:
        cid = c.get("id", "")
        if not KEBAB.match(cid):
            fail(f"center id not kebab-case: {cid!r}")
        if cid in center_ids:
            fail(f"duplicate center id: {cid}")
        center_ids.add(cid)
    centers.sort(key=lambda c: (c.get("order", 0), c["id"]))

    courses, seen = [], set()
    for d in sorted(root.iterdir()):
        if not d.is_dir():
            continue
        manifest = d / "course.json"
        if not manifest.is_file():
            continue
        m = load_json(manifest)
        cid = m.get("id", "")
        if not KEBAB.match(cid):
            fail(f"{d.name}: course id not kebab-case: {cid!r}")
        if cid != d.name:
            fail(f"{d.name}: course id {cid!r} != directory name")
        if cid in seen:
            fail(f"duplicate course id: {cid}")
        seen.add(cid)
        cs = m.get("centers") or []
        if not cs:
            fail(f"{cid}: no centers")
        for x in cs:
            if x not in center_ids:
                fail(f"{cid}: unknown center {x!r} (see courses/data/centers.json)")
        locale = m.get("defaultLocale", "fa")
        for field in ("title", "summary"):
            if not (m.get(field) or {}).get(locale):
                fail(f"{cid}: {field}.{locale} is empty")
        if m.get("status") == "draft":
            print(f"skip draft: {cid}")
            continue
        courses.append({
            "id": cid,
            "url": f"/courses/{cid}/",
            "title": m.get("title", {}),
            "summary": m.get("summary", {}),
            "centers": cs,
            "tags": m.get("tags", []),
            "level": m.get("level"),
            "cover": m.get("cover"),
            "status": m.get("status", "published"),
            "order": m.get("order", 0),
            "defaultLocale": locale,
            "locales": m.get("locales", [locale]),
            "lessonCount": len(m.get("lessons") or []),
        })

    courses.sort(key=lambda c: (c.get("order", 0), c["id"]))
    out = {"schemaVersion": 1, "centers": centers, "courses": courses}
    (data / "registry.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"registry: {len(centers)} centers, {len(courses)} courses -> {data / 'registry.json'}")


if __name__ == "__main__":
    main()

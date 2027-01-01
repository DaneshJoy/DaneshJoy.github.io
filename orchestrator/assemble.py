#!/usr/bin/env python3
"""Assemble the unified static site from sibling source checkouts.

Mirrors workspace-tools/preview.py but copies instead of symlinking, so the
result can be uploaded as a GitHub Pages artifact. Layout:

    <out>/                        website files
    <out>/courses/                Portal (courses repo)
    <out>/courses/<id>/           one directory per course

When a course has a VitePress build (.vitepress/dist), its pages are copied in
alongside the landing index.html and the two assets trees are merged. Courses
without a build are copied verbatim.

    python3 website/orchestrator/assemble.py --root . --out dist
"""
import argparse
import json
import pathlib
import re
import shutil
import sys

WEBSITE_FILES = (
    "index.html",
    "about.html",
    "contact.html",
    "projects.html",
    "404.html",
    "projects",
    "assets",
    # Legacy project-page paths retired when Pages moves to this repo.
    "ai_bme_intro",
    "ai-bme-intro",
    "machine_learning",
    "machine-learning",
    "english_for_bme",
    "english-for-bme",
    "spr",
)

COURSE_ID = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
IGNORE = shutil.ignore_patterns("node_modules", ".*")


def fail(msg):
    print(f"ERROR: {msg}", file=sys.stderr)
    sys.exit(1)


def copy_entry(src, dest):
    if src.is_dir():
        shutil.copytree(src, dest, ignore=IGNORE, dirs_exist_ok=True)
    else:
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dest)


def copy_entries(src_dir, dest_dir, skip=()):
    for entry in sorted(src_dir.iterdir()):
        if entry.name.startswith(".") or entry.name == "node_modules" or entry.name in skip:
            continue
        copy_entry(entry, dest_dir / entry.name)


def copy_course(repo, dest):
    """Copy one course into dest; True when a VitePress build was merged in."""
    dist = repo / ".vitepress" / "dist"
    if not (dist / "index.html").is_file():
        copy_entries(repo, dest)
        return False

    copy_entries(repo, dest, skip={"index.html", "assets"})
    shutil.copy2(repo / "index.html", dest / "index.html")

    for source in (repo / "assets", dist / "assets"):
        if source.is_dir():
            shutil.copytree(source, dest / "assets", ignore=IGNORE, dirs_exist_ok=True)

    for entry in sorted(dist.iterdir()):
        if entry.name.startswith(".") or entry.name in {"index.html", "assets", "node_modules"}:
            continue
        copy_entry(entry, dest / entry.name)
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=pathlib.Path,
        default=pathlib.Path(__file__).resolve().parents[2],
        help="Directory containing website/, courses/ and course checkouts",
    )
    parser.add_argument(
        "--out",
        type=pathlib.Path,
        default=None,
        help="Output directory (default: <root>/dist)",
    )
    args = parser.parse_args()
    root = args.root.resolve()
    out = (args.out or root / "dist").resolve()

    website = root / "website"
    if not (website / "index.html").is_file():
        fail(f"{website}: website/index.html not found; wrong --root?")

    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)

    for name in WEBSITE_FILES:
        source = website / name
        if source.exists():
            copy_entry(source, out / name)

    courses_out = out / "courses"
    courses_out.mkdir(parents=True)
    copy_entries(root / "courses", courses_out)

    built, plain = [], []
    for repo in sorted(root.iterdir()):
        if not repo.is_dir() or repo.name in {"website", "courses"}:
            continue
        manifest = repo / "course.json"
        if not manifest.is_file():
            continue
        try:
            doc = json.loads(manifest.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            fail(f"{manifest}: cannot read ({exc})")
        cid = str(doc.get("id") or "")
        if not COURSE_ID.fullmatch(cid):
            fail(f"{manifest}: invalid course id {cid!r}")
        if cid != repo.name:
            fail(f"{manifest}: course id {cid!r} != directory name {repo.name!r}")
        dest = courses_out / cid
        if dest.exists():
            fail(f"duplicate course id: {cid}")
        dest.mkdir()
        (built if copy_course(repo, dest) else plain).append(cid)

    print(f"assembled {len(built) + len(plain)} courses into {out}")
    print(f"  built: {', '.join(built) or '-'}")
    print(f"  plain: {', '.join(plain) or '-'}")


if __name__ == "__main__":
    main()

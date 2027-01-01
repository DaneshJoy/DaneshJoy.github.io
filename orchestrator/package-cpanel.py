#!/usr/bin/env python3
"""Package the assembled site as a cPanel shared-hosting release ZIP.

Rebuilds VitePress courses whose lesson sources are newer than their last
build, then runs the standard orchestrator steps (registry, assemble, link
check), adds the cPanel .htaccess profile, and verifies that every internal
href/src matches the exact case of a real file (the host filesystem is
case-sensitive; the Windows dev machine is not). Writes:

    <out>/daneshjoy-cpanel.zip   site at the ZIP root, ready to Extract in
                                 the domain's Document Root
    <out>/manifest.txt           release record, kept next to the ZIP so it
                                 is never uploaded or served

    python3 website/orchestrator/package-cpanel.py --root . [--out dist-cpanel]

See website/docs/deploy/cpanel.md for the upload procedure.
"""
import argparse
import html.parser
import os
import pathlib
import posixpath
import re
import shutil
import subprocess
import sys
import tempfile
import time
import zipfile
from urllib.parse import unquote

HERE = pathlib.Path(__file__).resolve().parent
PROFILE_HTACCESS = HERE.parent / "deploy" / "cpanel" / ".htaccess"
ZIP_NAME = "daneshjoy-cpanel.zip"
MANIFEST_NAME = "manifest.txt"
COURSE_ID = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
BUILD_SOURCES = ("docs", "scripts", ".vitepress/config.mts", ".vitepress/theme", "package.json")
EXTERNAL = ("http://", "https://", "mailto:", "tel:", "javascript:", "data:", "//")
ENV = dict(os.environ, PYTHONUTF8="1")


def fail(msg):
    print(f"ERROR: {msg}", file=sys.stderr)
    raise SystemExit(1)


def newest_mtime(target):
    """Newest mtime of target (file or tree), skipping hidden files and node_modules."""
    try:
        if target.is_file():
            return target.stat().st_mtime
    except OSError:
        return 0.0
    newest = 0.0
    for entry in target.rglob("*"):
        if entry.name.startswith(".") or "node_modules" in entry.parts:
            continue
        try:
            newest = max(newest, entry.stat().st_mtime)
        except OSError:
            pass
    return newest


def ensure_build(repo):
    """Rebuild a VitePress course when its output is missing or stale; fail on error."""
    if not (repo / ".vitepress" / "config.mts").is_file():
        return
    marker = repo / ".vitepress" / "dist" / "index.html"
    if marker.is_file():
        built_at = marker.stat().st_mtime
        if not any(newest_mtime(repo / name) > built_at for name in BUILD_SOURCES):
            return
    npm = shutil.which("npm")
    if not npm:
        fail(f"{repo.name}: npm not found; install Node.js or build the course first")
    shell = os.name == "nt"
    if not (repo / "node_modules").is_dir():
        print(f"installing dependencies: {repo.name}", file=sys.stderr)
        result = subprocess.run([npm, "ci", "--no-audit", "--no-fund"], cwd=repo, shell=shell, env=ENV)
        if result.returncode != 0:
            fail(f"{repo.name}: npm ci failed")
    print(f"building {repo.name} (lesson sources changed)...", file=sys.stderr)
    result = subprocess.run([npm, "run", "build"], cwd=repo, shell=shell, env=ENV)
    if result.returncode != 0:
        fail(f"{repo.name}: npm run build failed")
    if not marker.is_file():
        fail(f"{repo.name}: build produced no .vitepress/dist/index.html")


class RefCollector(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.refs = []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in ("href", "src") and value:
                self.refs.append(value)


def clean_ref(ref):
    ref = ref.split("#", 1)[0].split("?", 1)[0]
    if not ref or ref.startswith(EXTERNAL):
        return None
    return ref


def case_check(site):
    """Return (checked refs, mismatches) for exact-case existence of internal href/src."""
    listings = {}

    def entries(directory):
        if directory not in listings:
            try:
                listings[directory] = {entry.name for entry in directory.iterdir()}
            except OSError:
                listings[directory] = set()
        return listings[directory]

    checked = 0
    mismatches = []
    for page in sorted(site.rglob("*.html")):
        page_rel = page.relative_to(site).as_posix()
        rel_dir = posixpath.dirname(page_rel)
        collector = RefCollector()
        collector.feed(page.read_text(encoding="utf-8", errors="replace"))
        for ref in collector.refs:
            kept = clean_ref(ref)
            if kept is None:
                continue
            checked += 1
            path = unquote(kept)
            if path.startswith("/"):
                rel = path.lstrip("/")
            else:
                rel = posixpath.normpath(posixpath.join(rel_dir, path))
                if rel == ".":
                    rel = ""
                if rel == ".." or rel.startswith("../"):
                    mismatches.append((page_rel, ref))
                    continue
            current = site
            for segment in (s for s in rel.split("/") if s):
                if segment not in entries(current):
                    mismatches.append((page_rel, ref))
                    break
                current = current / segment
    return checked, mismatches


def run_step(label, cmd):
    result = subprocess.run(
        [sys.executable, str(HERE / cmd[0])] + cmd[1:],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=ENV,
    )
    if result.stdout:
        print(result.stdout.rstrip())
    if result.stderr:
        print(result.stderr.rstrip(), file=sys.stderr)
    if result.returncode != 0:
        fail(f"{label} failed (exit {result.returncode})")
    return result.stdout.strip()


def git_state(repo):
    try:
        head = subprocess.run(
            ["git", "-C", str(repo), "rev-parse", "HEAD"],
            capture_output=True, text=True, check=True,
        ).stdout.strip()
        dirty = subprocess.run(
            ["git", "-C", str(repo), "status", "--porcelain"],
            capture_output=True, text=True, check=True,
        ).stdout.strip()
        return head + (" (dirty)" if dirty else "")
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


def tool_version(name):
    npm = shutil.which(name)
    if not npm:
        return "n/a"
    try:
        result = subprocess.run([npm, "--version"], capture_output=True, text=True, check=True)
        return result.stdout.strip().splitlines()[0]
    except (OSError, subprocess.CalledProcessError, IndexError):
        return "n/a"


def zip_site(site, zip_path):
    files = sorted(path for path in site.rglob("*") if path.is_file())
    temp_zip = zip_path.with_name(zip_path.name + ".tmp")
    temp_zip.unlink(missing_ok=True)
    try:
        with zipfile.ZipFile(temp_zip, "w", zipfile.ZIP_DEFLATED) as archive:
            for path in files:
                archive.write(path, path.relative_to(site).as_posix())
        os.replace(temp_zip, zip_path)
    finally:
        temp_zip.unlink(missing_ok=True)
    return len(files)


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
        help="Output directory (default: <root>/dist-cpanel)",
    )
    args = parser.parse_args()
    root = args.root.resolve()
    out = (args.out or root / "dist-cpanel").resolve()

    if not (root / "website" / "index.html").is_file():
        fail(f"{root / 'website' / 'index.html'} not found; wrong --root?")
    if not PROFILE_HTACCESS.is_file():
        fail(f"{PROFILE_HTACCESS} not found")

    courses = []
    for repo in sorted(root.iterdir()):
        if not repo.is_dir() or repo.name in {"website", "courses"}:
            continue
        manifest = repo / "course.json"
        if not manifest.is_file():
            continue
        if not COURSE_ID.fullmatch(repo.name):
            fail(f"{repo.name}: directory name is not a valid course id")
        ensure_build(repo)
        courses.append(repo)

    run_step("build-registry.py", ["build-registry.py", "--root", str(root)])

    staging = pathlib.Path(tempfile.mkdtemp(prefix="daneshjoy-cpanel-"))
    try:
        site = staging / "site"
        run_step(
            "assemble.py",
            ["assemble.py", "--root", str(root), "--out", str(site)],
        )
        shutil.copy2(PROFILE_HTACCESS, site / ".htaccess")
        if (site / "CNAME").exists():
            (site / "CNAME").unlink()
            print("removed CNAME from cPanel artifact", file=sys.stderr)
        if not (site / ".htaccess").is_file():
            fail("cPanel profile .htaccess missing from staging")

        links_output = run_step("check-links.py", ["check-links.py", "--root", str(site)])
        links_summary = links_output.splitlines()[-1] if links_output else "n/a"

        checked, mismatches = case_check(site)
        if mismatches:
            for page, ref in mismatches[:50]:
                print(f"CASE MISMATCH: {ref}  (referenced in {page})", file=sys.stderr)
            fail(f"{len(mismatches)} reference(s) do not match the exact case of a file (would 404 on a case-sensitive server)")

        out.mkdir(parents=True, exist_ok=True)
        zip_path = out / ZIP_NAME
        file_count = zip_site(site, zip_path)
        size = zip_path.stat().st_size

        built = [repo.name for repo in courses if (repo / ".vitepress" / "dist" / "index.html").is_file()]
        plain = [repo.name for repo in courses if repo.name not in built]
        repo_lines = [f"  . {git_state(root)}"]
        repo_lines.append(f"  website {git_state(root / 'website')}")
        if (root / "courses").is_dir():
            repo_lines.append(f"  courses {git_state(root / 'courses')}")
        for repo in courses:
            repo_lines.append(f"  {repo.name} {git_state(repo)}")

        manifest = [
            "DaneshJoy cPanel release",
            f"created: {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}",
            "target: cPanel shared hosting (Apache/LiteSpeed); site at ZIP root; .htaccess included; no CNAME",
            f"zip: {ZIP_NAME} ({file_count} files, {size} bytes)",
            f"links: {links_summary}",
            f"case check: {checked} refs, 0 mismatches",
            f"node: {tool_version('node')}",
            f"npm: {tool_version('npm')}",
            f"built courses: {', '.join(built) or '-'}",
            f"plain courses: {', '.join(plain) or '-'}",
            "repos:",
        ] + repo_lines
        manifest_path = out / MANIFEST_NAME
        manifest_path.write_text("\n".join(manifest) + "\n", encoding="utf-8")

        print(f"wrote {zip_path} ({file_count} files, {size} bytes)")
        print(f"wrote {manifest_path}")
    finally:
        shutil.rmtree(staging, ignore_errors=True)


if __name__ == "__main__":
    main()

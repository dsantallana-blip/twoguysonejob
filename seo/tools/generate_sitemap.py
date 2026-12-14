#!/usr/bin/env python3
"""Regenerate sitemap.xml from the public HTML files in the repo.

Usage (from repo root):  python3 seo/tools/generate_sitemap.py

Rules: includes index.html and any */index.html (as directory URLs); skips
files whose <meta name="robots"> contains noindex, files whose canonical
points elsewhere, and paths listed in EXCLUDE. lastmod = last git commit date
touching the file (falls back to today).
"""
import datetime, pathlib, re, subprocess

BASE = "https://twoguysonejob.com"
ROOT = pathlib.Path(__file__).resolve().parents[2]
EXCLUDE = {"twoguysonejob.html"}            # duplicate of index.html, 301'd
SKIP_DIRS = {".git", "seo", "node_modules"}


def url_for(rel: pathlib.Path) -> str:
    parts = rel.as_posix()
    if parts == "index.html":
        return BASE + "/"
    if parts.endswith("/index.html"):
        return f"{BASE}/{parts[:-len('index.html')]}"
    return f"{BASE}/{parts}"


def lastmod(path: pathlib.Path) -> str:
    try:
        out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", str(path)],
                             cwd=ROOT, capture_output=True, text=True).stdout.strip()
        if out:
            return out
    except OSError:
        pass
    return datetime.date.today().isoformat()


def main() -> None:
    entries = []
    for f in sorted(ROOT.rglob("*.html")):
        rel = f.relative_to(ROOT)
        if rel.parts[0] in SKIP_DIRS or rel.as_posix() in EXCLUDE:
            continue
        head = f.read_text(encoding="utf-8", errors="ignore")[:20000]
        if re.search(r'<meta[^>]+name="robots"[^>]+noindex', head, re.I):
            continue
        loc = url_for(rel)
        m = re.search(r'<link[^>]+rel="canonical"[^>]+href="([^"]+)"', head, re.I)
        if m and m.group(1).rstrip("/") != loc.rstrip("/"):
            print(f"skip {rel}: canonical -> {m.group(1)}")
            continue
        entries.append((loc, lastmod(f)))
    body = "\n".join(f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{d}</lastmod>\n  </url>" for u, d in entries)
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           f"{body}\n</urlset>\n")
    (ROOT / "sitemap.xml").write_text(xml, encoding="utf-8")
    print(f"wrote sitemap.xml with {len(entries)} URL(s)")


if __name__ == "__main__":
    main()

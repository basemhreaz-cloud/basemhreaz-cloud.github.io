#!/usr/bin/env python3
"""Rebuild sitemap.xml from the pages that are actually on disk.

Run after adding, removing or renaming a page, before pushing:
    python3 generate-sitemap.py
Pass --check to compare with the file on disk without writing it.

Left out: pages with <meta name="robots" content="noindex...">, pages that only
redirect (meta refresh), 404.html, the index-prev copies, and the admin, old and
english-savant trees. Duplicate URLs are dropped. build.py calls this too, so a
build cannot forget a new page or list a page that must not be indexed.
"""
import os, re, sys, subprocess, datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://basemhreaz-cloud.github.io"
OUT = os.path.join(ROOT, "sitemap.xml")
# The old platform's sitemap path is still in Search Console and 404s, which reads there as
# "Couldn't fetch" forever. Serve the same file there too, written from the same string on every
# run, so the two cannot drift apart.
MIRRORS = ["english-savant/sitemap.xml"]
SKIP_DIRS = {".git", "node_modules", "assets", "audio", "fonts", "fonts-src",
             "sage", "build", "gen", "videos", "admin", "old", "english-savant"}
SKIP_FILES = {"404.html"}
PRIORITY = {"": "1.0", "en/": "0.8"}


def rel_url(rel):
    p = rel.replace(os.sep, "/")
    if p.endswith("index.html"):
        p = p[: -len("index.html")]
    return "/" + p


def indexable(path):
    txt = open(path, encoding="utf-8", errors="ignore").read(20000)
    m = re.search(r'<meta[^>]+name=["\']robots["\'][^>]*>', txt, re.I)
    if m and "noindex" in m.group(0).lower():
        return False, "noindex"
    if re.search(r'http-equiv=["\']refresh["\']', txt, re.I):
        return False, "redirect"
    if not re.search(r"<title[^>]*>\s*\S", txt, re.I):
        return False, "no title"
    return True, ""


def lastmod(rel, previous):
    try:
        d = subprocess.run(["git", "log", "-1", "--format=%cs", "--", rel], cwd=ROOT,
                           capture_output=True, text=True, timeout=20).stdout.strip()
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", d or ""):
            return d
    except Exception:
        pass
    return previous or datetime.date.today().isoformat()


def previous_lastmods():
    if not os.path.exists(OUT):
        return {}
    txt = open(OUT, encoding="utf-8").read()
    out = {}
    for block in re.findall(r"<url>.*?</url>", txt, re.S):
        loc = re.search(r"<loc>([^<]+)</loc>", block)
        lm = re.search(r"<lastmod>([^<]+)</lastmod>", block)
        if loc and lm:
            out[loc.group(1)] = lm.group(1)
    return out


def alternates(path, url):
    pair = (f'\n    <xhtml:link rel="alternate" hreflang="ar" href="{BASE}/"/>'
            f'\n    <xhtml:link rel="alternate" hreflang="en" href="{BASE}/en/"/>'
            f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE}/"/>')
    if path == "/":
        return pair if os.path.exists(os.path.join(ROOT, "en", "index.html")) else ""
    if path == "/en/":
        return pair
    if not path.startswith("/en/") and os.path.exists(os.path.join(ROOT, "en", path.lstrip("/"))):
        return (f'\n    <xhtml:link rel="alternate" hreflang="ar" href="{url}"/>'
                f'\n    <xhtml:link rel="alternate" hreflang="en" href="{BASE}/en{path}"/>'
                f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{url}"/>')
    return ""


def build():
    old = previous_lastmods()
    found, skipped = {}, []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS and not d.startswith("."))
        for name in sorted(filenames):
            if not name.endswith(".html") or name in SKIP_FILES:
                continue
            path = os.path.join(dirpath, name)
            rel = os.path.relpath(path, ROOT)
            if re.match(r"^index-prev\d*\.html$", name):
                skipped.append((rel, "legacy copy"))
                continue
            ok, why = indexable(path)
            if not ok:
                skipped.append((rel, why))
                continue
            url = BASE + rel_url(rel)
            if url in found:
                skipped.append((rel, "duplicate url"))
                continue
            found[url] = lastmod(rel, old.get(url))

    def order(u):
        p = u[len(BASE):]
        return (0, "") if p == "/" else (1, "") if p == "/en/" else (2, p) if not p.startswith("/en/") else (3, p)

    rows = []
    for url in sorted(found, key=order):
        path = url[len(BASE):]
        pri = PRIORITY.get(path) or ("0.6" if path.startswith("/en/") else "0.7")
        rows.append(f'  <url>\n    <loc>{url}</loc>\n    <lastmod>{found[url]}</lastmod>'
                    f'{alternates(path, url)}'
                    f'\n    <changefreq>monthly</changefreq>\n    <priority>{pri}</priority>\n  </url>')
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
           'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n")
    return xml, found, skipped


def main():
    xml, found, skipped = build()
    if "--check" in sys.argv:
        current = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else ""
        same = re.findall(r"<loc>([^<]+)</loc>", current) == re.findall(r"<loc>([^<]+)</loc>", xml)
        for mirror in MIRRORS:
            mp = os.path.join(ROOT, mirror)
            if not os.path.exists(mp) or open(mp, encoding="utf-8").read() != xml:
                print(f"  mirror {mirror} is STALE")
                same = False
        print(f"{len(found)} pages, {len(skipped)} left out, sitemap "
              f"{'matches' if same else 'is STALE'}")
        for rel, why in skipped:
            print(f"  left out: {rel} ({why})")
        sys.exit(0 if same else 1)
    open(OUT, "w", encoding="utf-8").write(xml)
    print(f"wrote sitemap.xml: {len(found)} pages, {len(skipped)} left out")
    for mirror in MIRRORS:
        mp = os.path.join(ROOT, mirror)
        os.makedirs(os.path.dirname(mp), exist_ok=True)
        open(mp, "w", encoding="utf-8").write(xml)
        print(f"  mirrored to {mirror}")
    for rel, why in skipped:
        print(f"  left out: {rel} ({why})")


if __name__ == "__main__":
    main()

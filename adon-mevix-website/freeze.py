"""Export the Flask site as static files.

    python freeze.py      writes dist/ with one .html file per page plus static/

Use dist/ for GitHub Pages, Netlify or any static host. Every link is
relative, so it also works from a sub-folder (username.github.io/repo/).
On a static host there is no Python, so the contact form falls back to
copying the visitor's message and showing the email address and phone.
"""
from __future__ import annotations

import posixpath
import re
import shutil
from pathlib import Path

import content
from app import app

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"


def page_paths() -> list[str]:
    paths = ["/", "/about", "/services", "/work", "/pricing", "/blog", "/contact"]
    paths += [f"/services/{s['slug']}" for s in content.SERVICES]
    paths += [f"/blog/{p['slug']}" for p in content.POSTS]
    return paths


def out_file(path: str) -> str:
    """Site path -> file in dist/: / -> index.html, /about -> about.html, /blog/x -> blog/x.html."""
    path = path.strip("/")
    return "index.html" if not path else f"{path}.html"


def relativise(html: str, current: str) -> str:
    """Rewrite site-absolute links in a page saved at `current` (e.g. services/seo.html)."""
    here = posixpath.dirname(current)

    def rel(target: str) -> str:
        return posixpath.relpath(target, here or ".")

    def page_link(m: re.Match) -> str:
        attr, path, query, frag = m.group(1), m.group(2), m.group(3) or "", m.group(4) or ""
        return f'{attr}="{rel(out_file(path))}{query}{frag}"'

    html = re.sub(r"""(["'(])/static/([^"')]+)""", lambda m: m.group(1) + rel("static/" + m.group(2)), html)
    html = html.replace('action="/api/contact"', f'action="{rel("api/contact")}"')
    return re.sub(r'(href)="(/(?!/)[^"?#]*)(\?[^"#]*)?(#[^"]*)?"', page_link, html)


def render(client, path: str, expect: int = 200) -> str:
    resp = client.get(path)
    if resp.status_code != expect:
        raise SystemExit(f"{path} failed to render: HTTP {resp.status_code}")
    return resp.get_data(as_text=True)


def export() -> int:
    if DIST.exists():
        for child in DIST.iterdir():
            shutil.rmtree(child) if child.is_dir() else child.unlink()
    DIST.mkdir(exist_ok=True)
    shutil.copytree(ROOT / "static", DIST / "static")
    count = 0
    with app.test_client() as client:
        for path in page_paths():
            target = out_file(path)
            out = DIST / target
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(relativise(render(client, path), target), encoding="utf-8")
            count += 1
        (DIST / "404.html").write_text(relativise(render(client, "/missing-page", 404), "404.html"), encoding="utf-8")
    # GitHub Pages project sites require the landing page at the artifact root.
    if not (DIST / "index.html").is_file():
        raise SystemExit("Static export did not create dist/index.html")
    (DIST / ".nojekyll").write_text("")
    return count


if __name__ == "__main__":
    n = export()
    print(f"Wrote {n} pages and 404.html to dist/")

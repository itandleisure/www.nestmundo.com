"""Schrijft sitemap.xml en robots.txt op basis van alle pagina's met een canonical-link.

Draait automatisch aan het eind van bouw.py; los draaien kan ook: python3 tools/sitemap.py
Pagina's met <meta name="robots" content="noindex"> komen niet in de sitemap.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://www.nestmundo.com"


def schrijf():
    regels = []
    for f in sorted(ROOT.rglob("index.html")):
        if ".git" in f.parts or "node_modules" in f.parts:
            continue
        html = f.read_text(encoding="utf-8")
        if re.search(r'<meta[^>]+name="robots"[^>]+noindex', html, re.I):
            continue
        m = re.search(r'<link rel="canonical" href="([^"]+)"', html)
        if not m or not m.group(1).startswith(SITE):
            continue
        alternates = re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', html)
        alt = "".join(
            f'\n    <xhtml:link rel="alternate" hreflang="{h}" href="{u}"/>' for h, u in alternates
        )
        regels.append(f"  <url>\n    <loc>{m.group(1)}</loc>{alt}\n  </url>")
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(regels) + "\n</urlset>\n"
    )
    (ROOT / "sitemap.xml").write_text(xml, encoding="utf-8")
    (ROOT / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8"
    )
    print(f"geschreven: sitemap.xml ({len(regels)} pagina's) en robots.txt")


if __name__ == "__main__":
    schrijf()

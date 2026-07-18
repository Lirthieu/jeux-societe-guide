#!/usr/bin/env python3
"""
generate_sitemap.py

Génère docs/sitemap.xml à partir des articles définis dans articles_data.py.
À lancer après generate_articles.py et le build Pelican (pelican content -o docs).

Usage : python generate_sitemap.py
"""

import os
from datetime import date

from articles_data import ARTICLES

SITE_URL = "https://lirthieu.github.io/jeux-societe-guide"

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
_DOCS_DIR = os.path.join(_SCRIPT_DIR, "..", "docs")


def build_sitemap():
    today = date.today().isoformat()
    urls = [("", "1.0")]  # page d'accueil
    for article in ARTICLES.values():
        urls.append((f"{article['slug']}.html", "0.8"))

    lines = ['<?xml version="1.0" encoding="UTF-8"?>']
    lines.append('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">')
    for path, priority in urls:
        lines.append("  <url>")
        lines.append(f"    <loc>{SITE_URL}/{path}</loc>")
        lines.append(f"    <lastmod>{today}</lastmod>")
        lines.append(f"    <priority>{priority}</priority>")
        lines.append("  </url>")
    lines.append("</urlset>")
    return "\n".join(lines)


def main():
    out_path = os.path.join(_DOCS_DIR, "sitemap.xml")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(build_sitemap())
    print(f"Sitemap généré -> {out_path}")


if __name__ == "__main__":
    main()

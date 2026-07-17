#!/usr/bin/env python3
"""
generate_articles.py

Transforme les entrées de articles_data.py en fichiers Markdown prêts pour
Pelican, avec le disclaimer d'affiliation Amazon obligatoire et des liens
de recherche Amazon (à remplacer par de vrais liens produit une fois le
compte Partenaires actif).

Usage : python generate_articles.py
Génère les fichiers dans ../content/articles/
"""

import os
from datetime import date

from articles_data import ARTICLES, amazon_search_url

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
_ARTICLES_DIR = os.path.join(_SCRIPT_DIR, "..", "content", "articles")

AMAZON_DISCLOSURE = (
    "*En tant que Partenaire Amazon, je réalise un bénéfice sur les achats "
    "remplissant les conditions requises. Cela n'affecte pas le prix que vous payez.*"
)


def render_article(article):
    lines = []
    lines.append(f"Title: {article['title']}")
    lines.append(f"Date: {date.today().isoformat()}")
    lines.append("Category: Cadeaux")
    lines.append(f"Slug: {article['slug']}")
    lines.append(f"Summary: {article['meta_description']}")
    lines.append("Status: published")
    lines.append("")
    lines.append(article["intro"])
    lines.append("")
    lines.append(AMAZON_DISCLOSURE)
    lines.append("")

    for i, item in enumerate(article["items"], start=1):
        lines.append(f"## {i}. {item['name']}")
        lines.append("")
        lines.append(item["why"])
        lines.append("")
        lines.append(f"- **Joueurs** : {item['players']}")
        lines.append(f"- **Durée** : {item['duration']}")
        lines.append(f"- **Prix indicatif** : {item['price_range']}")
        lines.append(f"- [Voir sur Amazon]({amazon_search_url(item['amazon_query'])})")
        lines.append("")

    lines.append("## En résumé")
    lines.append("")
    lines.append(article["conclusion"])
    lines.append("")

    return "\n".join(lines)


def main():
    os.makedirs(_ARTICLES_DIR, exist_ok=True)
    for key, article in ARTICLES.items():
        out_path = os.path.join(_ARTICLES_DIR, f"{article['slug']}.md")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(render_article(article))
        print(f"Article généré -> {out_path}")


if __name__ == "__main__":
    main()

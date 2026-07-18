#!/usr/bin/env python3
AUTHOR = "Le Coin Jeux"
SITENAME = "Le Coin Jeux"
SITESUBTITLE = "Guides cadeaux & accessoires pour amateurs de jeux de société"
SITEURL = ""

PATH = "content"
ARTICLE_PATHS = ["articles"]
THEME = "theme"

TIMEZONE = "Europe/Paris"
DEFAULT_LANG = "fr"

DEFAULT_PAGINATION = 10

# Désactivé pour le développement local (activé dans publishconf.py)
RELATIVE_URLS = True

FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

DEFAULT_METADATA = {
    "status": "draft",
}

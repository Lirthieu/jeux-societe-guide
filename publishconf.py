#!/usr/bin/env python3
import sys
import os

sys.path.append(os.curdir)
from pelicanconf import *

# A remplacer par le vrai nom de domaine une fois acheté
SITEURL = "https://www.lecoinjeux.example"
RELATIVE_URLS = False

FEED_ALL_ATOM = "feeds/all.atom.xml"
CATEGORY_FEED_ATOM = "feeds/{slug}.atom.xml"

DELETE_OUTPUT_DIRECTORY = True

# Sitemap simple (plugin non requis, généré par un thème compatible ou à ajouter plus tard)

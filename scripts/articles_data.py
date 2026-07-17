#!/usr/bin/env python3
"""
articles_data.py

Banque d'articles pour le site "Le Coin Jeux" (guides cadeaux et accessoires
pour amateurs de jeux de société). Même logique que topics.py côté Top 10 :
les faits (nombre de joueurs, durée, récompenses) sont vérifiables et
publics ; les prix sont donnés en fourchette indicative et DOIVENT être
revérifiés sur Amazon avant publication (ils bougent souvent).

Chaque article suit la structure :
  - slug: identifiant utilisé pour le nom de fichier et l'URL
  - title, meta_description: SEO
  - intro: paragraphe d'accroche
  - items: liste de recommandations classées, chacune avec
      name, why (pourquoi ce choix), players, duration, price_range,
      amazon_query (mot-clé de recherche Amazon, le lien affilié exact
      sera généré une fois le tag Partenaires disponible)
  - conclusion
"""

AMAZON_TAG_PLACEHOLDER = "TON-TAG-AMAZON-21"  # à remplacer une fois inscrit à Amazon Partenaires


def amazon_search_url(query, tag=AMAZON_TAG_PLACEHOLDER):
    from urllib.parse import quote_plus
    return f"https://www.amazon.fr/s?k={quote_plus(query)}&tag={tag}"


ARTICLES = {
    "cadeaux_amateur_jeux_societe": {
        "slug": "top-10-cadeaux-amateur-jeux-societe",
        "title": "Top 10 des meilleurs cadeaux pour un amateur de jeux de société",
        "meta_description": (
            "10 idées de jeux de société à offrir en cadeau, du plus accessible "
            "au plus stratégique, avec le nombre de joueurs et la durée de partie."
        ),
        "intro": (
            "Trouver le bon jeu à offrir n'est pas toujours simple : trop complexe, "
            "il rebutera un joueur occasionnel ; trop simple, il lassera un habitué. "
            "Voici 10 jeux qui ont fait leurs preuves, du plus grand public au plus "
            "exigeant, avec de quoi savoir tout de suite s'ils correspondent à la "
            "personne à qui vous pensez."
        ),
        "items": [
            {
                "name": "Sushi Go!",
                "why": "Un jeu de cartes rapide et coloré, parfait pour une première "
                       "approche du jeu de société moderne. Les règles s'expliquent en deux minutes.",
                "players": "2 à 5 joueurs",
                "duration": "15 min",
                "price_range": "10-15 €",
                "amazon_query": "Sushi Go jeu de cartes",
            },
            {
                "name": "Just One",
                "why": "Un jeu coopératif où toute la table gagne ou perd ensemble. "
                       "Idéal pour les groupes qui ne jouent pas souvent, sans esprit de compétition.",
                "players": "3 à 7 joueurs",
                "duration": "20 min",
                "price_range": "20-25 €",
                "amazon_query": "Just One jeu de société",
            },
            {
                "name": "Dixit",
                "why": "Un jeu d'ambiance basé sur des illustrations oniriques et l'interprétation. "
                       "Fonctionne aussi bien entre adultes qu'en famille.",
                "players": "3 à 6 joueurs",
                "duration": "30 min",
                "price_range": "30-35 €",
                "amazon_query": "Dixit jeu de société",
            },
            {
                "name": "Codenames",
                "why": "Un jeu d'ambiance par équipes autour des indices et des déductions. "
                       "Excellent pour les grands groupes, très rejouable.",
                "players": "4 à 8 joueurs",
                "duration": "15-30 min",
                "price_range": "20-25 €",
                "amazon_query": "Codenames jeu de société",
            },
            {
                "name": "Carcassonne",
                "why": "Un classique où l'on construit un paysage médiéval tuile après tuile. "
                       "Simple à apprendre, avec assez de profondeur pour rester intéressant longtemps.",
                "players": "2 à 5 joueurs",
                "duration": "35 min",
                "price_range": "30-35 €",
                "amazon_query": "Carcassonne jeu de société",
            },
            {
                "name": "Azul",
                "why": "Un jeu de pose de tuiles au matériel superbe, primé Jeu de l'Année en Allemagne. "
                       "Facile d'accès mais avec de vrais choix tactiques.",
                "players": "2 à 4 joueurs",
                "duration": "40 min",
                "price_range": "35-40 €",
                "amazon_query": "Azul jeu de société",
            },
            {
                "name": "Splendor",
                "why": "Un jeu de gestion de ressources épuré, rapide à comprendre. "
                       "Un bon pont entre les jeux familiaux et les jeux de stratégie plus poussés.",
                "players": "2 à 4 joueurs",
                "duration": "30 min",
                "price_range": "25-30 €",
                "amazon_query": "Splendor jeu de société",
            },
            {
                "name": "7 Wonders",
                "why": "Un jeu de cartes en draft où l'on développe une civilisation antique. "
                       "Se joue vite malgré le nombre de joueurs possible, une référence du genre.",
                "players": "3 à 7 joueurs",
                "duration": "30 min",
                "price_range": "35-40 €",
                "amazon_query": "7 Wonders jeu de société",
            },
            {
                "name": "Catan",
                "why": "Le jeu qui a popularisé le jeu de société moderne en Occident. "
                       "Négociation, gestion de ressources et un peu de chance : une valeur sûre.",
                "players": "3 à 4 joueurs",
                "duration": "60-90 min",
                "price_range": "40-45 €",
                "amazon_query": "Catan jeu de société",
            },
            {
                "name": "Terraforming Mars",
                "why": "Pour l'amateur confirmé qui veut un jeu de stratégie ambitieux : "
                       "coloniser et rendre Mars habitable sur plusieurs dizaines de tours.",
                "players": "1 à 5 joueurs",
                "duration": "120 min",
                "price_range": "45-55 €",
                "amazon_query": "Terraforming Mars jeu de société",
            },
        ],
        "conclusion": (
            "En cas de doute, privilégiez un jeu court et facile à expliquer (Sushi Go!, "
            "Just One, Codenames) : c'est le meilleur moyen de donner envie de rejouer, "
            "peu importe le niveau du joueur à qui vous l'offrez."
        ),
    },
}

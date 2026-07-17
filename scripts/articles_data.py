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

AMAZON_TAG_PLACEHOLDER = "lirthieu-21"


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
    "jeux_deux_joueurs": {
        "slug": "top-10-jeux-de-societe-deux-joueurs",
        "title": "Top 10 des meilleurs jeux de société à 2 joueurs",
        "meta_description": (
            "10 jeux de société pensés pour jouer à deux, du duel rapide "
            "à la partie stratégique plus longue, avec durée et prix indicatifs."
        ),
        "intro": (
            "Beaucoup de jeux de société perdent de leur intérêt à seulement deux "
            "joueurs, faute d'interaction ou d'équilibre. Voici 10 jeux conçus ou "
            "particulièrement adaptés pour un duel, du plus léger au plus tactique."
        ),
        "items": [
            {
                "name": "6 qui prend!",
                "why": "Un jeu de cartes malin où chacun essaie d'éviter de récupérer "
                       "des cartes à points négatifs. Fonctionne très bien même à deux.",
                "players": "2 à 10 joueurs",
                "duration": "20 min",
                "price_range": "12-18 €",
                "amazon_query": "6 qui prend jeu de cartes",
            },
            {
                "name": "Jaipur",
                "why": "Un jeu de commerce rapide, pensé exclusivement pour deux joueurs. "
                       "Chaque manche se joue en quelques minutes, très nerveux.",
                "players": "2 joueurs",
                "duration": "30 min",
                "price_range": "20-25 €",
                "amazon_query": "Jaipur jeu de société",
            },
            {
                "name": "Patchwork",
                "why": "Un jeu de gestion de tuiles façon puzzle textile, pensé pour deux "
                       "joueurs. Matériel agréable et parties tendues jusqu'au bout.",
                "players": "2 joueurs",
                "duration": "20-30 min",
                "price_range": "25-30 €",
                "amazon_query": "Patchwork jeu de société",
            },
            {
                "name": "Sept Wonders Duel",
                "why": "L'adaptation du célèbre 7 Wonders spécialement conçue pour deux "
                       "joueurs, avec un plateau de draft repensé pour l'occasion.",
                "players": "2 joueurs",
                "duration": "30 min",
                "price_range": "30-35 €",
                "amazon_query": "7 Wonders Duel jeu de société",
            },
            {
                "name": "Kamisado",
                "why": "Un jeu de déplacement abstrait, simple à apprendre mais avec "
                       "une vraie profondeur tactique. Idéal en soirée à deux.",
                "players": "2 joueurs",
                "duration": "15-20 min",
                "price_range": "20-25 €",
                "amazon_query": "Kamisado jeu de société",
            },
            {
                "name": "Splendor",
                "why": "Se joue très bien à deux : la gestion de ressources et le bluff "
                       "sur les cartes réservées prennent tout leur sens en duel direct.",
                "players": "2 à 4 joueurs",
                "duration": "30 min",
                "price_range": "25-30 €",
                "amazon_query": "Splendor jeu de société",
            },
            {
                "name": "Targi",
                "why": "Un jeu de gestion de ressources sur un petit plateau modulaire, "
                       "conçu uniquement pour deux joueurs. Très dense pour sa taille.",
                "players": "2 joueurs",
                "duration": "60 min",
                "price_range": "30-35 €",
                "amazon_query": "Targi jeu de société",
            },
            {
                "name": "Skull",
                "why": "Un jeu de bluff minimaliste avec juste des sous-bocks. "
                       "Fonctionne étonnamment bien à deux comme à six.",
                "players": "2 à 6 joueurs",
                "duration": "15-20 min",
                "price_range": "12-18 €",
                "amazon_query": "Skull jeu de société",
            },
            {
                "name": "Kingdomino",
                "why": "Un jeu de pose de dominos façon puzzle territorial, léger "
                       "et rapide, qui garde tout son intérêt à deux joueurs.",
                "players": "2 à 4 joueurs",
                "duration": "20 min",
                "price_range": "20-25 €",
                "amazon_query": "Kingdomino jeu de société",
            },
            {
                "name": "Terraforming Mars",
                "why": "Pour un duo qui veut une vraie partie de stratégie longue : "
                       "coloniser Mars ensemble en compétition directe, sur plus d'une heure.",
                "players": "1 à 5 joueurs",
                "duration": "90-120 min",
                "price_range": "45-55 €",
                "amazon_query": "Terraforming Mars jeu de société",
            },
        ],
        "conclusion": (
            "Pour une soirée courte, Jaipur ou Skull font l'affaire en 20 minutes. "
            "Pour une vraie confrontation stratégique qui dure toute la soirée, "
            "7 Wonders Duel ou Terraforming Mars sont les meilleurs choix."
        ),
    },
    "jeux_budget_serre": {
        "slug": "top-10-jeux-de-societe-moins-de-20-euros",
        "title": "Top 10 des meilleurs jeux de société à moins de 20 euros",
        "meta_description": (
            "10 jeux de société de qualité à petit prix, pour découvrir le hobby "
            "ou compléter sa ludothèque sans se ruiner."
        ),
        "intro": (
            "Pas besoin de mettre 50 € pour bien jouer : voici 10 jeux réellement "
            "bons, tous autour de 20 € ou moins, parfaits pour découvrir un style "
            "de jeu ou offrir un petit cadeau sans se tromper."
        ),
        "items": [
            {
                "name": "6 qui prend!",
                "why": "Un classique du jeu de cartes à petit prix, facile à ressortir "
                       "à toutes les occasions.",
                "players": "2 à 10 joueurs",
                "duration": "20 min",
                "price_range": "12-18 €",
                "amazon_query": "6 qui prend jeu de cartes",
            },
            {
                "name": "Skull",
                "why": "Un jeu de bluff qui ne nécessite presque aucun matériel, "
                       "mais qui fonctionne redoutablement bien à chaque partie.",
                "players": "2 à 6 joueurs",
                "duration": "15-20 min",
                "price_range": "12-18 €",
                "amazon_query": "Skull jeu de société",
            },
            {
                "name": "Sushi Go!",
                "why": "Un jeu de cartes coloré et rapide, une des meilleures portes "
                       "d'entrée dans le jeu de société moderne pour son prix.",
                "players": "2 à 5 joueurs",
                "duration": "15 min",
                "price_range": "10-15 €",
                "amazon_query": "Sushi Go jeu de cartes",
            },
            {
                "name": "Love Letter",
                "why": "Un jeu de déduction avec seulement 16 cartes dans une petite "
                       "boîte, mais des parties pleines de tension.",
                "players": "2 à 4 joueurs",
                "duration": "15-20 min",
                "price_range": "10-15 €",
                "amazon_query": "Love Letter jeu de cartes",
            },
            {
                "name": "Kamisado",
                "why": "Un jeu abstrait de déplacement, très bon rapport qualité-prix "
                       "pour un jeu à deux joueurs de ce niveau tactique.",
                "players": "2 joueurs",
                "duration": "15-20 min",
                "price_range": "20-25 €",
                "amazon_query": "Kamisado jeu de société",
            },
            {
                "name": "Bandido",
                "why": "Un petit jeu coopératif de cartes, minimaliste et malin, "
                       "où toute la table essaie d'empêcher un prisonnier de s'échapper.",
                "players": "1 à 4 joueurs",
                "duration": "15-20 min",
                "price_range": "8-12 €",
                "amazon_query": "Bandido jeu de cartes",
            },
            {
                "name": "The Mind",
                "why": "Un jeu coopératif original où l'on pose des cartes dans "
                       "l'ordre sans jamais se parler. Simple, mais marquant.",
                "players": "2 à 4 joueurs",
                "duration": "20 min",
                "price_range": "12-18 €",
                "amazon_query": "The Mind jeu de société",
            },
            {
                "name": "Coyote",
                "why": "Un jeu de bluff et de calcul mental où chacun porte une carte "
                       "sur le front sans la voir. Rapide et hilarant en groupe.",
                "players": "3 à 10 joueurs",
                "duration": "20-30 min",
                "price_range": "12-18 €",
                "amazon_query": "Coyote jeu de société",
            },
            {
                "name": "Kingdomino",
                "why": "Un jeu de pose de dominos accessible dès les premières règles, "
                       "au très bon rapport qualité-prix pour la profondeur qu'il offre.",
                "players": "2 à 4 joueurs",
                "duration": "20 min",
                "price_range": "20-25 €",
                "amazon_query": "Kingdomino jeu de société",
            },
            {
                "name": "Cortex Challenge",
                "why": "Un jeu de rapidité et de logique multi-épreuves, parfait pour "
                       "les soirées en famille sans installation compliquée.",
                "players": "2 à 6 joueurs",
                "duration": "15 min",
                "price_range": "12-18 €",
                "amazon_query": "Cortex Challenge jeu de société",
            },
        ],
        "conclusion": (
            "Ces jeux prouvent qu'un petit prix n'empêche pas la qualité. "
            "Pour débuter, Sushi Go! ou Skull sont les paris les plus sûrs."
        ),
    },
    "accessoires_rangement": {
        "slug": "top-10-accessoires-rangement-jeux-de-societe",
        "title": "Top 10 des accessoires pour ranger et protéger ses jeux de société",
        "meta_description": (
            "10 accessoires pratiques pour organiser, transporter et protéger "
            "une ludothèque : pochettes, boîtes, plateaux et tapis de jeu."
        ),
        "intro": (
            "Une ludothèque qui grandit finit toujours par poser un problème de "
            "rangement. Voici 10 accessoires qui protègent le matériel, gagnent de "
            "la place sur l'étagère, et facilitent le transport en soirée."
        ),
        "items": [
            {
                "name": "Pochettes protège-cartes (standard, x100)",
                "why": "La base pour protéger les cartes des jeux fréquemment "
                       "manipulés, évite l'usure et les marques après des dizaines de parties.",
                "players": "-",
                "duration": "-",
                "price_range": "5-10 €",
                "amazon_query": "pochettes protège cartes jeu de société",
            },
            {
                "name": "Boîte de rangement modulable pour cartes",
                "why": "Permet de regrouper plusieurs jeux de cartes dans un seul "
                       "boîtier compartimenté, pratique pour les jeux avec beaucoup d'extensions.",
                "players": "-",
                "duration": "-",
                "price_range": "15-20 €",
                "amazon_query": "boite rangement cartes jeu de société",
            },
            {
                "name": "Organiseur en mousse pour boîte de jeu",
                "why": "Un insert qui maintient chaque composant à sa place à "
                       "l'intérieur de la boîte d'origine, évite le mélange des pièces au transport.",
                "players": "-",
                "duration": "-",
                "price_range": "10-20 €",
                "amazon_query": "organisateur mousse boite jeu de société",
            },
            {
                "name": "Plateau de jeu tournant (lazy susan)",
                "why": "Un plateau rotatif qui évite d'avoir à se pencher ou à "
                       "tourner physiquement le jeu à chaque tour, pratique pour les grandes tables.",
                "players": "-",
                "duration": "-",
                "price_range": "15-25 €",
                "amazon_query": "plateau tournant jeu de société",
            },
            {
                "name": "Tapis de jeu en néoprène",
                "why": "Protège la table, amortit le bruit des dés et donne un rendu "
                       "plus qualitatif aux parties de jeux de plateau ou de cartes à collectionner.",
                "players": "-",
                "duration": "-",
                "price_range": "15-30 €",
                "amazon_query": "tapis de jeu néoprène",
            },
            {
                "name": "Tour à dés (dice tower)",
                "why": "Fait rouler les dés de façon plus régulière et évite qu'ils "
                       "ne finissent par terre ou dans les verres pendant la partie.",
                "players": "-",
                "duration": "-",
                "price_range": "10-20 €",
                "amazon_query": "tour à dés jeu de société",
            },
            {
                "name": "Porte-cartes / support de jeu",
                "why": "Des présentoirs en bois ou plastique pour tenir sa main de "
                       "cartes debout, utile pour les enfants ou lors de longues parties.",
                "players": "-",
                "duration": "-",
                "price_range": "8-15 €",
                "amazon_query": "porte cartes support jeu de société",
            },
            {
                "name": "Sac de transport pour jeux de société",
                "why": "Un sac renforcé pensé pour transporter plusieurs boîtes de "
                       "jeu sans les abîmer, pratique pour les soirées chez des amis.",
                "players": "-",
                "duration": "-",
                "price_range": "20-30 €",
                "amazon_query": "sac transport jeux de société",
            },
            {
                "name": "Gobelet à dés en cuir",
                "why": "Un gobelet doublé qui amortit le bruit des dés et donne "
                       "un rendu plus soigné qu'un simple lancer à la main.",
                "players": "-",
                "duration": "-",
                "price_range": "10-15 €",
                "amazon_query": "gobelet à dés jeu de société",
            },
            {
                "name": "Étagère de rangement pour boîtes de jeu",
                "why": "Un meuble ou une étagère modulable dimensionnée pour "
                       "accueillir des boîtes de jeu de société de tailles variées.",
                "players": "-",
                "duration": "-",
                "price_range": "40-80 €",
                "amazon_query": "étagère rangement boites jeux de société",
            },
        ],
        "conclusion": (
            "Pour une ludothèque qui débute, les pochettes protège-cartes et un "
            "organiseur en mousse suffisent largement. Le reste devient utile à "
            "mesure que la collection grandit."
        ),
    },
    "jeux_famille_enfants": {
        "slug": "top-10-jeux-de-societe-famille-enfants",
        "title": "Top 10 des meilleurs jeux de société en famille (dès 6 ans)",
        "meta_description": (
            "10 jeux de société à jouer en famille avec des enfants, faciles à "
            "expliquer et amusants aussi bien pour les petits que pour les adultes."
        ),
        "intro": (
            "Un bon jeu familial doit être simple à expliquer à un enfant sans "
            "ennuyer les adultes autour de la table. Voici 10 jeux qui remplissent "
            "les deux conditions, du plus léger au plus stratégique."
        ),
        "items": [
            {
                "name": "Le Verger",
                "why": "Un jeu coopératif pensé pour les tout-petits, où l'on récolte "
                       "les fruits avant qu'un corbeau n'arrive au verger.",
                "players": "1 à 4 joueurs",
                "duration": "15 min",
                "price_range": "20-25 €",
                "amazon_query": "Le Verger jeu de société enfant",
            },
            {
                "name": "Kingdomino",
                "why": "Un jeu de pose de dominos primé Jeu de l'Année, simple pour "
                       "un enfant mais avec assez de choix pour intéresser les adultes.",
                "players": "2 à 4 joueurs",
                "duration": "20 min",
                "price_range": "20-25 €",
                "amazon_query": "Kingdomino jeu de société",
            },
            {
                "name": "Dobble",
                "why": "Un jeu d'observation et de rapidité culte, dans une boîte "
                       "toute ronde, qui plaît à tous les âges dès 6 ans.",
                "players": "2 à 8 joueurs",
                "duration": "15 min",
                "price_range": "12-18 €",
                "amazon_query": "Dobble jeu de société",
            },
            {
                "name": "Sushi Go!",
                "why": "Un jeu de cartes rapide et coloré avec des règles très "
                       "simples, parfait pour une première partie en famille.",
                "players": "2 à 5 joueurs",
                "duration": "15 min",
                "price_range": "10-15 €",
                "amazon_query": "Sushi Go jeu de cartes",
            },
            {
                "name": "Carcassonne",
                "why": "Poser des tuiles pour construire routes et villes : un "
                       "classique familial facile à comprendre dès 7-8 ans.",
                "players": "2 à 5 joueurs",
                "duration": "35 min",
                "price_range": "30-35 €",
                "amazon_query": "Carcassonne jeu de société",
            },
            {
                "name": "Cortex Challenge",
                "why": "Des mini-épreuves de rapidité et de logique qui mettent "
                       "adultes et enfants sur un pied d'égalité, sans lecture complexe.",
                "players": "2 à 6 joueurs",
                "duration": "15 min",
                "price_range": "12-18 €",
                "amazon_query": "Cortex Challenge jeu de société",
            },
            {
                "name": "Cluedo",
                "why": "Le grand classique de l'enquête familiale, où l'on résout "
                       "un meurtre en éliminant indices et suspects.",
                "players": "3 à 6 joueurs",
                "duration": "45 min",
                "price_range": "20-30 €",
                "amazon_query": "Cluedo jeu de société",
            },
            {
                "name": "Azul",
                "why": "Un jeu de pose de tuiles au matériel très soigné, assez "
                       "simple pour un enfant de 8-9 ans mais réellement stratégique.",
                "players": "2 à 4 joueurs",
                "duration": "40 min",
                "price_range": "35-40 €",
                "amazon_query": "Azul jeu de société",
            },
            {
                "name": "Times Up! Kids",
                "why": "La version enfants du célèbre jeu de mime et de devinettes, "
                       "avec des cartes adaptées à un jeune public.",
                "players": "4 à 12 joueurs",
                "duration": "30 min",
                "price_range": "20-25 €",
                "amazon_query": "Times Up Kids jeu de société",
            },
            {
                "name": "Unlock! Kids",
                "why": "Un jeu d'évasion coopératif conçu pour les familles, sans "
                       "besoin de matériel compliqué ni de niveau de lecture avancé.",
                "players": "1 à 6 joueurs",
                "duration": "30-45 min",
                "price_range": "15-20 €",
                "amazon_query": "Unlock Kids jeu de société",
            },
        ],
        "conclusion": (
            "Pour une première soirée jeu avec de jeunes enfants, Le Verger ou "
            "Dobble sont les valeurs les plus sûres. Carcassonne et Azul prennent "
            "le relais quand ils grandissent."
        ),
    },
    "jeux_ambiance_soiree": {
        "slug": "top-10-jeux-ambiance-soiree-entre-amis",
        "title": "Top 10 des meilleurs jeux d'ambiance pour une soirée entre amis",
        "meta_description": (
            "10 jeux d'ambiance parfaits pour animer une soirée à plusieurs, "
            "faciles à installer et à expliquer même à des invités qui ne jouent jamais."
        ),
        "intro": (
            "Pour une soirée entre amis, un bon jeu d'ambiance doit s'expliquer en "
            "deux minutes et faire rire toute la table, joueurs réguliers ou non. "
            "Voici 10 jeux qui remplissent parfaitement ce rôle."
        ),
        "items": [
            {
                "name": "Codenames",
                "why": "Un jeu d'équipes autour des indices et des déductions, "
                       "excellent pour les grands groupes et très rejouable.",
                "players": "4 à 8 joueurs",
                "duration": "15-30 min",
                "price_range": "20-25 €",
                "amazon_query": "Codenames jeu de société",
            },
            {
                "name": "Coyote",
                "why": "Chacun porte un chiffre sur le front sans le voir et doit "
                       "estimer une somme totale : rapide, bruyant, et hilarant.",
                "players": "3 à 10 joueurs",
                "duration": "20-30 min",
                "price_range": "12-18 €",
                "amazon_query": "Coyote jeu de société",
            },
            {
                "name": "Dixit",
                "why": "Un jeu d'interprétation autour d'illustrations oniriques, "
                       "qui fonctionne aussi bien entre inconnus qu'entre amis proches.",
                "players": "3 à 6 joueurs",
                "duration": "30 min",
                "price_range": "30-35 €",
                "amazon_query": "Dixit jeu de société",
            },
            {
                "name": "Time's Up!",
                "why": "Le classique du mime et de la devinette en trois manches, "
                       "toujours aussi efficace pour faire rire un groupe.",
                "players": "4 à 16 joueurs",
                "duration": "30-45 min",
                "price_range": "25-30 €",
                "amazon_query": "Time's Up jeu de société",
            },
            {
                "name": "Concept",
                "why": "Faire deviner un mot uniquement avec des pictogrammes : "
                       "un jeu d'ambiance original qui surprend souvent les nouveaux joueurs.",
                "players": "4 à 12 joueurs",
                "duration": "40 min",
                "price_range": "30-35 €",
                "amazon_query": "Concept jeu de société",
            },
            {
                "name": "Skull",
                "why": "Un jeu de bluff minimaliste qui monte crescendo en tension "
                       "à chaque manche, parfait pour une pause entre deux jeux plus longs.",
                "players": "2 à 6 joueurs",
                "duration": "15-20 min",
                "price_range": "12-18 €",
                "amazon_query": "Skull jeu de société",
            },
            {
                "name": "Just One",
                "why": "Un jeu coopératif où toute la table gagne ou perd ensemble, "
                       "sans compétition ni tension, idéal pour détendre l'ambiance.",
                "players": "3 à 7 joueurs",
                "duration": "20 min",
                "price_range": "20-25 €",
                "amazon_query": "Just One jeu de société",
            },
            {
                "name": "Trivial Pursuit",
                "why": "Le classique du quiz multi-catégories, qui reste un bon "
                       "choix de secours pour animer une grande tablée.",
                "players": "2 à 6 joueurs (ou par équipes)",
                "duration": "60-90 min",
                "price_range": "25-35 €",
                "amazon_query": "Trivial Pursuit jeu de société",
            },
            {
                "name": "Blanc Manger Coco",
                "why": "Un jeu de cartes à l'humour noir façon association d'idées, "
                       "réservé à un public adulte qui aime l'humour décalé.",
                "players": "3 à 12 joueurs",
                "duration": "30 min",
                "price_range": "20-25 €",
                "amazon_query": "Blanc Manger Coco jeu de société",
            },
            {
                "name": "Wavelength",
                "why": "Un jeu de devinette d'équipe autour d'une jauge et de "
                       "concepts subjectifs, qui génère souvent des débats savoureux.",
                "players": "2 à 12 joueurs",
                "duration": "30-45 min",
                "price_range": "30-35 €",
                "amazon_query": "Wavelength jeu de société",
            },
        ],
        "conclusion": (
            "Pour un groupe qui ne joue jamais, Coyote ou Time's Up! sont les paris "
            "les plus sûrs. Pour des habitués qui veulent quelque chose de plus "
            "original, Concept ou Wavelength sortent du lot."
        ),
    },
}

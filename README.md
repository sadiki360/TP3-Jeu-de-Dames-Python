# TP3 – Jeu de dames en Python

## Présentation du projet

Ce projet a été réalisé dans le cadre du module de Programmation Avancée à l’ENSAM Casablanca, durant l’année universitaire 2026-2027.

L’objectif est de développer un jeu de dames fonctionnel en Python en appliquant les principes de la programmation orientée objet. Le jeu se déroule sur un plateau de 10 × 10 cases et permet à deux joueurs de s’affronter directement dans le terminal.

## Fonctionnalités

- Initialisation du plateau avec 40 pions.
- Gestion des déplacements des pions et des dames.
- Vérification de la validité des coups.
- Gestion des prises obligatoires.
- Promotion des pions en dames.
- Alternance des tours entre les deux joueurs.
- Gestion des exceptions et des coups invalides.
- Historique des coups joués.
- Détection du gagnant.
- Sauvegarde et chargement d’une partie au format JSON.

## Organisation du projet

- `dames.py` : contient les classes Case, Piece, Pion, Dame, Plateau, Coup et Partie.
- `exceptions.py` : contient les exceptions propres au jeu.
- `main.py` : permet de lancer une partie dans le terminal.
- `tests/` : contient les tests unitaires.
- `requirements.txt` : contient les dépendances du projet.
- `pytest.ini` : contient la configuration des tests.

## Installation et exécution

Prérequis : Python 3.10 ou une version supérieure.

Installation des dépendances :

`pip install -r requirements.txt`

Lancement du jeu :

`python main.py`

Exécution des tests :

`pytest -q`

## Utilisation

Chaque joueur saisit la case de départ et la case d’arrivée de sa pièce, par exemple `d4 c5`.

Les commandes suivantes sont également disponibles :

- `sauver` : sauvegarder la partie en cours.
- `reprendre` : charger une partie sauvegardée.
- `quitter` : terminer la partie.

## Notions abordées

Ce travail pratique permet de mettre en application plusieurs notions de programmation orientée objet : les classes abstraites, l’héritage, le polymorphisme, l’encapsulation, la composition, les dataclasses et la gestion des exceptions.

Le projet respecte les règles simplifiées définies dans l’énoncé du TP, notamment une seule prise par coup, sans rafle ni règle de la majorité.



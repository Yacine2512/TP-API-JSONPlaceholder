# TP - API REST avec Python (JSONPlaceholder)

## Présentation

Ce TP a pour objectif d'apprendre à interagir avec une API REST depuis des scripts Python en utilisant la bibliothèque `requests`.

API utilisée : https://jsonplaceholder.typicode.com

## Prérequis

- Python 3.10 ou supérieur
- Bibliothèque requests

## Installation

Installer les dépendances :

`pip install -r requirements.txt`

## Exercices réalisés

| Fichier | Description |
|---|---|
| ex1.py | Première requête GET et manipulation du JSON |
| ex2.py | Paramètres, filtrage, pagination et performances |
| ex3.py | Combinaison de plusieurs ressources |
| ex4.py | Requêtes POST, PUT, PATCH et DELETE |
| blog.py | Client de blog en ligne de commande |
| ex5.py | Gestion des erreurs, timeout et tentatives automatiques |
| ex6.py | Exécution du mini-projet |
| api.py | Module de communication avec l'API |
| rapport.py | Génération du rapport d'activité |
| rapport.csv | Rapport au format CSV |
| rapport.json | Rapport au format JSON |

## Exécution

Chaque exercice peut être exécuté indépendamment.

Exemple : `python ex1.py`

Pour générer le rapport d'activité :

`python rapport.py`

## Comparaison des performances — Exercice 2

| Méthode | Nombre de requêtes | Temps mesuré |
|---|---:|---:|
| Filtrage côté serveur | 10 | 0,3547 s |
| Filtrage côté Python | 1 | 0,0403 s |

La deuxième méthode est environ 8,8 fois plus rapide lors du test réalisé, car elle réduit le nombre de communications avec le serveur.

## Résultats du mini-projet — Exercice 6

- Nombre d'utilisateurs : 10
- Utilisateur le plus actif affiché : Leanne Graham (égalité entre les utilisateurs)
- Nombre de commentaires reçus : 50
- Taux moyen de tâches terminées : 45 %
- Nombre de requêtes HTTP : 5
- Fichiers générés : rapport.csv et rapport.json

## Technologies utilisées

- Python
- Requests
- API REST
- JSON
- CSV
- Git et GitHub
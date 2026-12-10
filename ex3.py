import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# Récupération des données : 3 requêtes HTTP au total
utilisateurs = requests.get(f"{BASE_URL}/users").json()
articles = requests.get(f"{BASE_URL}/posts").json()
commentaires = requests.get(f"{BASE_URL}/comments").json()


# Question 1 : afficher les informations d'un article
def afficher_article(post_id):

    article = next(
        a for a in articles if a["id"] == post_id
    )

    auteur = next(
        u for u in utilisateurs
        if u["id"] == article["userId"]
    )

    nb_commentaires = sum(
        1 for c in commentaires
        if c["postId"] == post_id
    )

    print("Titre :", article["title"])
    print("Auteur :", auteur["name"])
    print("Commentaires :", nb_commentaires)


print("--- Question 1 ---")
afficher_article(1)

# Question 2 : utilisateur ayant reçu le plus de commentaires
print("\n--- Question 2 ---")

meilleur_utilisateur = None
maximum = -1

for utilisateur in utilisateurs:

    ids_articles = [
        a["id"] for a in articles
        if a["userId"] == utilisateur["id"]
    ]

    total = sum(
        1 for c in commentaires
        if c["postId"] in ids_articles
    )

    if total > maximum:
        maximum = total
        meilleur_utilisateur = utilisateur

print("Utilisateur :", meilleur_utilisateur["name"])
print("Total de commentaires :", maximum)


# Question 3 : domaines des emails des commentateurs
print("\n--- Question 3 ---")

# Récupérer les identifiants des articles de l'utilisateur 1
ids_articles = [
    a["id"] for a in articles
    if a["userId"] == 1
]

# Utiliser un ensemble pour éviter les doublons
domaines = set()

for commentaire in commentaires:
    if commentaire["postId"] in ids_articles:
        email = commentaire["email"]
        domaine = email.split("@")[1]
        domaines.add(domaine)

# Afficher les domaines par ordre alphabétique
for domaine in sorted(domaines):
    print(domaine)
    
# Question 4 : optimisation
# Nombre total de requêtes HTTP : 3
# GET /users
# GET /posts
# GET /comments
# Chaque route est appelée une seule fois.
# Les données sont réutilisées pour toutes les questions.
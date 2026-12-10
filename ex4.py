import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# Question 1 : créer un article avec POST
print("--- Question 1 ---")

nouvel_article = {
    "title": "Mon titre",
    "body": "Mon contenu",
    "userId": 1
}

reponse = requests.post(
    f"{BASE_URL}/posts",
    json=nouvel_article
)

print("Code HTTP :", reponse.status_code)
print("ID attribué :", reponse.json()["id"])
print("Réponse :", reponse.json())

# Le code 201 (Created) indique qu'une ressource
# a été créée, contrairement au code 200 (OK).


# Question 2 : comparer PUT et PATCH
print("\n--- Question 2 ---")

# Remplacement complet avec PUT
article_modifie = {
    "title": "Article modifié",
    "body": "Nouveau contenu",
    "userId": 1
}

reponse_put = requests.put(
    f"{BASE_URL}/posts/1",
    json=article_modifie
)

print("PUT complet :", reponse_put.json())

# PUT avec uniquement le titre
reponse_put = requests.put(
    f"{BASE_URL}/posts/1",
    json={"title": "Nouveau titre"}
)

print("PUT titre uniquement :", reponse_put.json())

# Modification partielle avec PATCH
reponse_patch = requests.patch(
    f"{BASE_URL}/posts/1",
    json={"title": "Nouveau titre"}
)

print("PATCH :", reponse_patch.json())

# PUT remplace entièrement la ressource.
# Si on envoie uniquement le titre, body et userId disparaissent.
# PATCH modifie uniquement le titre et conserve les autres champs.

# Question 3 : supprimer un article avec DELETE
print("\n--- Question 3 ---")

reponse = requests.delete(f"{BASE_URL}/posts/1")

print("Code HTTP :", reponse.status_code)
print("Corps de la réponse :", reponse.text)

# Question 5 : ajouter explicitement un en-tête HTTP
print("\n--- Question 5 ---")

headers = {
    "Content-Type": "application/json; charset=UTF-8"
}

nouvel_article = {
    "title": "Mon titre",
    "body": "Mon contenu",
    "userId": 1
}

reponse = requests.post(
    f"{BASE_URL}/posts",
    json=nouvel_article,
    headers=headers
)

# Vérifier les en-têtes réellement envoyés
print("Code HTTP :", reponse.status_code)
print("En-têtes envoyés :", reponse.request.headers)
print("Content-Type :", reponse.request.headers["Content-Type"])
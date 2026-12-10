import requests
import time

BASE_URL = "https://jsonplaceholder.typicode.com"

# Question 1 : filtrage avec des paramètres
print("--- Question 1 ---")

reponse = requests.get(
    f"{BASE_URL}/todos",
    params={"userId": 3, "completed": "true"}
)

print("URL appelée :", reponse.url)


# Question 2 : compter les tâches de l'utilisateur 5
print("\n--- Question 2 ---")

reponse = requests.get(
    f"{BASE_URL}/todos",
    params={"userId": 5}
)

taches = reponse.json()

terminees = 0
non_terminees = 0

for tache in taches:
    if tache["completed"]:
        terminees += 1
    else:
        non_terminees += 1

print("Nombre total de tâches :", len(taches))
print("Tâches terminées :", terminees)
print("Tâches non terminées :", non_terminees)

# Question 3a : une requête par utilisateur
print("\n--- Question 3a ---")

debut_a = time.time()

for user_id in range(1, 11):
    reponse = requests.get(
        f"{BASE_URL}/todos",
        params={"userId": user_id}
    )

    taches = reponse.json()

    terminees = sum(1 for tache in taches if tache["completed"])

    pourcentage = (terminees / len(taches)) * 100

    print(f"Utilisateur {user_id} : {pourcentage:.2f} %")

temps_a = time.time() - debut_a

# Question 3b : une seule requête et filtrage en Python
print("\n--- Question 3b ---")

debut_b = time.time()

reponse = requests.get(f"{BASE_URL}/todos")
toutes_taches = reponse.json()

for user_id in range(1, 11):

    taches = [
        tache for tache in toutes_taches
        if tache["userId"] == user_id
    ]

    terminees = sum(1 for tache in taches if tache["completed"])

    pourcentage = (terminees / len(taches)) * 100

    print(f"Utilisateur {user_id} : {pourcentage:.2f} %")

temps_b = time.time() - debut_b


# Question 4 : comparaison des temps d'exécution
print("\n--- Question 4 ---")

print(f"Temps méthode A : {temps_a:.4f} secondes")
print(f"Temps méthode B : {temps_b:.4f} secondes")

# La méthode A effectue 10 requêtes HTTP, ce qui multiplie
# les délais de communication avec le serveur.
# La méthode B est généralement plus rapide car elle effectue
# une seule requête HTTP et traite les données localement.


# Question 5 : pagination des articles
print("\n--- Question 5 ---")

reponse = requests.get(
    f"{BASE_URL}/posts",
    params={"_limit": 10, "_page": 2}
)

articles = reponse.json()

for article in articles:
    print(f"[{article['id']}] {article['title']}")
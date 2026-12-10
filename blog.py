import requests
import sys

BASE_URL = "https://jsonplaceholder.typicode.com"

# Vérifier qu'une commande a été fournie
if len(sys.argv) < 2:
    print("Usage : python blog.py lire|creer|modifier|supprimer")
    sys.exit(1)

commande = sys.argv[1]

# Lire un article
if commande == "lire" and len(sys.argv) == 3:

    post_id = sys.argv[2]
    reponse = requests.get(f"{BASE_URL}/posts/{post_id}")

# Créer un article
elif commande == "creer" and len(sys.argv) == 4:

    article = {
        "title": sys.argv[2],
        "body": sys.argv[3],
        "userId": 1
    }

    reponse = requests.post(
        f"{BASE_URL}/posts",
        json=article
    )

# Modifier le titre d'un article
elif commande == "modifier" and len(sys.argv) == 4:

    post_id = sys.argv[2]

    reponse = requests.patch(
        f"{BASE_URL}/posts/{post_id}",
        json={"title": sys.argv[3]}
    )

# Supprimer un article
elif commande == "supprimer" and len(sys.argv) == 3:

    post_id = sys.argv[2]
    reponse = requests.delete(f"{BASE_URL}/posts/{post_id}")

else:
    print("Commande inconnue ou arguments incorrects.")
    sys.exit(1)

# Afficher le résultat
print("Code HTTP :", reponse.status_code)
print("Réponse :", reponse.json())
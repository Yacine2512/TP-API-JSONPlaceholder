import requests
import time

BASE_URL = "https://jsonplaceholder.typicode.com"

# Compteur global des requêtes HTTP
nombre_requetes = 0

MAX_REQUETES = 6


def appel_api(url, tentatives=3):
    global nombre_requetes

    for i in range(tentatives):

        # Respecter la limite imposée par l'énoncé
        if nombre_requetes >= MAX_REQUETES:
            print("Limite de 6 requêtes HTTP atteinte.")
            return None

        try:
            nombre_requetes += 1

            reponse = requests.get(url, timeout=2)
            reponse.raise_for_status()

            return reponse.json()

        except requests.exceptions.HTTPError as erreur:
            code = erreur.response.status_code

            # Ne pas réessayer sur une erreur client
            if code < 500:
                print(f"Erreur HTTP {code}")
                return None

            print(f"Erreur serveur : {code}")

        except requests.exceptions.Timeout:
            print("Délai d'attente dépassé.")

        except requests.exceptions.ConnectionError:
            print("Serveur injoignable.")

        # Attente croissante avant une nouvelle tentative
        if i < tentatives - 1 and nombre_requetes < MAX_REQUETES:
            time.sleep(2 ** i)

    print("Échec de la requête.")
    return None


# Fonctions de récupération des ressources

def get_users():
    return appel_api(f"{BASE_URL}/users")
def get_posts():
    return appel_api(f"{BASE_URL}/posts")
def get_comments():
    return appel_api(f"{BASE_URL}/comments")
def get_todos():
    return appel_api(f"{BASE_URL}/todos")
def get_albums():
    return appel_api(f"{BASE_URL}/albums")
def get_nombre_requetes():
    return nombre_requetes
import requests
import time

BASE_URL = "https://jsonplaceholder.typicode.com"


# Question 1 : appeler une ressource inexistante
print("--- Question 1 ---")

try:
    reponse = requests.get(f"{BASE_URL}/users/999", timeout=2)

    print("Code HTTP :", reponse.status_code)
    print("Réponse JSON :", reponse.json())

except requests.exceptions.Timeout:
    print("Erreur : délai d'attente dépassé.")

except requests.exceptions.ConnectionError:
    print("Erreur : serveur injoignable.")

# Le code 404 signifie que la ressource n'existe pas.
# La réponse JSON est un dictionnaire vide.


# Question 2 : améliorer la fonction get_user()
print("\n--- Question 2 ---")


def get_user(user_id):
    try:
        reponse = requests.get(
            f"{BASE_URL}/users/{user_id}",
            timeout=2
        )

        reponse.raise_for_status()

        return reponse.json()

    except requests.exceptions.HTTPError as erreur:
        if erreur.response.status_code == 404:
            print(f"L'utilisateur {user_id} n'existe pas.")
        else:
            print("Erreur HTTP :", erreur)

        return None

    except requests.exceptions.Timeout:
        print("Erreur : délai d'attente dépassé.")
        return None

    except requests.exceptions.ConnectionError:
        print("Erreur : serveur injoignable.")
        return None


# Tester un utilisateur existant
print(get_user(1))

# Tester un utilisateur inexistant
print(get_user(999))


# Question 3 : simuler une panne réseau
print("\n--- Question 3 ---")

try:
    reponse = requests.get(
        "https://jsonplaceholder.invalid",
        timeout=2
    )

except requests.exceptions.Timeout:
    print("Erreur : délai d'attente dépassé.")

except requests.exceptions.ConnectionError:
    print("Erreur : impossible de se connecter au serveur.")


# Question 4 : gestion du timeout
print("\n--- Question 4 ---")

try:
    reponse = requests.get(
        f"{BASE_URL}/users/1",
        timeout=2
    )

    print("Code HTTP :", reponse.status_code)

except requests.exceptions.Timeout:
    print("Erreur : le serveur met trop de temps à répondre.")

except requests.exceptions.ConnectionError:
    print("Erreur : serveur injoignable.")

# Toutes les requêtes utilisent timeout=2.


# Question 5 : réessayer automatiquement en cas d'erreur
print("\n--- Question 5 ---")


def appel_api(url, tentatives=3):

    for i in range(tentatives):

        try:
            print(f"Tentative {i + 1}/{tentatives}")

            reponse = requests.get(url, timeout=2)
            reponse.raise_for_status()

            return reponse.json()

        except requests.exceptions.HTTPError as erreur:

            code = erreur.response.status_code

            # Ne pas réessayer sur les erreurs client (4xx)
            if code < 500:
                print(f"Erreur HTTP {code}")
                return None

            # Réessayer sur les erreurs serveur (5xx)
            print(f"Erreur serveur : {code}")

        except requests.exceptions.Timeout:
            print("Délai d'attente dépassé.")

        except requests.exceptions.ConnectionError:
            print("Erreur de connexion.")

        # Attente croissante avant la prochaine tentative
        if i < tentatives - 1:
            attente = 2 ** i
            print(f"Nouvelle tentative dans {attente} s...")
            time.sleep(attente)

    print("Échec après toutes les tentatives.")
    return None


# Test 1 : requête valide
print("\nTest 1 : requête valide")
print(appel_api(f"{BASE_URL}/users/1"))

# Test 2 : erreur 404
print("\nTest 2 : utilisateur inexistant")
print(appel_api(f"{BASE_URL}/users/999"))

# Test 3 : panne réseau
print("\nTest 3 : serveur injoignable")
print(appel_api("https://jsonplaceholder.invalid"))


# Tableau récapitulatif
#
# Situation : Ressource introuvable
# Code : HTTP 404 / HTTPError
# Réaction : afficher un message et retourner None sans réessayer.
#
# Situation : Serveur injoignable
# Exception : ConnectionError
# Réaction : réessayer avec une attente croissante.
#
# Situation : Réponse trop lente
# Exception : Timeout
# Réaction : interrompre la requête et réessayer.
#
# Situation : Erreur serveur
# Code : HTTP 5xx / HTTPError
# Réaction : réessayer puis retourner None en cas d'échec.
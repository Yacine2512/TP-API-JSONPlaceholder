import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# Question 1 : première requête GET
reponse = requests.get(f"{BASE_URL}/users/1")

print(reponse.status_code)
print(reponse.json())
print(type(reponse.json()))

# Question 2 : afficher les informations de l'utilisateur
utilisateur = reponse.json()

print("\n--- Question 2 ---")
print("Nom :", utilisateur["name"])
print("Email :", utilisateur["email"])
print("Ville :", utilisateur["address"]["city"])


# Question 3 : récupérer un utilisateur par son identifiant
def get_user(user_id):
    reponse = requests.get(f"{BASE_URL}/users/{user_id}")
    return reponse.json()


print("\n--- Question 3 ---")
print(get_user(2))


# Question 4 : récupérer la liste complète des utilisateurs
reponse = requests.get(f"{BASE_URL}/users")
utilisateurs = reponse.json()

print("\n--- Question 4 ---")

for utilisateur in utilisateurs:
    print(f"[{utilisateur['id']}] {utilisateur['name']} - {utilisateur['company']['name']}")
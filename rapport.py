import csv
import json
import api


def main():

    # Question 1 : récupérer les données avec le module api.py
    utilisateurs = api.get_users()
    articles = api.get_posts()
    commentaires = api.get_comments()
    taches = api.get_todos()
    albums = api.get_albums()

    # Vérifier que toutes les données ont été récupérées
    if any(donnees is None for donnees in [
        utilisateurs, articles, commentaires, taches, albums
    ]):
        print("Erreur : impossible de générer le rapport.")
        return

    if not utilisateurs:
        print("Aucun utilisateur trouvé.")
        return

    rapport = []

    # Question 2 : calculer les statistiques de chaque utilisateur
    for utilisateur in utilisateurs:

        user_id = utilisateur["id"]

        # Récupérer les articles de l'utilisateur
        articles_user = [
            article for article in articles
            if article["userId"] == user_id
        ]

        ids_articles = {
            article["id"] for article in articles_user
        }

        # Compter les commentaires reçus
        nb_commentaires = sum(
            1 for commentaire in commentaires
            if commentaire["postId"] in ids_articles
        )

        # Récupérer les tâches de l'utilisateur
        taches_user = [
            tache for tache in taches
            if tache["userId"] == user_id
        ]

        # Compter les tâches terminées
        nb_terminees = sum(
            1 for tache in taches_user
            if tache["completed"]
        )

        # Calculer le taux de tâches terminées
        if len(taches_user) > 0:
            taux = (nb_terminees / len(taches_user)) * 100
        else:
            taux = 0

        # Compter les albums
        nb_albums = sum(
            1 for album in albums
            if album["userId"] == user_id
        )

        # Ajouter les statistiques au rapport
        rapport.append({
            "id": user_id,
            "nom": utilisateur["name"],
            "ville": utilisateur["address"]["city"],
            "articles": len(articles_user),
            "commentaires_recus": nb_commentaires,
            "taches": len(taches_user),
            "taux_termine": round(taux, 2),
            "albums": nb_albums
        })

    # Question 3 : trier par nombre de commentaires décroissant
    rapport.sort(
        key=lambda utilisateur: utilisateur["commentaires_recus"],
        reverse=True
    )

    # Exporter les données au format CSV
    with open("rapport.csv", "w", newline="", encoding="utf-8") as fichier:

        writer = csv.DictWriter(
            fichier,
            fieldnames=rapport[0].keys()
        )

        writer.writeheader()
        writer.writerows(rapport)

    print("Fichier rapport.csv généré avec succès.")

    # Question 4 : exporter les données au format JSON
    with open("rapport.json", "w", encoding="utf-8") as fichier:

        json.dump(
            rapport,
            fichier,
            indent=4,
            ensure_ascii=False
        )

    print("Fichier rapport.json généré avec succès.")

    # Question 5 : afficher le résumé dans le terminal
    utilisateur_actif = rapport[0]

    moyenne = sum(
        utilisateur["taux_termine"]
        for utilisateur in rapport
    ) / len(rapport)

    print("\n--- Résumé du rapport ---")

    print("Nombre d'utilisateurs :", len(rapport))

    print(
        "Utilisateur le plus actif :",
        utilisateur_actif["nom"]
    )

    print(
        "Commentaires reçus :",
        utilisateur_actif["commentaires_recus"]
    )

    print(f"Moyenne du taux de tâches terminées : {moyenne:.2f} %")

    print(
        "Nombre total de requêtes HTTP :",
        api.get_nombre_requetes()
    )


if __name__ == "__main__":
    main()
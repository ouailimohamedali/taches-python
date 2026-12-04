taches = []


def afficher_menu():
    print("\n--- Gestion des taches ---")
    print("1. Ajouter")
    print("2. Afficher")
    print("3. Rechercher")
    print("4. Quitter")


def ajouter():
    titre = input("Titre de la tache : ").strip()
    if titre == "":
        print("Le titre ne peut pas etre vide.")
        return
    taches.append(titre)
    print("Tache ajoutee.")


def afficher():
    if len(taches) == 0:
        print("Aucune tache.")
        return
    for i, titre in enumerate(taches, start=1):
        print(f"{i}. {titre}")


def rechercher():
    mot = input("Mot a rechercher : ").strip().lower()
    trouve = False
    for i, titre in enumerate(taches, start=1):
        if mot in titre.lower():
            print(f"{i}. {titre}")
            trouve = True
    if not trouve:
        print("Aucun resultat.")


def main():
    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()
        if choix == "1":
            ajouter()
        elif choix == "2":
            afficher()
        elif choix == "3":
            rechercher()
        elif choix == "4":
            print("Au revoir.")
            break
        else:
            print("Choix invalide.")


main()
taches = []


def afficher_menu():
    print("\n--- Gestion des taches ---")
    print("1. Ajouter")
    print("2. Afficher")
    print("3. Rechercher")
    print("4. Modifier")
    print("5. Supprimer")
    print("6. Marquer comme terminee")
    print("7. Quitter")


def etat(tache):
    return "Terminee" if tache["terminee"] else "A faire"


def demander_numero(message):
    saisie = input(message).strip()
    if not saisie.isdigit():
        print("Numero invalide.")
        return None
    numero = int(saisie)
    if numero < 1 or numero > len(taches):
        print("Ce numero n'existe pas.")
        return None
    return numero


def ajouter():
    titre = input("Titre de la tache : ").strip()
    if titre == "":
        print("Le titre ne peut pas etre vide.")
        return
    taches.append({"titre": titre, "terminee": False})
    print("Tache ajoutee.")


def afficher():
    if len(taches) == 0:
        print("Aucune tache.")
        return
    for i, tache in enumerate(taches, start=1):
        print(f"{i}. {tache['titre']} [{etat(tache)}]")


def rechercher():
    mot = input("Mot a rechercher : ").strip().lower()
    trouve = False
    for i, tache in enumerate(taches, start=1):
        if mot in tache["titre"].lower():
            print(f"{i}. {tache['titre']} [{etat(tache)}]")
            trouve = True
    if not trouve:
        print("Aucun resultat.")


def modifier():
    if len(taches) == 0:
        print("Aucune tache a modifier.")
        return
    afficher()
    numero = demander_numero("Numero de la tache a modifier : ")
    if numero is None:
        return
    nouveau_titre = input("Nouveau titre : ").strip()
    if nouveau_titre == "":
        print("Le titre ne peut pas etre vide.")
        return
    taches[numero - 1]["titre"] = nouveau_titre
    print("Tache modifiee.")


def supprimer():
    if len(taches) == 0:
        print("Aucune tache a supprimer.")
        return
    afficher()
    numero = demander_numero("Numero de la tache a supprimer : ")
    if numero is None:
        return
    titre = taches[numero - 1]["titre"]
    confirmation = input(f"Supprimer '{titre}' ? (o/n) : ").strip().lower()
    if confirmation == "o":
        taches.pop(numero - 1)
        print("Tache supprimee.")
    else:
        print("Suppression annulee.")


def terminer():
    if len(taches) == 0:
        print("Aucune tache a terminer.")
        return
    afficher()
    numero = demander_numero("Numero de la tache terminee : ")
    if numero is None:
        return
    taches[numero - 1]["terminee"] = True
    print("Tache marquee comme terminee.")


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
            modifier()
        elif choix == "5":
            supprimer()
        elif choix == "6":
            terminer()
        elif choix == "7":
            print("Au revoir.")
            break
        else:
            print("Choix invalide.")


main()
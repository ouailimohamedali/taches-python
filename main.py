taches = []


def afficher_menu():
    print("1. Ajouter")
    print("2. Afficher")
    print("3. Rechercher")
    print("4. Modifier")
    print("5. Supprimer")
    print("6. Quitter")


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
def supprimer():
    if len(taches) == 0:
        print("Aucune tache a supprimer.")
        return
    afficher()
    saisie = input("Numero de la tache a supprimer : ").strip()
    if not saisie.isdigit():
        print("Numero invalide.")
        return
    numero = int(saisie)
    if numero < 1 or numero > len(taches):
        print("Ce numero n'existe pas.")
        return
    confirmation = input(f"Supprimer '{taches[numero - 1]}' ? (o/n) : ").strip().lower()
    if confirmation == "o":
        taches.pop(numero - 1)
        print("Tache supprimee.")
    else:
        print("Suppression annulee.")
def modifier():
    if len(taches) == 0:
        print("Aucune tache a modifier.")
        return
    afficher()
    saisie = input("Numero de la tache a modifier : ").strip()
    if not saisie.isdigit():
        print("Numero invalide.")
        return
    numero = int(saisie)
    if numero < 1 or numero > len(taches):
        print("Ce numero n'existe pas.")
        return
    nouveau_titre = input("Nouveau titre : ").strip()
    if nouveau_titre == "":
        print("Le titre ne peut pas etre vide.")
        return
    taches[numero - 1] = nouveau_titre
    print("Tache modifiee.")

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
            print("Au revoir.")
            break


main()
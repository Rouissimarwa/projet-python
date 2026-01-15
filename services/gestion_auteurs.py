from models.autheur import Auteur
from utils.helpers import load_json, save_json, ask_int, ask_str
AUTEURS_FILE = "auteurs.json"

def _load_auteurs():
    raw = load_json(AUTEURS_FILE)
    return [Auteur.from_dict(d) for d in raw]

def _save_auteurs(auteurs):
    save_json(AUTEURS_FILE, [a.to_dict() for a in auteurs])

def ajouter_auteur():
    print("\n--- Ajouter un auteur ---")
    code = ask_int("Code auteur : ")
    auteurs = _load_auteurs()
    if any(a.code_auteur == code for a in auteurs):
        print("Auteur existant.")
        return
    nom = ask_str("Nom : ")
    prenom = ask_str("Prénom :")
    a = Auteur(code, nom, prenom)
    auteurs.append(a)
    _save_auteurs(auteurs)
    print("Auteur ajouté.")


def modifier_auteur():
    print("\n--- Modifier un auteur ---")
    code = ask_int("Code auteur : ")
    auteurs = _load_auteurs()
    for a in auteurs:
        if a.code_auteur == code:
            print("Que voulez-vous modifier ?")
            print("1. Nom")
            print("2. Prénom")
            choix_modif = input("Choix : ").strip()
            if choix_modif == "1":
                a.nom = input(f"Nouveau nom ({a.nom}): ").strip() or a.nom
            elif choix_modif == "2":
                a.prenom = input(f"Nouveau prénom ({a.prenom}): ").strip() or a.prenom
            else:
                print("Choix invalide, rien n'a été modifié.")
                return
            _save_auteurs(auteurs)
            print("Auteur modifié.")
            return
    print("Auteur non trouvé.")

def supprimer_auteur():
    print("\n--- Supprimer un auteur ---")
    code = ask_int("Code auteur : ")
    auteurs = _load_auteurs()
    remaining = [a for a in auteurs if a.code_auteur != code]
    if len(remaining) == len(auteurs):
        print("Auteur non trouvé.")
    else:
        _save_auteurs(remaining)
        print("Auteur supprimé.")

def afficher_auteurs():
    auteurs = _load_auteurs()
    if not auteurs:
        print("Aucun auteur.")
        return
    for a in sorted(auteurs, key=lambda x: x.nom.lower()):
        print(f"- {a.code_auteur} | {a.nom} {a.prenom}")

def menu_auteurs():
    while True:
        print("\n--- GESTION DES AUTEURS ---")
        print("1. Ajouter")
        print("2. Modifier")
        print("3. Supprimer")
        print("4. Afficher (ordre alphabétique)")
        print("5. Retour")
        choix = input("Choix : ").strip()
        if choix == "1":
            ajouter_auteur()
        elif choix == "2":
            modifier_auteur()
        elif choix == "3":
            supprimer_auteur()
        elif choix == "4":
            afficher_auteurs()
        elif choix == "5":
            break
        else:
            print("Choix invalide.")

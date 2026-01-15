from models.adherant import Adherent
from utils.helpers import load_json, save_json, path_in_data, ask_int, ask_str
ADHERENTS_FILE = "adherents.json"

def _load_adherents():
    raw = load_json(ADHERENTS_FILE)
    return [Adherent.from_dict(d) for d in raw]

def _save_adherents(adherents):
    raw = [a.to_dict() for a in adherents]
    save_json(ADHERENTS_FILE, raw)

def ajouter_adherent():
    print("\n--- Ajouter un adhérent ---")
    code = ask_int("Code adhérent (numérique) : ")
    adherents = _load_adherents()
    if any(a.code_adh == code for a in adherents):
        print("Un adhérent avec ce code existe déjà.")
        return
    nom = ask_str("Nom : ")
    prenom = ask_str("Prénom : ") 
    adresse = ask_str("Adresse : ")
    nbr_emprunts = ask_str("nombre emprunts : ")
    a = Adherent(code, nom, prenom, adresse, nbr_emprunts)
    adherents.append(a)
    _save_adherents(adherents)
    print("Adhérent ajouté avec succès.")

def modifier_adherent():
    print("\n--- Modifier un adhérent ---")
    code = ask_int("Code adhérent : ")
    adherents = _load_adherents()
    
    for a in adherents:
        if a.code_adh == code:
            while True:
                print(f"\nModifier adhérent : {a.nom} {a.prenom} (Code: {a.code_adh})")
                print("1. Nom")
                print("2. Prénom")
                print("3. Adresse")
                print("4. nbr_emprunts")
                print("5. Terminer modification")
                
                choix = input("Choix : ").strip()
                
                if choix == "1":
                    a.nom = input(f"Nouveau nom ({a.nom}) : ").strip() or a.nom
                    print("Nom modifié.")
                elif choix == "2":
                    a.prenom = input(f"Nouveau prénom ({a.prenom}) : ").strip() or a.prenom
                    print("Prénom modifié.")
                elif choix == "3":
                    a.adresse = input(f"Nouvelle adresse ({a.adresse}) : ").strip() or a.adresse
                    print("Adresse modifiée.")
                elif choix == "4":
                    a.adresse = input(f"Nouveau nombre emprunts ({a.nbr_emprunts}) : ").strip() or a.nbr_emprunts
                    print(" nombre emprunts modifié.")
                elif choix == "5":
                    _save_adherents(adherents)
                    print("Modifications enregistrées.")
                    return
                else:
                    print("Choix invalide.")
            return

    print("Adhérent non trouvé.")


def supprimer_adherent():
    print("\n--- Supprimer un adhérent ---")
    code = ask_int("Code adhérent : ")
    adherents = _load_adherents()
    remaining = [a for a in adherents if a.code_adh != code]
    if len(remaining) == len(adherents):
        print("Adhérent non trouvé.")
    else:
        _save_adherents(remaining)
        print("Adhérent supprimé.")

def rechercher_par_id(code):
    adherents = _load_adherents()
    for a in adherents:
        if a.code_adh == code:
            return a
    return None

def rechercher_par_nom(nom):
    adherents = _load_adherents()
    return [a for a in adherents if nom.lower() in a.nom.lower()]

def afficher_adherents():
    adherents = _load_adherents()
    if not adherents:
        print("Aucun adhérent.")
        return
    adherents_sorted = sorted(adherents, key=lambda x: x.nom.lower())
    print("\nListe des adhérents (ordre alphabétique) :")
    for a in adherents_sorted:
        print(f"- {a.code_adh} | {a.nom} {a.prenom} | adresse: {a.adresse} | emprunts tot.: {a.nbr_emprunts}")

def menu_adherents():
    while True:
        print("\n--- GESTION DES ADHERENTS ---")
        print("1. Ajouter")
        print("2. Modifier")
        print("3. Supprimer")
        print("4. Afficher (ordre alphabétique)")
        print("5. Rechercher par ID")
        print("6. Rechercher par nom")
        print("7. Retour")
        choix = input("Choix : ").strip()
        if choix == "1":
            ajouter_adherent()
        elif choix == "2":
            modifier_adherent()
        elif choix == "3":
            supprimer_adherent()
        elif choix == "4":
            afficher_adherents()
        elif choix == "5":
            code = ask_int("Code adhérent : ")
            a = rechercher_par_id(code)
            if a: print(a.to_dict())
            else: print("Non trouvé.")
        elif choix == "6":
            nom = ask_str("Nom à chercher : ")
            res = rechercher_par_nom(nom)
            if res:
                for a in res: print(a.to_dict())
            else:
                print("Aucun résultat.")
        elif choix == "7":
            break
        else:
            print("Choix invalide.")

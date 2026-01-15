from models.livre import Livre
from utils.helpers import load_json, save_json, ask_int, ask_str

AUTEURS_FILE = "auteurs.json"
LIVRES_FILE = "livres.json"

# --- Fonctions internes pour charger et sauvegarder ---
def _load_livres():
    raw = load_json(LIVRES_FILE)
    return [Livre.from_dict(d) for d in raw]

def _save_livres(livres):
    save_json(LIVRES_FILE, [l.to_dict() for l in livres])

# --- Ajouter un livre ---
def ajouter_livre():
    print("\n--- Ajouter un livre ---")
    code = ask_int("Code livre : ")
    livres = _load_livres()
    if any(l.code_livre == code for l in livres):
        print("Livre existant.")
        return
    titre = ask_str("Titre : ")
    auteur_id = ask_int("Code auteur : ")
    nbre_pages = ask_int("Nombre de pages : ")
    exemplaires = ask_int("Nombre d'exemplaires : ")
    dispo_input = input("Disponible ? (O/N) : ").strip().lower()
    disponible = True if dispo_input == 'o' else False
    l = Livre(code, titre, auteur_id, nbre_pages, exemplaires, disponible)
    livres.append(l)
    _save_livres(livres)
    print("Livre ajouté.")

# --- Modifier un livre ---
def modifier_livre():
    print("\n--- Modifier un livre ---")
    code = ask_int("Code livre : ")
    livres = _load_livres()
    
    for l in livres:
        if l.code_livre == code:
            while True:
                print(f"\nModifier livre : {l.titre} (Code: {l.code_livre})")
                print("1. Titre")
                print("2. Auteur")
                print("3. Nombre de pages")
                print("4. Nombre d'exemplaires")
                print("5. Disponibilité")
                print("6. Terminer modification")
                
                choix = input("Choix : ").strip()
                
                if choix == "1":
                    l.titre = input(f"Nouveau titre ({l.titre}) : ").strip() or l.titre
                    print("Titre modifié.")
                elif choix == "2":
                    auteur_id = input(f"Nouveau code auteur ({l.auteur_id}) : ").strip()
                    if auteur_id:
                        l.auteur_id = int(auteur_id)
                        print("Auteur modifié.")
                elif choix == "3":
                    nbre_pages = input(f"Nbre de pages ({l.nbre_pages}) : ").strip()
                    if nbre_pages:
                        l.nbre_pages = int(nbre_pages)
                        print("Nombre de pages modifié.")
                elif choix == "4":
                    exemplaires = input(f"Nombre d'exemplaires ({l.exemplaires}) : ").strip()
                    if exemplaires:
                        l.exemplaires = int(exemplaires)
                        print("Exemplaires modifiés.")
                elif choix == "5":
                    dispo_input = input(f"Disponible ? ({'O' if l.disponible else 'N'}) [O/N] : ").strip().lower()
                    if dispo_input in ["o", "n"]:
                        l.disponible = True if dispo_input == "o" else False
                        print("Disponibilité modifiée.")
                elif choix == "6":
                    _save_livres(livres)
                    print("Modifications enregistrées.")
                    return
                else:
                    print("Choix invalide.")
            return

    print("Livre non trouvé.")


# --- Supprimer un livre ---
def supprimer_livre():
    print("\n--- Supprimer un livre ---")
    code = ask_int("Code livre : ")
    livres = _load_livres()
    remaining = [l for l in livres if l.code_livre != code]
    if len(remaining) == len(livres):
        print("Livre non trouvé.")
    else:
        _save_livres(remaining)
        print("Livre supprimé.")

# --- Afficher tous les livres ---
def afficher_livres():
    livres = _load_livres()
    if not livres:
        print("Aucun livre.")
        return
    for l in sorted(livres, key=lambda x: x.titre.lower()):
        dispo = "Disponible" if l.disponible else "Non disponible"
        print(f"- {l.code_livre} | {l.titre} | Auteur ID: {l.auteur_id} | Pages: {l.nbre_pages} | "
              f"Exemplaires: {l.exemplaires} | Emprunts tot.: {l.nb_emprunt_total} | {dispo}")

# --- Afficher l'état d'un livre ---
def etat_livre():
    livres = _load_livres()
    code = ask_int("Code livre : ")
    for livre in livres:
        if livre.code_livre == code:
            dispo = "Disponible" if getattr(livre, "disponible", True) else "Non disponible"
            print(dispo)
            return
    print("Livre non trouvé")

def stats_parc_livres_ascii():
    livres = _load_livres()
    print("\nNombre total de types de livres :", len(livres))
    print("Nombre total d'exemplaires :", sum(l.exemplaires for l in livres))
    print("\nHistogramme des exemplaires par livre :")
    for l in livres:
        print(f"{l.titre} | ({l.exemplaires})")



# --- Menu principal des livres ---
def menu_livres():
    while True:
        print("\n--- GESTION DES LIVRES ---")
        print("1. Ajouter")
        print("2. Modifier")
        print("3. Supprimer")
        print("4. Afficher (ordre alphabétique)")
        print("5. Afficher état d'un livre")
        print("6. Statistiques")
        print("7. Retour")
        choix = input("Choix : ").strip()
        if choix == "1":
            ajouter_livre()
        elif choix == "2":
            modifier_livre()
        elif choix == "3":
            supprimer_livre()
        elif choix == "4":
            afficher_livres()
        elif choix == "5":
            etat_livre()
        elif choix == "6":
            stats_parc_livres_ascii()
        elif choix == "7":
            break
        else:
            print("Choix invalide.")

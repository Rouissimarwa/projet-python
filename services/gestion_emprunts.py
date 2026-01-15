from datetime import datetime, timedelta
from utils.helpers import load_json, save_json, ask_int, path_in_data
from services.gestion_livres import _load_livres, _save_livres
from services.gestion_adherents import _load_adherents, _save_adherents, rechercher_par_id
EMPRUNTS_FILE = "emprunts.json"

def _load_emprunts():
    return load_json(EMPRUNTS_FILE)

def _save_emprunts(emprunts):
    save_json(EMPRUNTS_FILE, emprunts)

def _next_emprunt_id(emprunts):
    if not emprunts:
        return 1
    return max(e["code_emprunt"] for e in emprunts) + 1

def emprunter_livre():
    print("\n--- Emprunter un livre ---")
    code_livre = ask_int("Code livre : ")
    code_adh = ask_int("Code adhérent : ")

    livres = _load_livres()
    adherents = _load_adherents()
    livre = next((l for l in livres if l.code_livre == code_livre), None)
    adherent = next((a for a in adherents if a.code_adh == code_adh), None)
    if not livre:
        print("Livre non trouvé.")
        return
    if not adherent:
        print("Adhérent non trouvé.")
        return
    if livre.exemplaires <= 0:
        print("Aucun exemplaire disponible.")
        return

    emprunts = _load_emprunts()
    new_id = _next_emprunt_id(emprunts)
    date_emprunt = datetime.now().isoformat()
    emprunt = {
        "code_emprunt": new_id,
        "code_livre": livre.code_livre,
        "code_adh": adherent.code_adh,
        "date_emprunt": date_emprunt,
        "date_retour": None
    }
    emprunts.append(emprunt)
    _save_emprunts(emprunts)

    # mettre à jour exemplaires et compteur
    livre.exemplaires -= 1
    livre.nb_emprunt_total += 1
    _save_livres(livres)

    adherent.nbr_emprunts += 1
    _save_adherents(adherents)

    print(f"Emprunt enregistré (ID: {new_id}). Date: {date_emprunt}")

def liste_emprunts(actifs_only=False):
    emprunts = _load_emprunts()
    if actifs_only:
        emprunts = [e for e in emprunts if e["date_retour"] is None]
    if not emprunts:
        print("Aucun emprunt.")
        return
    print("\nListe des emprunts :")
    for e in emprunts:
        dr = e["date_retour"] or "ENCOURS"
        print(f"- ID {e['code_emprunt']} | Livre {e['code_livre']} | Adh {e['code_adh']} | Emprunt: {e['date_emprunt']} | Retour: {dr}")

def rendre_livre():
    print("\n--- Rendre un livre ---")
    code_emprunt = ask_int("Code emprunt : ")
    emprunts = _load_emprunts()
    for e in emprunts:
        if e["code_emprunt"] == code_emprunt:
            if e["date_retour"] is not None:
                print("Livre déjà rendu.")
                return
            e["date_retour"] = datetime.now().isoformat()
            _save_emprunts(emprunts)

            # Restaurer exemplaire
            livres = _load_livres()
            livre = next((l for l in livres if l.code_livre == e["code_livre"]), None)
            if livre:
                livre.exemplaires += 1
                _save_livres(livres)
            print("Livré rendu enregistré.")
            return
    print("Emprunt non trouvé.")

def retardataires():
    print("\n--- Retardataires (prêt > 15 jours) ---")
    emprunts = _load_emprunts()
    now = datetime.now()
    retard = []
    for e in emprunts:
        if e["date_retour"] is None:
            d = datetime.fromisoformat(e["date_emprunt"])
            if now - d > timedelta(days=15):
                retard.append(e)
    if not retard:
        print("Aucun retardataire.")
        return
    for r in retard:
        days = (now - datetime.fromisoformat(r["date_emprunt"])).days
        print(f"- Emprunt {r['code_emprunt']} | Livre {r['code_livre']} | Adh {r['code_adh']} | Jours: {days}")

def emprunts_par_adherent(code_adh):
    emprunts = _load_emprunts()
    return [e for e in emprunts if e["code_adh"] == code_adh]

def stats_emprunts_top_ascii(top_n=5):
    emprunts = _load_emprunts()
    counts = {}
    for e in emprunts:
        counts[e["code_livre"]] = counts.get(e["code_livre"], 0) + 1
    sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)[:top_n]
    print("\nTop livres empruntés :")
    for code, cnt in sorted_counts:
        print(f"Livre {code} | ({cnt})")


def menu_emprunts():
    while True:
        print("\n--- GESTION DES EMPRUNTS ---")
        print("1. Emprunter un livre")
        print("2. Liste des emprunts (tous)")
        print("3. Liste des emprunts en cours")
        print("4. Rendre un livre")
        print("5. Retardataires")
        print("6. Emprunts d'un adhérent")
        print("7. Statistiques")
        print("8. Retour")
        choix = input("Choix : ").strip()
        if choix == "1":
            emprunter_livre()
        elif choix == "2":
            liste_emprunts(actifs_only=False)
        elif choix == "3":
            liste_emprunts(actifs_only=True)
        elif choix == "4":
            rendre_livre()
        elif choix == "5":
            retardataires()
        elif choix == "6":
            code = ask_int("Code adhérent : ")
            e = emprunts_par_adherent(code)
            if e:
                for item in e: print(item)
            else:
                print("Aucun emprunt pour cet adhérent.")
        elif choix == "6":
            stats_emprunts_top_ascii()
        elif choix == "7":
            break
        else:
            print("Choix invalide.")

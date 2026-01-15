from services.gestion_adherents import menu_adherents
from services.gestion_livres import menu_livres
from services.gestion_auteurs import menu_auteurs
from services.gestion_emprunts import menu_emprunts

def afficher_menu():
    print("\n===== MENU PRINCIPAL – GESTION BIBLIOTHÈQUE =====")
    print("1. Gestion des adhérents")
    print("2. Gestion des livres")
    print("3. Gestion des auteurs")
    print("4. Gestion des emprunts")
    print("5. Statistiques générales")
    print("6. Quitter")

def main():
    while True:
        afficher_menu()
        choix = input("Votre choix : ").strip()

        if choix == "1":
            menu_adherents()
        elif choix == "2":
            menu_livres()
        elif choix == "3":
            menu_auteurs()
        elif choix == "4":
            menu_emprunts()
        elif choix == "5":
            # import local to avoid circular on startup
            from services.gestion_livres import stats_parc_livres_ascii
            from services.gestion_emprunts import stats_emprunts_top_ascii
            print("\n--- STATISTIQUES GÉNÉRALES ---")
            stats_parc_livres_ascii()
            stats_emprunts_top_ascii()
        elif choix == "6":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")

if __name__ == "__main__":
    main()

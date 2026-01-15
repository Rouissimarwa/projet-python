class Livre:
    def __init__(self, code_livre: int, titre: str, auteur_id: int, nbre_pages: int = 0, exemplaires: int = 1, disponible: bool = True):
        self.code_livre = int(code_livre)
        self.titre = titre
        self.auteur_id = int(auteur_id)
        self.nbre_pages = int(nbre_pages)
        self.exemplaires = int(exemplaires)
        self.disponible = disponible       # nouveau champ
        self.nb_emprunt_total = 0  # compteur

    def to_dict(self):
        return {
            "code_livre": self.code_livre,
            "titre": self.titre,
            "auteur_id": self.auteur_id,
            "nbre_pages": self.nbre_pages,
            "exemplaires": self.exemplaires,
            "disponible": self.disponible, 
            "nb_emprunt_total": self.nb_emprunt_total
        }

    @staticmethod
    def from_dict(d):
        livre = Livre(
            d["code_livre"],
            d["titre"],
            d["auteur_id"],
            d.get("nbre_pages", 0),
            d.get("exemplaires", 1),
            d.get("disponible", True)     # charger la disponibilité
        )
        livre.nb_emprunt_total = d.get("nb_emprunt_total", 0)
        return livre

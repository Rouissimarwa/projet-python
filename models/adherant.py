class Adherent:
    def __init__(self, code_adh: int, nom: str, prenom: str = "", adresse: str = "", classe="", nbr_emprunts: int = 0):
        self.code_adh = int(code_adh)
        self.nom = nom
        self.prenom = prenom
        self.adresse = adresse
        self.classe = classe          # <-- ajouté ici
        self.nbr_emprunts = int(nbr_emprunts)

    def to_dict(self):
        return {
            "code_adh": self.code_adh,
            "nom": self.nom,
            "prenom": self.prenom,
            "adresse": self.adresse,
            "classe": self.classe,
            "nbr_emprunts": self.nbr_emprunts
        }

    @staticmethod
    def from_dict(d):
        return Adherent(
            d["code_adh"],
            d["nom"],
            d.get("prenom", ""),
            d.get("adresse", ""),
            d.get("classe", ""),         # <-- ajouté ici
            d.get("nbr_emprunts", 0)
        )

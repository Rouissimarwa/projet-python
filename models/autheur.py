class Auteur:
    def __init__(self, code_auteur: int, nom: str, prenom: str = ""):
        self.code_auteur = int(code_auteur)
        self.nom = nom
        self.prenom = prenom

    def to_dict(self):
        return {
            "code_auteur": self.code_auteur,
            "nom": self.nom,
            "prenom": self.prenom
        }

    @staticmethod
    def from_dict(d):
        return Auteur(
            d["code_auteur"],
            d["nom"],
            d.get("prenom", "")
        )

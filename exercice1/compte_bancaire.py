"""Exercice 1 : gestion d'un compte bancaire avec exceptions personnalisées."""


class SoldeInsuffisantException(Exception):
    """Levée lorsqu'un retrait dépasse le solde disponible."""


class MontantInvalideException(Exception):
    """Levée lorsqu'un montant de transaction n'est pas strictement positif."""


class CompteBancaire:
    def __init__(self, nom: str, solde: float = 0):
        if not nom or not nom.strip():
            raise ValueError("Le nom du titulaire est obligatoire.")
        if solde < 0:
            raise MontantInvalideException("Le solde initial ne peut pas être négatif.")
        self.nom = nom.strip()
        self.solde = float(solde)

    def deposer(self, montant: float) -> None:
        if montant <= 0:
            raise MontantInvalideException("Le dépôt doit être strictement positif.")
        self.solde += montant

    def retirer(self, montant: float) -> None:
        if montant <= 0:
            raise MontantInvalideException("Le retrait doit être strictement positif.")
        if montant > self.solde:
            raise SoldeInsuffisantException("Solde insuffisant pour ce retrait.")
        self.solde -= montant

    def afficher(self) -> None:
        print(f"Compte: {self.nom}, Solde: {self.solde:g}€")


if __name__ == "__main__":
    compte = CompteBancaire("Alice", 100)
    compte.afficher()
    try:
        compte.retirer(150)
    except SoldeInsuffisantException as erreur:
        print("Erreur:", erreur)

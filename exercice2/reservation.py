"""Exercice 2 : réservation de places avec une hiérarchie d'exceptions."""


class ReservationException(Exception):
    """Classe de base des erreurs liées aux réservations."""


class CapaciteDepasseeException(ReservationException):
    """Levée lorsque la capacité de l'événement serait dépassée."""


class NombreInvalideException(ReservationException):
    """Levée lorsque le nombre de places demandé est invalide."""


class NomClientInvalideException(ReservationException):
    """Levée lorsque le nom du client est vide."""


class Evenement:
    def __init__(self, nom: str, capacite: int):
        if not nom or not nom.strip():
            raise ValueError("Le nom de l'événement est obligatoire.")
        if not isinstance(capacite, int) or isinstance(capacite, bool) or capacite <= 0:
            raise NombreInvalideException("La capacité doit être un entier positif.")
        self.nom = nom.strip()
        self.capacite = capacite
        self.places_reservees = 0

    def reserver(self, nom_client: str, nb_places: int) -> None:
        if not isinstance(nom_client, str) or not nom_client.strip():
            raise NomClientInvalideException("Nom du client requis.")
        if not isinstance(nb_places, int) or isinstance(nb_places, bool) or nb_places <= 0:
            raise NombreInvalideException("Nombre de places invalide.")
        if self.places_reservees + nb_places > self.capacite:
            raise CapaciteDepasseeException("Capacité dépassée.")

        self.places_reservees += nb_places
        print(f"Réservation confirmée pour {nom_client.strip()} ({nb_places} places).")

    def afficher(self) -> None:
        print(
            f"Événement: {self.nom} — "
            f"{self.places_reservees}/{self.capacite} places réservées"
        )


if __name__ == "__main__":
    event = Evenement("Concert", 5)
    try:
        event.reserver("", 2)
    except ReservationException as erreur:
        print("Erreur:", erreur)

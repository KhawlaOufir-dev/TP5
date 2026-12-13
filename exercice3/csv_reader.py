"""Lecture et validation sécurisées d'un fichier CSV d'articles."""

import csv
from pathlib import Path


class CsvException(Exception):
    """Classe de base des erreurs d'import CSV."""


class FichierIntrouvableException(CsvException):
    """Le fichier CSV demandé n'existe pas ou n'est pas accessible."""


class LigneInvalideException(CsvException):
    """Une ligne CSV ne respecte pas le format attendu."""


class PrixNegatifException(CsvException):
    """Le prix d'un article est nul ou négatif."""


def charger_csv(chemin):
    """Charge un CSV séparé par ';' et renvoie une liste de dictionnaires.

    Chaque dictionnaire contient les clés id, nom et prix.
    Les lignes entièrement vides sont ignorées.
    """
    chemin = Path(chemin)
    if not chemin.is_file():
        raise FichierIntrouvableException(f"Fichier introuvable : {chemin}")

    articles = []
    try:
        with chemin.open("r", encoding="utf-8-sig", newline="") as fichier:
            lecteur = csv.reader(fichier, delimiter=";")
            for numero, ligne in enumerate(lecteur, start=1):
                if not ligne or all(not cellule.strip() for cellule in ligne):
                    continue

                if not articles and [c.strip().lower() for c in ligne] == ["id", "nom", "prix"]:
                    continue

                if len(ligne) != 3:
                    raise LigneInvalideException(
                        f"Ligne {numero} : 3 colonnes attendues, {len(ligne)} reçue(s)."
                    )

                identifiant, nom, prix_texte = (cellule.strip() for cellule in ligne)
                if not identifiant or not nom:
                    raise LigneInvalideException(
                        f"Ligne {numero} : l'identifiant et le nom sont obligatoires."
                    )

                try:
                    prix = float(prix_texte)
                except ValueError as erreur:
                    raise LigneInvalideException(
                        f"Ligne {numero} : le prix doit être numérique."
                    ) from erreur

                if prix <= 0:
                    raise PrixNegatifException(
                        f"Ligne {numero} : le prix doit être strictement positif."
                    )

                articles.append({"id": identifiant, "nom": nom, "prix": prix})
    except UnicodeDecodeError as erreur:
        raise LigneInvalideException("Le fichier n'est pas encodé en UTF-8.") from erreur
    except OSError as erreur:
        raise FichierIntrouvableException(
            f"Impossible de lire le fichier : {chemin}"
        ) from erreur

    return articles

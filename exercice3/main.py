"""Point d'entrée de l'import CSV sécurisé."""

import argparse
import logging

from csv_reader import (
    charger_csv,
    CsvException,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException,
)

logging.basicConfig(
    filename="erreurs.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8",
)


def main():
    parser = argparse.ArgumentParser(description="Importer un catalogue d'articles CSV.")
    parser.add_argument("chemin", help="Chemin du fichier CSV à importer")
    args = parser.parse_args()

    try:
        articles = charger_csv(args.chemin)
    except FichierIntrouvableException as erreur:
        logging.exception("Fichier CSV introuvable ou illisible")
        print(f"Erreur fichier : {erreur}")
    except PrixNegatifException as erreur:
        logging.exception("Prix invalide")
        print(f"Erreur de prix : {erreur}")
    except LigneInvalideException as erreur:
        logging.exception("Ligne CSV invalide")
        print(f"Erreur de format : {erreur}")
    except CsvException as erreur:
        logging.exception("Erreur CSV")
        print(f"Erreur CSV : {erreur}")
    else:
        print(f"Import réussi : {len(articles)} article(s).")
        for article in articles:
            print(article)


if __name__ == "__main__":
    main()

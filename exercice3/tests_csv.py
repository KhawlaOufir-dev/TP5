"""Tests unitaires de charger_csv avec unittest."""

import tempfile
import unittest
from pathlib import Path

from csv_reader import (
    charger_csv,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException,
)


class TestChargerCsv(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.dossier = Path(self.temp_dir.name)

    def creer_csv(self, contenu):
        chemin = self.dossier / "articles.csv"
        chemin.write_text(contenu, encoding="utf-8")
        return chemin

    def test_trois_articles_valides(self):
        chemin = self.creer_csv(
            "id;nom;prix\n1;Clavier;120.5\n2;Souris;45\n3;Ecran;899.99\n"
        )
        resultat = charger_csv(chemin)
        self.assertEqual(len(resultat), 3)
        self.assertEqual(resultat[0], {"id": "1", "nom": "Clavier", "prix": 120.5})

    def test_lignes_vides_ignorees(self):
        chemin = self.creer_csv("\nid;nom;prix\n\n1;Clavier;20\n   \n")
        self.assertEqual(len(charger_csv(chemin)), 1)

    def test_fichier_absent(self):
        with self.assertRaises(FichierIntrouvableException):
            charger_csv(self.dossier / "absent.csv")

    def test_prix_non_numerique(self):
        chemin = self.creer_csv("1;Clavier;abc\n")
        with self.assertRaises(LigneInvalideException):
            charger_csv(chemin)

    def test_prix_negatif(self):
        chemin = self.creer_csv("1;Clavier;-10\n")
        with self.assertRaises(PrixNegatifException):
            charger_csv(chemin)

    def test_prix_zero_refuse(self):
        chemin = self.creer_csv("1;Clavier;0\n")
        with self.assertRaises(PrixNegatifException):
            charger_csv(chemin)

    def test_colonne_manquante(self):
        chemin = self.creer_csv("1;Clavier\n")
        with self.assertRaises(LigneInvalideException):
            charger_csv(chemin)

    def test_colonne_supplementaire(self):
        chemin = self.creer_csv("1;Clavier;20;extra\n")
        with self.assertRaises(LigneInvalideException):
            charger_csv(chemin)


if __name__ == "__main__":
    unittest.main()

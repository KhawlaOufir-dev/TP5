# TP5 — Exceptions personnalisées en Python

Ce dépôt regroupe les trois exercices du TP sur la gestion des exceptions.

## Structure

```text
TP5/
├── README.md
├── exercice1/
│   └── compte_bancaire.py
├── exercice2/
│   └── reservation.py
└── exercice3/
    ├── csv_reader.py
    ├── main.py
    ├── tests_csv.py
    └── articles.csv
```

## Prérequis
- Python 3.10 ou supérieur
- Aucune bibliothèque externe

## Exercice 1 — Compte bancaire
```bash
python exercice1/compte_bancaire.py
```

## Exercice 2 — Réservation
```bash
python exercice2/reservation.py
```

## Exercice 3 — Import CSV sécurisé
Depuis le dossier `exercice3` :

```bash
python main.py articles.csv
python -m unittest -v
```

Le CSV utilise le point-virgule comme séparateur et l'en-tête `id;nom;prix`.
Les lignes vides sont ignorées. Le prix doit être numérique et strictement positif.

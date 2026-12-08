"""Copie dans site/donnees/ les CSV des manuscrits que lisent les graphiques du site.

Lancé par Quarto avant chaque rendu (pre-render, voir _quarto.yml). Les CSV restent
versionnés dans manuscrit/data/ : site/donnees/ est une copie, ignorée par Git.
"""
import shutil
from pathlib import Path

ICI = Path(__file__).resolve().parent
SOURCE = ICI.parent / "manuscrit" / "data"
CIBLE = ICI / "donnees"
FICHIERS = ["fig_h_emploi.csv"]

CIBLE.mkdir(exist_ok=True)
for nom in FICHIERS:
    shutil.copy2(SOURCE / nom, CIBLE / nom)

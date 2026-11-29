"""Figure forte du chapitre « Une société de paysans » : l'emploi par secteur, France 1400-2025, et l'agriculture britannique.

Écrit data/fig_h_emploi.csv (format large, une colonne par série et par niveau de fiabilité), à partir de :
- data/A_france_emploi_secteurs.csv (France : Allen 2000 via Broadberry et Gardner 2013 ; HRV 2014 d'après Mitchell ; INSEE) ;
- articles/societe-de-services/data/A_pays_emploi_secteurs.csv (Angleterre puis Grande-Bretagne : Broadberry, Campbell et
  van Leeuwen 2013, tableau 7B, 1381-1851 ; Royaume-Uni : HRV 2014, 1861-2010).
Aucun calcul : sélection et mise en colonnes. Les recensements HRV de 1954-1968 ne sont pas repris pour la France
(ils recouvrent la série INSEE, avec une autre définition : voir l'en-tête du CSV source).
"""
import csv, io
from pathlib import Path

racine = Path(__file__).resolve().parent.parent
d = racine / "data"
src_pays = racine.parent / "articles" / "societe-de-services" / "data" / "A_pays_emploi_secteurs.csv"


def lire(p):
    return list(csv.DictReader(io.StringIO("".join(l for l in open(p, encoding="utf-8") if not l.startswith("#")))))


cols = ["fr_agri_est", "fr_agri_rec", "fr_ind_rec", "fr_serv_rec", "fr_agri_off", "fr_ind_off", "fr_serv_off", "gb_agri"]
t = {}
for r in lire(d / "A_france_emploi_secteurs.csv"):
    a, s = int(r["annee"]), r["source_code"]
    ligne = t.setdefault(a, {})
    if s == "ALLEN2000_via_BG2013":
        ligne["fr_agri_est"] = r["agriculture"]
    elif s == "HRV2014_Mitchell" and a <= 1946:
        ligne.update(fr_agri_rec=r["agriculture"], fr_ind_rec=r["industrie"], fr_serv_rec=r["services"])
    elif s == "INSEE_CNA2020_T6208":
        ligne.update(fr_agri_off=r["agriculture"], fr_ind_off=r["industrie"], fr_serv_off=r["services"])
for r in lire(src_pays):
    a, s, p = int(r["annee"]), r["source_code"], r["pays"]
    if (p == "Angleterre/Grande-Bretagne" and s == "BCV2013_T7B") or (p == "Royaume-Uni" and s == "HRV2014" and a >= 1861):
        t.setdefault(a, {})["gb_agri"] = r["agriculture"]

with open(d / "fig_h_emploi.csv", "w", encoding="utf-8", newline="") as f:
    f.write("# Dérivé par scripts/derive_fig_h_emploi.py. Part de l'emploi (ou de la population active) par secteur, en %.\n"
            "# fr_agri_est : France, agriculture, Allen (2000) via Broadberry et Gardner (2013), estimations indirectes 1400-1800.\n"
            "# fr_*_rec : France, recensements 1856-1946, Herrendorf, Rogerson et Valentinyi (2014) d'après Mitchell (2007), via OWID.\n"
            "# fr_*_off : France, INSEE, comptes nationaux base 2020, tableau 6.208, emploi intérieur 1949-2025.\n"
            "# gb_agri : agriculture, Angleterre (1381-1700) puis Grande-Bretagne (1759-1851), Broadberry, Campbell et van Leeuwen (2013),\n"
            "#   tableau 7B ; Royaume-Uni 1861-2010, HRV (2014). Rupture de source et de territoire en 1851/1861.\n"
            "# RUPTURE France : recensements (population active) jusqu'en 1946, emploi intérieur INSEE ensuite.\n")
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["annee"] + cols)
    for a in sorted(t):
        w.writerow([a] + [t[a].get(c, "") for c in cols])

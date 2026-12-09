"""Extraits pour les figures (filtrage, pivot, changement d'unité seulement).

Lancer depuis manuscrit/ :  python3 -I scripts/derive_figures.py
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


def lire(nom):
    with open(DATA / nom, encoding="utf-8") as f:
        lignes = [l for l in f if not l.startswith("#")]
    return list(csv.DictReader(lignes))


def ecrire(nom, entete, colonnes, lignes):
    with open(DATA / nom, "w", encoding="utf-8", newline="") as f:
        for l in entete:
            f.write(f"# {l}\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(colonnes)
        w.writerows(lignes)


def num(x, div=1.0):
    return "" if x in ("", None) else f"{float(x) / div:.4g}"


# Maddison : PIB par habitant (milliers de $ 2011) et population de la France (millions).
m = lire("maddison_pib_hab_population.csv")
pays = ["FRA", "GBR", "USA"]
par_annee = {}
for r in m:
    if r["code_pays"] in pays:
        d = par_annee.setdefault(int(r["annee"]), {})
        d["pib_" + r["code_pays"]] = num(r["pib_hab"], 1000)
        if r["code_pays"] == "FRA":
            d["pop_FRA"] = num(r["population_milliers"], 1000)
cols = ["annee"] + [f"pib_{p}" for p in pays] + ["pop_FRA"]
ecrire(
    "fig_maddison.csv",
    ["Dérivé de maddison_pib_hab_population.csv (Maddison Project Database 2023).",
     "pib_* : PIB par habitant, milliers de dollars internationaux 2011 ; pop_FRA : millions. Années >= 1500."],
    cols,
    [[a] + [par_annee[a].get(c, "") for c in cols[1:]] for a in sorted(par_annee) if a >= 1500],
)

# WID : part des 10 % les plus riches, France (annuel et repères séparés) et États-Unis.
w = lire("wid_inegalites.csv")
par_annee = {}
for r in w:
    if r["pays"] == "France":
        cle = "fr_repere" if r["type_annee"] == "repere" else "fr_annuel"
    elif r["pays"] == "Etats_Unis" and r["type_annee"] != "repere":
        cle = "us_annuel"
    else:
        continue
    par_annee.setdefault(int(r["annee"]), {})[cle] = r["part_top10"]
cols = ["annee", "fr_annuel", "fr_repere", "us_annuel"]
ecrire(
    "fig_top10.csv",
    ["Dérivé de wid_inegalites.csv (WID, sptinc992j p90p100).",
     "Part du revenu national avant impôt des 10 % les plus riches, en %. fr_repere : années repères (1820, 1850, 1880)."],
    cols,
    [[a] + [par_annee[a].get(c, "") for c in cols[1:]] for a in sorted(par_annee)],
)
print("ok")


# France, découpée selon la fiabilité de la source : est = estimation indirecte (points),
# rec = reconstruction (tirets), off = statistique officielle (trait plein).
# Les coupures suivent les ruptures de source documentées dans les en-têtes des CSV.
# Le point de coupure appartient aux deux segments qui se suivent, pour que la courbe soit continue,
# sauf pour les inégalités : la rupture de méthode de 1980 reste visible.
fr = {}


def poser(annee, col, val):
    if val not in ("", None):
        fr.setdefault(int(float(annee)), {})[col] = val


def decouper(annee, val, prefixe, segments):
    """segments : liste (suffixe, debut inclus, fin incluse)."""
    a = int(float(annee))
    for suffixe, debut, fin in segments:
        if debut <= a <= fin:
            poser(a, f"{prefixe}_{suffixe}", val)


for r in m:
    if r["code_pays"] == "FRA":
        decouper(r["annee"], num(r["pib_hab"], 1000), "pib",
                 [("est", 1500, 1819), ("rec", 1820, 1950), ("off", 1950, 2100)])
        decouper(r["annee"], num(r["population_milliers"], 1000), "pop",
                 [("est", 1500, 1819), ("off", 1820, 2100)])
for r in lire("fig_energie_longue.csv"):
    decouper(r["annee"], r["France"], "e", [("rec", 0, 1950), ("off", 1950, 2100)])
for r in lire("productivite_annuelle.csv"):
    decouper(r["annee"], r["y_l_FRA"], "yl", [("rec", 0, 1950), ("off", 1950, 2100)])
for r in lire("wid_capital_revenu.csv"):
    if r["pays"] == "France":
        decouper(r["annee"], r["k_sur_y"], "ky", [("rec", 0, 1970), ("off", 1970, 2100)])
for r in w:
    if r["pays"] == "France":
        if r["type_annee"] == "repere":
            poser(r["annee"], "top10_est", r["part_top10"])
        else:
            decouper(r["annee"], r["part_top10"], "top10", [("rec", 1900, 1979), ("off", 1980, 2100)])
for r in lire("E_heures_longue.csv"):
    decouper(r["annee"], r["France"], "h", [("est", 0, 1949), ("off", 1950, 2100)])

cols = ["annee", "pib_est", "pib_rec", "pib_off", "pop_est", "pop_off", "e_rec", "e_off",
        "yl_rec", "yl_off", "ky_rec", "ky_off", "top10_est", "top10_rec", "top10_off", "h_est", "h_off"]
ecrire(
    "fig_france_qualite.csv",
    ["France : séries découpées selon la fiabilité de la source. Dérivé de fig_maddison (sources : voir",
     "maddison_pib_hab_population.csv), fig_energie_longue.csv, productivite_annuelle.csv, wid_capital_revenu.csv,",
     "wid_inegalites.csv, E_heures_longue.csv. Mêmes unités que fig-grille-production.tex et fig-grille-revenu.tex.",
     "Suffixes : est = estimation indirecte ; rec = reconstruction ; off = statistique officielle.",
     "Coupures : PIB/hab 1820 et 1950 ; population 1820 ; énergie et productivité 1950 ; K/Y 1970 ;",
     "top 10 % : repères avant 1900, données fiscales 1900-1979, comptes distributifs depuis 1980 ; heures 1950."],
    cols,
    [[a] + [fr[a].get(c, "") for c in cols[1:]] for a in sorted(fr) if a >= 1500],
)
print("ok qualite")

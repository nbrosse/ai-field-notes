"""Construit les petits CSV lus par les figures (data/fig_*.csv) à partir des CSV sourcés (data/[A-D]_*.csv).

Aucun chiffre n'est ajouté ici : le script ne fait que filtrer, pivoter et recopier.
Usage : python3 -I scripts/derive_figures.py   (depuis le dossier de l'article)
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


def read(name):
    with open(DATA / name, encoding="utf-8") as f:
        lines = [l for l in f if not l.startswith("#")]
    return list(csv.DictReader(lines))


def write(name, header, rows, comment):
    with open(DATA / name, "w", encoding="utf-8", newline="") as f:
        for c in comment:
            f.write(f"# {c}\n")
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    print(f"{name}: {len(rows)} lignes", file=sys.stderr)


def pick(rows, **kw):
    out = [r for r in rows if all(r.get(k) == v for k, v in kw.items())]
    if len(out) != 1:
        raise ValueError(f"{kw}: {len(out)} lignes")
    return out[0]


# --- Figure : pays, 1970 (GGDC) et 2024 (OIT modélisée) --------------------
pays = read("A_pays_emploi_secteurs.csv")
liste = [  # (étiquette, nom 1970, nom 2024)
    ("Inde", "Inde", "Inde"),
    ("Chine", "Chine", "Chine"),
    ("Corée du Sud", "Coree du Sud", "Coree du Sud"),
    ("Italie", "Italie", "Italie"),
    ("Japon", "Japon", "Japon"),
    ("Allemagne", "Allemagne (Ouest)", "Allemagne"),
    ("France", "France", "France"),
    ("États-Unis", "Etats-Unis", "Etats-Unis"),
    ("Royaume-Uni", "Royaume-Uni", "Royaume-Uni"),
    ("Pays-Bas", "Pays-Bas", "Pays-Bas"),
]
rows = []
for lab, p70, p24 in liste:
    a = pick(pays, pays=p70, annee="1970", source_code="GGDC10S_EMP")
    b = pick(pays, pays=p24, annee="2024", source_code="ILO_WDI")
    rows.append([lab, a["agriculture"], a["industrie"], a["services"],
                 b["agriculture"], b["industrie"], b["services"]])
write("fig_pays_emploi.csv",
      ["pays", "agri1970", "indus1970", "serv1970", "agri2024", "indus2024", "serv2024"],
      rows,
      ["Dérivé de A_pays_emploi_secteurs.csv par scripts/derive_figures.py.",
       "1970 : GGDC 10-Sector (persons engaged ; Allemagne = RFA). 2024 : estimations modélisées OIT (WDI).",
       "Industrie y compris construction. Parts en % de l'emploi."])

# --- Figure : France, VA nominal et volume (INSEE) -------------------------
va = [r for r in read("A_va_nominal_volume.csv")
      if r["pays"] == "France" and r["source_code"].startswith("INSEE")]
write("fig_france_va.csv",
      ["annee", "serv_nominal", "serv_volume", "manuf_nominal", "manuf_volume"],
      [[r["annee"], r["services_nominal"], r["services_volume"],
        r["manuf_nominal"], r["manuf_volume"]] for r in va],
      ["Dérivé de A_va_nominal_volume.csv (INSEE, comptes nationaux base 2020, tableaux 6.201 et 6.202).",
       "Parts de la VA en % ; volume aux prix chaînés de 2020 (non additifs, voir le fichier source)."])

# --- Figure : énergie par habitant sur longue période (base Kander/Warde) --
en = read("C_energie_longue_periode.csv")
pays_en = ["Angleterre_Galles", "France", "Allemagne", "Italie", "Pays-Bas"]
tot = {}
for r in en:
    if r["source_energie"] == "total" and r["pays"] in pays_en and r["GJ_par_hab"]:
        tot.setdefault(int(r["annee"]), {})[r["pays"]] = r["GJ_par_hab"]
annees = sorted(a for a in tot if a % 10 == 0 or a in (1560, 2009))
write("fig_energie_longue.csv", ["annee"] + pays_en,
      [[a] + [tot[a].get(p, "") for p in pays_en] for a in annees],
      ["Dérivé de C_energie_longue_periode.csv (Warde 2007 ; Kander, Malanima et Warde 2013, via Rubio-Varas et Muñoz-Delgado 2019).",
       "GJ par habitant et par an, nourriture humaine et fourrage compris ; électricité primaire comptée à son contenu électrique.",
       "Années multiples de 10, plus 1560 et 2009."])

# --- Figure : France, énergie par source (base Kander) ---------------------
groupes = {
    "muscles": ["nourriture_humains", "fourrage_animaux"],
    "bois": ["bois_biomasse"],
    "eau_vent": ["eau_vent_directs"],
    "charbon": ["charbon"],
    "petrole": ["petrole"],
    "gaz": ["gaz_naturel"],
    "electricite_primaire": ["nucleaire", "electricite_primaire_hydro_eol_sol"],
}
fr = {}
for r in en:
    if r["pays"] == "France" and r["source_energie"] != "total" and r["GJ_par_hab"]:
        fr.setdefault(int(r["annee"]), {})[r["source_energie"]] = float(r["GJ_par_hab"])
rows = []
for a in sorted(x for x in fr if x % 10 == 0 or x == 2009):
    rows.append([a] + [round(sum(fr[a].get(s, 0.0) for s in ss), 2) for ss in groupes.values()])
write("fig_energie_france_sources.csv", ["annee"] + list(groupes), rows,
      ["Dérivé de C_energie_longue_periode.csv (France, base Kander, Malanima et Warde).",
       "GJ par habitant ; muscles = nourriture humaine + fourrage ; électricité primaire = nucléaire + hydro/éolien/solaire (contenu électrique)."])

# --- Figure : professions par pays (Eurostat / ILOSTAT) ---------------------
isco = read("B_isco_pays.csv")
derniere = {}
for r in isco:
    if r["pays"] not in derniere or int(r["annee"]) > int(derniere[r["pays"]]["annee"]):
        derniere[r["pays"]] = r
ordre = [("Espagne", "Espagne"), ("Italie", "Italie"), ("UE27", "UE à 27"), ("Danemark", "Danemark"),
         ("France", "France"), ("Etats-Unis", "États-Unis"), ("Royaume-Uni", "Royaume-Uni (2019)"),
         ("Allemagne", "Allemagne"), ("Suede", "Suède")]
f = lambda r, *ks: round(sum(float(r[k] or 0) for k in ks), 1)
write("fig_isco_pays.csv", ["pays", "annee", "g1a3", "g4", "g5", "g6a8", "g9"],
      [[lab, derniere[p]["annee"], f(derniere[p], "isco1", "isco2", "isco3"), f(derniere[p], "isco4"),
        f(derniere[p], "isco5"), f(derniere[p], "isco6", "isco7", "isco8"), f(derniere[p], "isco9")]
       for p, lab in ordre],
      ["Dérivé de B_isco_pays.csv (Eurostat lfsa_egais ; États-Unis : ILOSTAT). Dernière année disponible.",
       "Parts de l'emploi total en % par grand groupe ISCO-08 ; le reste (forces armées, non-réponses) n'est pas tracé."])

"""Construit les petits CSV lus par les figures (data/fig_*.csv) à partir des CSV sourcés (data/[A-E]_*.csv).

Aucun chiffre n'est ajouté ici : le script ne fait que filtrer, pivoter, recopier et calculer des parts.
Usage : python3 -I scripts/derive_figures.py   (depuis le dossier de l'article)
"""
import csv
import sys
from collections import defaultdict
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
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(f"{name}: {len(rows)} lignes", file=sys.stderr)


# --- Prix Nobel scientifiques : part de chaque pays (affiliation) par décennie
nobel = read("A_nobel_pays_decennie.csv")
tot = defaultdict(float)
val = defaultdict(float)
for r in nobel:
    if r["categorie"] != "total" or r["pays"] in ("aucune", "inconnu"):
        continue
    tot[r["decennie"]] += float(r["affiliation"])
    val[(r["decennie"], r["pays"])] += float(r["affiliation"])
pays_nobel = ["US", "GB", "DE", "FR", "RU", "JP"]
rows = []
for d in sorted(tot):
    debut = int(d.split("-")[0])
    rows.append([debut + 4] + [f"{100 * val[(d, p)] / tot[d]:.1f}" for p in pays_nobel]
                + [f"{100 * (tot[d] - sum(val[(d, p)] for p in pays_nobel)) / tot[d]:.1f}"])
write("fig_nobel_parts.csv", ["milieu"] + pays_nobel + ["autres"], rows,
      ["Dérivé de A_nobel_pays_decennie.csv (catégorie total = physique + chimie + médecine).",
       "Part (%) de chaque pays dans les lauréats par décennie, comptage fractionnaire par pays d'affiliation ;",
       "lauréats sans affiliation exclus du dénominateur. milieu = milieu de la décennie. 2021-2030 = 2021-2026."])

# --- DIRD en % du PIB, pays (OCDE MSTI ; Inde : Banque mondiale) -------------
msti = read("C_ocde_msti_long.csv")
pays_dird = [("France", "FR"), ("Allemagne", "DE"), ("Etats-Unis", "US"), ("Royaume-Uni", "UK"),
             ("Italie", "IT"), ("Japon", "JP"), ("Coree du Sud", "KR"), ("Chine", "CN"),
             ("Russie", "RU"), ("Israel", "IL")]
serie = defaultdict(dict)
for r in msti:
    if r["indicateur"] == "gerd_pct_pib" and r["valeur"]:
        serie[int(r["annee"])][r["pays"]] = r["valeur"]
for r in read("C_inde_monde.csv"):
    if r["zone"] == "Inde" and r["indicateur"] == "dird_pct_pib" and r["valeur"]:
        serie[int(r["annee"])]["Inde"] = r["valeur"]
cols = pays_dird + [("Inde", "IN")]
rows = [[a] + [serie[a].get(p, "") for p, _ in cols] for a in sorted(serie)]
write("fig_dird_pays.csv", ["annee"] + [c for _, c in cols], rows,
      ["Dérivé de C_ocde_msti_long.csv (gerd_pct_pib) et C_inde_monde.csv (Inde, Banque mondiale/UNESCO).",
       "DIRD en % du PIB. Ruptures de séries : voir les fichiers sources (Royaume-Uni vers 2014, Chine 2000)."])

# --- Part des pays dans la DIRD mondiale (OCDE + Chine + Taipei), PPA ------
blocs = read("C_blocs_part_dird.csv")
pays_b = sorted({r["pays"] for r in blocs})
sb = defaultdict(dict)
for r in blocs:
    sb[int(r["annee"])][r["pays"]] = r["part_pct"]
rows = [[a] + [sb[a].get(p, "") for p in pays_b] for a in sorted(sb)]
write("fig_parts_dird.csv", ["annee"] + [p.replace(" ", "_").replace("-", "_") for p in pays_b], rows,
      ["Dérivé de C_blocs_part_dird.csv : part (%) de chaque pays dans la DIRD de l'ensemble OCDE + Chine + Taipei, PPA 2020."])

# --- OST : indice de spécialisation de la France, sciences hors SHS --------
lab = {"mathematiques": "Mathématiques", "physique": "Physique", "sciences_univers": "Sciences de l'univers",
       "biologie_fondamentale": "Biologie fondamentale", "informatique": "Informatique",
       "recherche_medicale": "Recherche médicale", "ingenierie": "Ingénierie",
       "biologie_appliquee_ecologie": "Biologie appliquée et écologie", "chimie": "Chimie"}
ost = [r for r in read("D_ost_specialisation_2017_22.csv") if r["pays"] == "FR" and r["discipline_ost"] in lab]
ost.sort(key=lambda r: float(r["indice_total"]))
write("fig_ost_france.csv", ["discipline", "indice"], [[lab[r["discipline_ost"]], r["indice_total"]] for r in ost],
      ["Dérivé de D_ost_specialisation_2017_22.csv : indice de spécialisation de la France (OST-Hcéres, Web of Science,",
       "comptage fractionnaire, 2017-2022). 1 = même poids que dans le monde. SHS exclues."])

# --- États-Unis : R&D fédérale par fonction (parts) -------------------------
fed = read("C_usa_rd_federal_fonction_1949_2025.csv")
rows = []
for r in fed:
    def part(*k):
        v = [float(r[x]) for x in k if r[x]]
        return f"{100 * sum(v) / float(r['total']):.1f}" if v and r["total"] else ""
    rows.append([r["annee"], part("defense_total"), part("health_total"), part("nasa_science", "nasa_transport"),
                 part("atomic_energy_science", "energy"), part("nsf")])
write("fig_usa_federal.csv", ["annee", "defense", "sante", "nasa", "energie", "nsf"], rows,
      ["Dérivé de C_usa_rd_federal_fonction_1949_2025.csv (OMB, tableau 9.8) : part (%) de chaque fonction",
       "dans les dépenses fédérales de R&D. Rupture 2017 (reclassement d'une partie de la R&D de défense)."])

# --- France : CIR et subvention du CNRS ---------------------------------------
cir = {int(r["annee"]): r for r in read("B_cir.csv")}
cnrs = {}
for r in read("B_organismes_budgets_effectifs.csv"):
    if r["organisme"] == "CNRS" and r["indicateur"] in ("scsp", "scsp_ae_lfi"):
        cnrs[int(r["annee"])] = r["valeur"]
rows = [[a, cir[a]["creance_meur"] if a in cir else "", cir[a]["depense_fiscale_meur"] if a in cir else "", cnrs.get(a, "")]
        for a in sorted(set(cir) | set(cnrs)) if a >= 2003]
write("fig_cir.csv", ["annee", "cir_creance", "cir_depense_fiscale", "cnrs_scsp"], rows,
      ["Dérivé de B_cir.csv et B_organismes_budgets_effectifs.csv (M EUR courants).",
       "cir_creance = créance déclarée (MESR, CNEPI) ; cir_depense_fiscale = dépense fiscale (PLF, prévision ou réalisation) ;",
       "cnrs_scsp = subvention pour charges de service public du CNRS (2023 : Cour des comptes ; 2024 : LFI, AE)."])

print("ok", file=sys.stderr)

"""Extraits pour les figures fortes du manuscrit 1 (figures/histoire/). Calculs simples seulement.

fig_h_indices.csv : productivité horaire, PIB par habitant et heures par travailleur, France, indice 1950 = 100,
à partir de data/fig_france_qualite.csv (rec = reconstruction, off = statistique officielle).
"""
import csv, io
from pathlib import Path
d = Path(__file__).resolve().parent.parent / "data"
rows = list(csv.DictReader(io.StringIO("".join(l for l in open(d / "fig_france_qualite.csv", encoding="utf-8") if not l.startswith("#")))))
base = {r["annee"]: r for r in rows}["1950"]
ref = {"yl": float(base["yl_off"]), "pib": float(base["pib_off"]), "h": float(base["h_off"])}
cols = [("yl_rec", "yl"), ("yl_off", "yl"), ("pib_rec", "pib"), ("pib_off", "pib"), ("h_off", "h")]
with open(d / "fig_h_indices.csv", "w", encoding="utf-8", newline="") as f:
    f.write("# Dérivé de fig_france_qualite.csv par scripts/derive_figures_histoire.py. France, indice 1950 = 100.\n"
            "# yl : productivité horaire (Bergeaud–Cette–Lecat v2.7) ; pib : PIB par habitant (Maddison 2023) ;\n"
            "# h : heures par travailleur (OWID, Penn World Table). Suffixes : rec = reconstruction, off = statistique officielle.\n")
    w = csv.writer(f, lineterminator="\n"); w.writerow(["annee"] + [c for c, _ in cols])
    for r in rows:
        if int(r["annee"]) < 1890: continue
        vals = [f"{100*float(r[c])/ref[k]:.1f}" if r[c] else "" for c, k in cols]
        if any(vals): w.writerow([r["annee"]] + vals)

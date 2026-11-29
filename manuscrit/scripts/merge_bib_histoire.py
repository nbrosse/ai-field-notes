"""Fusionne les bibliographies des deux articles dans histoire/references.bib.

Première occurrence d'une clé gardée (société de services, puis économie des sciences).
Les nouvelles références du manuscrit 1 vont dans histoire/bib/<chapitre>.bib,
chargés séparément par histoire.tex : vérifier qu'une clé n'existe pas déjà ici.
"""
import re, sys
from pathlib import Path
root = Path(__file__).resolve().parent.parent          # manuscrit/
art = root.parent / "articles"
sources = [art / "societe-de-services" / "references.bib", art / "economie-des-sciences" / "references.bib"]
seen, dup = set(), []
out = ["% Bibliographie du manuscrit 1, fusion des bibliographies des articles (scripts/merge_bib_histoire.py).\n"
       "% Ne pas modifier à la main : les nouvelles références vont dans histoire/bib/<chapitre>.bib.\n"]
for f in sources:
    text = f.read_text(encoding="utf-8")
    for m in re.finditer(r"@(\w+)\s*\{\s*([^,\s]+)\s*,.*?\n\}\s*$", text, re.S | re.M):
        key = m.group(2)
        if key in seen:
            dup.append(key); continue
        seen.add(key)
        out.append(m.group(0).strip() + "\n")
(root / "histoire" / "references.bib").write_text("\n".join(out), encoding="utf-8")
print(f"{len(seen)} entrées ; doublons ignorés : {', '.join(dup) or 'aucun'}", file=sys.stderr)

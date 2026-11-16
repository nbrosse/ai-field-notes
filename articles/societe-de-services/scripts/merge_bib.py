"""Fusionne notes/[A-E].bib dans references.bib (première occurrence d'une clé gardée)."""
import re, sys
from pathlib import Path
root = Path(__file__).resolve().parent.parent
seen, out, dup = set(), ["% Bibliographie de l'article, fusion de notes/[A-F].bib (scripts/merge_bib.py).\n"
    "% annotation = résumé et chiffres en français ; « NON VÉRIFIÉ » signale ce qui n'a pas pu être confirmé.\n"], []
for f in sorted((root / "notes").glob("[A-Z].bib")):
    text = f.read_text(encoding="utf-8")
    for m in re.finditer(r"@(\w+)\s*\{\s*([^,\s]+)\s*,.*?\n\}\s*$", text, re.S | re.M):
        key = m.group(2)
        if key in seen:
            dup.append(f"{key} ({f.name})"); continue
        seen.add(key)
        entry = "\n".join(l if l.lstrip().lower().startswith(("url", "doi")) else re.sub(r"(?<!\\)%", r"\\%", l)
                          for l in m.group(0).strip().splitlines())
        out.append(entry + "\n")
(root / "references.bib").write_text("\n".join(out), encoding="utf-8")
print(f"{len(seen)} entrées ; doublons ignorés : {', '.join(dup) or 'aucun'}", file=sys.stderr)

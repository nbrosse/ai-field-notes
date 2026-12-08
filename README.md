# AI Field Notes

Ce que l'IA change dans la société, à partir des données et d'un modèle simple.

Site : <https://nbrosse.github.io/ai-field-notes/>

## Ce qu'il y a ici

| Dossier | Contenu |
|---|---|
| `manuscrit/` | Les deux livres, en LaTeX : *Comment on en est arrivé là* (`histoire.tex`, `histoire/`) et *Un modèle simple du choc de l'IA* (`modele-ia.tex`, `modele/`). Les données sourcées (`data/`), les figures pgfplots (`figures/`), les scripts qui dérivent les figures et le modèle (`scripts/modele_ia.py`), et les plans de travail (`plan*.md`) |
| `site/` | Le site, en Quarto : pages des livres, notes de réflexion (`notes/`), modèle interactif (`modele/`). `modele/modele.js` est la traduction exacte de `scripts/modele_ia.py` en JavaScript |

## Compiler

Il faut TeX Live (LuaLaTeX, biber, latexmk), Python 3, Node 18 ou plus, et Quarto.

```bash
make manuscrits          # PDF de travail, avec les « À faire » -> manuscrit/build/
make modele              # relance le modèle : CSV et tableaux de manuscrit/data/
make test-modele         # le modèle du site redonne-t-il les chiffres du livre ?
make site                # PDF publics (sans les « À faire »), test, rendu -> site/_site/
make apercu              # aperçu du site en local
```

Après une modification du modèle Python, il faut reporter la même modification dans `site/modele/modele.js`, relancer `make modele`, puis `make test-modele`.

## Publication

À chaque push sur `main`, la GitHub Action `.github/workflows/site.yml` compile les PDF publics, vérifie que les sorties du modèle versionnées sont à jour et que le modèle JavaScript les reproduit, rend le site et le publie sur GitHub Pages.

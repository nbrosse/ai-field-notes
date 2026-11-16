# De la Renaissance à la société de services

Article éducatif (français, LaTeX) : comment la France et les pays riches sont devenus des économies de services, à partir des données. Il couvre :

- l'emploi agriculture / industrie / services depuis 1400 ;
- les métiers de bureau et les métiers manuels ;
- l'énergie et les matières, dont le débat énergie–croissance ;
- la question de la valeur créée.

Les comparaisons portent sur le Royaume-Uni, l'Allemagne, l'Italie, les États-Unis, le Japon, la Corée, la Chine et l'Inde. L'article est écrit pour un lecteur venu du ML ; les équations sont dans des encadrés que l'on peut sauter.

## Compiler

Il faut TeX Live avec LuaLaTeX, biber et latexmk.

```bash
cd articles/societe-de-services
latexmk                                   # -> build/main.pdf
```

## Organisation

| Chemin | Contenu |
|---|---|
| `main.tex`, `preambule.tex` | Document et préambule (dérivé de celui du cours, dans le repo eco-lab) |
| `sections/` | Une section par fichier, plus l'annexe sur les sources |
| `figures/` | Figures pgfplots, qui lisent directement les CSV |
| `data/[A-D]_*.csv` | Données sourcées. L'en-tête `#` de chaque fichier donne la source, l'URL, la date de consultation, les unités et les ruptures. A : emploi sectoriel ; B : professions ; C : énergie et matières ; D : valeur, productivité, échanges |
| `data/fig_*.csv` | Extraits pour les figures, produits par `scripts/derive_figures.py` (filtrage et pivot seulement) |
| `notes/*.md`, `notes/*.bib` | Notes de recherche (faits stylisés, désaccords, points non vérifiés) et bibliographies par thème |
| `references.bib` | Fusion des `notes/*.bib`, produite par `scripts/merge_bib.py` |

Après modification d'une donnée ou d'une bibliographie :

```bash
python3 -I scripts/derive_figures.py && python3 -I scripts/merge_bib.py && latexmk
```

Les données de ce dossier sont versionnées, par exception à la règle du `.gitignore` racine : ce sont de petits extraits sourcés, nécessaires à la compilation.

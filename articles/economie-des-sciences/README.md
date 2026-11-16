# De l'Académie au laboratoire mondial

Article éducatif (français, LaTeX) : comment s'est formée la structure sociale et économique actuelle des sciences, de la Renaissance à aujourd'hui, à partir des données. Il distingue toujours deux niveaux : la **science académique** et la **R&D totale** (au sens du manuel de Frascati). Il couvre :

- les institutions (académies, grandes écoles, universités, organismes, laboratoires industriels) ;
- l'argent (DIRD, financement et exécution, crédit d'impôt recherche) et l'emploi scientifique ;
- la production (publications, brevets) et la reconnaissance (prix) ;
- les économies propres à chaque discipline : mathématiques, physique, chimie, biomédical, informatique et IA ;
- les modèles économiques de la science (bien public, règle de priorité, tournois, avantage cumulatif, production d'idées), confrontés aux données.

Les comparaisons portent sur le Royaume-Uni, l'Allemagne, l'Italie, les États-Unis, le Japon, la Corée, la Chine, l'Inde et l'URSS/Russie, ainsi que sur le monde. L'article est écrit pour un lecteur venu du ML ; les équations sont dans des encadrés que l'on peut sauter.

## Compiler

Il faut TeX Live avec LuaLaTeX, biber et latexmk.

```bash
cd articles/economie-des-sciences
latexmk                                   # -> build/main.pdf
```

## Organisation

| Chemin | Contenu |
|---|---|
| `main.tex`, `preambule.tex` | Document et préambule (dérivé de celui de l'article sur les services) |
| `sections/` | Une section par fichier, plus l'annexe sur les sources |
| `figures/` | Figures pgfplots, qui lisent directement les CSV |
| `data/[A-E]_*.csv` | Données sourcées. L'en-tête `#` de chaque fichier donne la source, l'URL, la date de consultation, les unités et les ruptures. A : mesure et séries longues ; B : France, institutions et budgets ; C : comparaisons internationales ; D : disciplines ; E : économie de la science |
| `data/fig_*.csv` | Extraits pour les figures, produits par `scripts/derive_figures.py` (filtrage et pivot seulement) |
| `notes/*.md`, `notes/*.bib` | Notes de recherche (faits stylisés, désaccords, points non vérifiés) et bibliographies par thème : A à E comme les données, F vérification des faits (sources primaires), G échelon européen, H Japon et Allemagne, I compléments |
| `references.bib` | Fusion des `notes/*.bib`, produite par `scripts/merge_bib.py` |

Après modification d'une donnée ou d'une bibliographie :

```bash
python3 -I scripts/derive_figures.py && python3 -I scripts/merge_bib.py && latexmk
```

Les données de ce dossier sont versionnées, par exception à la règle du `.gitignore` racine : ce sont de petits extraits sourcés, nécessaires à la compilation.

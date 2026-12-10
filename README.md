# AI Field Notes

What AI changes in society, starting from data and a simple model.

Website: <https://nbrosse.github.io/ai-field-notes/>

## Contents

| Folder | What it holds |
|---|---|
| `manuscripts/fr/` | The two books in French: *Qui profite du progrès ?* (`histoire.tex`, `histoire/`) and *Qui profitera de l'IA ?* (`modele-ia.tex`, `modele/`). The French text is the original. |
| `manuscripts/en/` | The English editions, translated chapter by chapter with the same structure and labels: *Who Benefits from Progress?* (`history.tex`, `history/`) and *Who Will Benefit from AI?* (`ai-model.tex`, `model/`). |
| `manuscripts/common/` | What both languages share: preamble, language switch (`lang.tex`, `\fren{French}{English}`), editorial macros, figures (pgfplots, labels in both languages) and bibliographies. |
| `manuscripts/data/` | Sourced data (CSV, provenance in each file's header), derived figure data, model outputs, and the model tables in both languages (`tables/fr/`, `tables/en/`). |
| `manuscripts/scripts/` | `derive_figure_data.py` (figure data from the sources) and `ai_model.py` (the model of the second book). |
| `site/` | The website, in English (Quarto): home page, About page, one page per book with links to the PDFs in both languages and the main figures of the books, and short notes (`notes/`). |
| `manuscripts/web/` | `figure.tex` compiles one figure of the books alone, in English, and `scale_svg.py` sizes the SVG for the website (`make figures-web`). |

## Build

Requires TeX Live (LuaLaTeX, biber, latexmk), pdftocairo (poppler), Python 3 and Quarto.

```bash
make data         # rerun the scripts: figure data, model outputs and tables -> manuscripts/data/
make pdf          # the four working PDFs, with the to-do notes -> manuscripts/build/
make pdf-public   # the four PDFs of the website, without the to-do notes -> site/pdf/
make figures-web  # the book figures shown on the website, in SVG -> site/figures/
make site         # public PDFs and figures, then render the website -> site/_site/
make preview      # live preview of the website
make clean
```

When a French chapter changes, the English chapter with the same number must be updated too. When a script changes, run `make data` and commit the regenerated files: the CI checks that they are up to date.

## Publication

On every push to `main`, the GitHub Action `.github/workflows/site.yml` compiles the public PDFs, checks that the versioned data and tables match the scripts, renders the website and publishes it on GitHub Pages.

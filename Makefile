# AI Field Notes: two books in French and English (LaTeX) and the website (Quarto).
#
#   make pdf          the four working PDFs, with the to-do notes (manuscripts/build/)
#   make pdf-public   the four PDFs of the website, without the to-do notes (site/pdf/)
#   make data         rerun the scripts: derived CSVs, model outputs and tables (manuscripts/data/)
#   make site         public PDFs, then render the website (site/_site/)
#   make preview      live preview of the website
#   make clean        remove every build output

# Main files, relative to manuscripts/: first book, then second book, per edition.
FR_BOOKS := fr/histoire fr/modele-ia
EN_BOOKS := en/history en/ai-model
# Name of each PDF on the website.
PUBLIC_NAMES := fr/histoire:history-fr fr/modele-ia:ai-model-fr en/history:history-en en/ai-model:ai-model-en

LATEXMK = latexmk -lualatex -interaction=nonstopmode -halt-on-error

# Cross-book references (xr-hyper) read the other book's .aux in the same output folder
# (\auxdir, see common/preamble.tex). Hence three passes per edition: first book, second book
# (which reads the complete .aux of the first), first book again, forced with -g because latexmk
# does not see that the other book's .aux appeared or changed.
#   $(call compile_edition,<output folder>,<TeX code before the document>,<book 1>,<book 2>)
compile_edition = cd manuscripts && \
	$(LATEXMK) -outdir=$(1) -usepretex='$(2)\def\auxdir{$(1)}' $(3).tex && \
	$(LATEXMK) -outdir=$(1) -usepretex='$(2)\def\auxdir{$(1)}' $(4).tex && \
	$(LATEXMK) -g -outdir=$(1) -usepretex='$(2)\def\auxdir{$(1)}' $(3).tex

# \include writes one .aux per chapter, in the output folder mirrored on the source tree.
chapter_dirs = $(addprefix manuscripts/$(1)/,fr/histoire fr/modele en/history en/model)

pdf:
	mkdir -p $(call chapter_dirs,build)
	$(call compile_edition,build,,$(word 1,$(FR_BOOKS)),$(word 2,$(FR_BOOKS)))
	$(call compile_edition,build,,$(word 1,$(EN_BOOKS)),$(word 2,$(EN_BOOKS)))

pdf-public:
	mkdir -p site/pdf $(call chapter_dirs,build/public)
	$(call compile_edition,build/public,\def\publicversion{},$(word 1,$(FR_BOOKS)),$(word 2,$(FR_BOOKS)))
	$(call compile_edition,build/public,\def\publicversion{},$(word 1,$(EN_BOOKS)),$(word 2,$(EN_BOOKS)))
	$(foreach p,$(PUBLIC_NAMES),cp manuscripts/build/public/$(notdir $(word 1,$(subst :, ,$(p)))).pdf site/pdf/$(word 2,$(subst :, ,$(p))).pdf &&) true

data:
	cd manuscripts && python3 -I scripts/derive_figures.py
	cd manuscripts && python3 -I scripts/derive_history_figures.py
	cd manuscripts && python3 -I scripts/derive_employment_figure.py
	cd manuscripts && python3 -I scripts/ai_model.py

site: pdf-public
	quarto render site

preview:
	quarto preview site

clean:
	rm -rf manuscripts/build site/_site site/pdf site/data

.PHONY: pdf pdf-public data site preview clean

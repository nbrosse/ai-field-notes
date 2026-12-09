# AI Field Notes : les deux manuscrits (LaTeX) et le site (Quarto).
#
#   make manuscrits          les deux PDF de travail, avec les « À faire » (manuscrit/build/)
#   make manuscrits-publics  les deux PDF du site, sans les « À faire » (site/pdf/)
#   make modele              relance le modèle : CSV et tableaux de manuscrit/data/
#   make test-modele         vérifie que le modèle du site (JS) redonne les chiffres du livre
#   make site                PDF publics, test, puis rendu du site (site/_site/)
#   make apercu              aperçu du site en local, rechargé à chaque modification
#   make digest              digests texte du dépôt (gitingest) dans build/digest/

MANUSCRITS := histoire modele-ia

build:
	mkdir -p build

# Les renvois d'un livre à l'autre (xr-hyper) lisent le .aux de l'autre livre, dans le même
# dossier de sortie (\dossieraux, voir les préambules). D'où trois passes : histoire, puis
# modele-ia (qui lit le .aux complet d'histoire), puis histoire encore, forcée par -g : latexmk
# ne voit pas que le .aux de l'autre livre est apparu ou a changé.
#   $(call compiler,<dossier de sortie>,<code TeX avant le document>)
compiler = cd manuscrit && \
	latexmk -lualatex -outdir=$(1) -usepretex='$(2)\def\dossieraux{$(1)}' histoire.tex && \
	latexmk -lualatex -outdir=$(1) -usepretex='$(2)\def\dossieraux{$(1)}' modele-ia.tex && \
	latexmk -g -lualatex -outdir=$(1) -usepretex='$(2)\def\dossieraux{$(1)}' histoire.tex

manuscrits:
	mkdir -p $(addprefix manuscrit/build/,histoire modele)
	$(call compiler,build,)

# Même compilation, avec \def\versionpublique{} avant le document (voir manuscrit/editorial.tex).
manuscrits-publics:
	mkdir -p site/pdf $(addprefix manuscrit/build/public/,histoire modele)
	$(call compiler,build/public,\def\versionpublique{})
	cp $(foreach m,$(MANUSCRITS),manuscrit/build/public/$(m).pdf) site/pdf/

modele:
	cd manuscrit && python3 -I scripts/modele_ia.py

test-modele:
	node site/modele/test_modele.mjs

site: manuscrits-publics test-modele
	quarto render site

apercu:
	quarto preview site

# Digests gitingest (texte seul : .md, .qmd, .tex, .py, .js) dans build/digest/.
# Les CSV, .bib et dossiers build/ sont exclus. On copie d'abord les sources
# dans un dossier temporaire, car les filtres -e de gitingest ne sont pas fiables.
DIGEST := build/digest
STAGE  := $(DIGEST)/.stage
RSYNC_TEXTE := rsync -a --prune-empty-dirs --exclude='build/' --exclude='_site/' --exclude='.quarto/' \
  --exclude='__pycache__/' --include='*/' --include='*.md' --include='*.qmd' --include='*.tex' \
  --include='*.py' --include='*.js' --include='*.mjs' --include='latexmkrc' --exclude='*'
INGEST := uvx gitingest

digest: | build
	rm -rf $(STAGE) && mkdir -p $(STAGE)/tout
	$(RSYNC_TEXTE) README.md manuscrit site $(STAGE)/tout/
	$(INGEST) $(STAGE)/tout -o $(DIGEST)/tout.txt
	$(INGEST) $(STAGE)/tout/manuscrit -o $(DIGEST)/manuscrit.txt
	$(INGEST) $(STAGE)/tout/site -o $(DIGEST)/site.txt
	rm -rf $(STAGE)
	@wc -c $(DIGEST)/*.txt

clean:
	rm -rf build site/_site site/pdf

.PHONY: clean digest manuscrits manuscrits-publics modele test-modele site apercu

# Génère build/notes.pdf à partir des notes, avec pandoc et LuaLaTeX.
NOTES := $(sort $(wildcard notes/[0-9][0-9]-*.md))

build/notes.pdf: $(NOTES) | build
	pandoc $(NOTES) -o $@ \
	  --pdf-engine=lualatex \
	  --metadata title="AI Field Notes" \
	  --metadata subtitle="Ce que l'IA change dans la société, avec la science, et les mathématiques en particulier" \
	  -V lang=fr -V geometry:margin=2.5cm -V fontsize=11pt -V colorlinks=true \
	  --toc --toc-depth=1

build:
	mkdir -p build

# Digests gitingest (texte seul : .md, .tex, .py) dans build/digest/.
# Les CSV, .bib et dossiers build/ sont exclus. On copie d'abord les sources
# dans un dossier temporaire, car les filtres -e de gitingest ne sont pas fiables.
DIGEST := build/digest
STAGE  := $(DIGEST)/.stage
RSYNC_TEXTE := rsync -a --prune-empty-dirs --exclude='build/' --exclude='__pycache__/' \
  --include='*/' --include='*.md' --include='*.tex' --include='*.py' --include='latexmkrc' --exclude='*'
INGEST := uvx gitingest

digest: | build
	rm -rf $(STAGE) && mkdir -p $(STAGE)/tout
	$(RSYNC_TEXTE) README.md manuscrit articles notes $(STAGE)/tout/
	$(INGEST) $(STAGE)/tout -o $(DIGEST)/tout.txt
	$(INGEST) $(STAGE)/tout/manuscrit -o $(DIGEST)/manuscrit.txt
	$(INGEST) $(STAGE)/tout/notes -o $(DIGEST)/notes.txt
	mkdir -p $(STAGE)/manuscrit-notes && cp -r $(STAGE)/tout/manuscrit $(STAGE)/tout/notes $(STAGE)/manuscrit-notes/
	$(INGEST) $(STAGE)/manuscrit-notes -o $(DIGEST)/manuscrit-notes.txt
	for a in $(STAGE)/tout/articles/*/; do \
	  $(INGEST) $$a -o $(DIGEST)/article-$$(basename $$a).txt; done
	rm -rf $(STAGE)
	@wc -c $(DIGEST)/*.txt

# Les deux manuscrits (PDF dans manuscrit/build/).
manuscrits:
	cd manuscrit && latexmk -lualatex -outdir=build histoire.tex modele-ia.tex

clean:
	rm -rf build

.PHONY: clean digest manuscrits

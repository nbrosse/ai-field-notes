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

clean:
	rm -rf build

.PHONY: clean

# Compilation : latexmk (depuis ce dossier). PDF dans build/main.pdf.
$pdf_mode = 4;            # lualatex
$out_dir = 'build';
system("mkdir -p build/sections");
$bibtex_use = 2;          # biber, et nettoyage des .bbl
@default_files = ('main.tex');
$lualatex = 'lualatex -interaction=nonstopmode -file-line-error -synctex=1 %O %S';

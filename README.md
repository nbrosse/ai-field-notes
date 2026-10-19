# AI Field Notes

A working notebook on the impact of AI on society, with science as the main case study. The scope is deliberately open: any topic fits, as long as the question is what AI changes. Some notes will become blog posts on [nbrosse.github.io](https://nbrosse.github.io).

The existing material is in French; new writing will be in English.

## Current material

- [Working plan](PLAN-REFLEXION.md) (French): how AI changes the conditions under which a result becomes scientific knowledge — production, guarantees, understanding, consolidation and institutions. Its claims are hypotheses to examine; the shift of scarcity towards attention is one of them, not the thesis.
- [Quarto essay](essai/index.qmd) (French): structure of six chapters, not yet written. The chapters are explicitly marked as outlines.
- Earlier notes `01-` to `09-` and `ideas/` (French): kept as background material. Their editorial choices and unverified claims do not govern new writing. The neighbouring folder `cartographie-mathematiques` remains a possible resource on how knowledge is organised.

## Rendering the essay

Sources: `essai/*.qmd`. Bibliography: `essai/references.bib`. The configuration uses the [Quarto book structure](https://quarto.org/docs/books/book-structure.html).

From the repository root:

```sh
quarto render essai --to html
quarto render essai --to pdf
quarto render essai --to all
quarto preview essai --to html
```

Output goes to `essai/_book/` and is not versioned. The PDF uses LuaLaTeX and needs a suitable TeX installation; automatic TeX package installation is disabled in the project configuration. Both outputs were checked with Quarto 1.10.18.

If the usual caches are not writable, set them explicitly:

```sh
mkdir -p /tmp/ai-field-notes-tex-cache
XDG_CACHE_HOME=/tmp/ai-field-notes-quarto-cache TEXMFVAR=/tmp/ai-field-notes-tex-cache TEXMFCACHE=/tmp/ai-field-notes-tex-cache quarto render essai --to all
```

## Method

Writing and synthesis stay in my hands. AI agents help document a question, build objections and check attributions. Their agreement is not validation: the sources consulted and their limits must remain visible.

Bibliographic sources have been examined to different degrees. Reading notes distinguish full-text passages consulted from summaries. Sources from earlier notes are not carried over automatically.

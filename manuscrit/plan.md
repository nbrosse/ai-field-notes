# Plan du projet

*Depuis le 2026-11-29, le projet est fait de deux manuscrits indépendants. Ce fichier ne sert plus que d'index : le contenu de l'ancien plan en trois parties a été réparti entre les deux plans ci-dessous, sans rien perdre.*

| Manuscrit | Plan | Texte | Ce qu'il fait |
|---|---|---|---|
| **1. Qui profite du progrès ?** *Énergie, travail et revenus en France, 1780–2025* | `plan-histoire.md` | `histoire.tex`, `histoire/` | Le chemin qui mène à la société d'aujourd'hui, lu avec la grille des grandes variables. Style magazine (*La Recherche*), robuste et illustré |
| **2. Qui profitera de l'IA ?** *Un modèle simple de l'économie française, 2025–2050* | `plan-modele-ia.md` | `modele-ia.tex` | Ce que l'IA fait à cette société : deux secteurs, cinq mécanismes, des scénarios, et ce que peut faire l'État |

Correspondance avec l'ancien plan :

| Ancienne section de `plan.md` | Où elle est maintenant |
|---|---|
| Le cadrage, la grille de lecture, les notations, les graphiques | `plan-histoire.md` (la grille a désormais un socle physique : l'énergie et la population) |
| Comment le sait-on ? Lire l'histoire avec cette grille ; ce que montrent les graphiques | `plan-histoire.md` |
| Introduction, partie I (chapitres 0 à 7) | `plan-histoire.md`, « Les chapitres » (le chapitre 7 devient la conclusion) |
| Partie II, « Un modèle simple pour anticiper le choc » et suivantes | `plan-modele-ia.md` |
| Partie III, « Que peut faire l'État ? » | `plan-modele-ia.md`, « Des futurs possibles » |

Titres et renvois (décision du 2026-12-09) : les deux titres se répondent, au passé puis au futur. Ils sont définis une seule fois, dans `editorial.tex` (`\titreun`, `\titredeux`, `\livreun`, `\livredeux`). Les renvois d'un livre à l'autre utilisent `\voirun` ou `\voirdeux` dans une phrase, et `\chapun` ou `\chapdeux` entre parenthèses. Les numéros de chapitre sont lus dans le `.aux` de l'autre livre (`xr-hyper`), dans le même dossier de sortie (`\dossieraux` : `build`, ou `build/public` pour les PDF du site) : `make manuscrits` et `make manuscrits-publics` compilent le premier livre, le second, puis le premier encore une fois. Le livre 2 rassemble les renvois de paramètres dans un tableau, « Ce que l'histoire apprend aux paramètres » (chapitre « Le point de départ »). Le site reprend ces titres (pages des livres, menu, accueil) depuis le 2026-12-09.

Autres documents :
- `plan-societe-et-fractures.md` : une autre version du plan, plus narrative, centrée sur les générations. Sa partie I nourrit le manuscrit 1, ses parties II et III le manuscrit 2.
- `modele-ia-sources.md`, `modele-ia-sources-energie-capital.md` : les sources des paramètres du modèle.
- `propositions-scenarios.md` : propositions de scénarios pour la suite du manuscrit 2 (8 décembre 2026).

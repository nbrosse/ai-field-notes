# Manuscrit 1 — Qui profite du progrès ?

*Titre depuis le 2026-12-09 (avant : « Comment on en est arrivé là »). Sous-titre : Énergie, travail et revenus en France, 1780–2025.*

*Plan de travail. Décisions du 2026-11-29 : le projet devient deux manuscrits indépendants (voir l'index `plan.md`). Celui-ci raconte le chemin qui mène à la société d'aujourd'hui ; le second (`plan-modele-ia.md`) présente le modèle simple du choc de l'IA. Ossature LaTeX : `histoire.tex` et `histoire/`.*

## Restructuration du 2026-12-09

- La grille complète (12 panneaux) passe du chapitre 1 à la **conclusion** (« Cinq siècles en une figure ») : en ouverture, elle arrivait brute, avant que le lecteur sache ce que dit chaque courbe. Le chapitre 1 gardait le schéma des trois regards, la frise, les égalités comptables, les quatre questions et la convention des traits ; il a été dissous le même jour (voir plus bas).
- La conclusion gagne un **tableau de synthèse** : les cinq périodes en lignes, les quatre questions en colonnes, et une ligne « L'IA, demain ? ».
- « Comment le sait-on ? » devient l'**annexe A** (`histoire/annexe-mesure.tex`, label `ch:mesure` inchangé). L'introduction en garde l'essentiel en deux phrases.
- Deux figures secondaires montrent des panneaux de la grille qui ne l'étaient nulle part : la part des salaires (`fig-h-part-salaires`, chapitre Trente Glorieuses) et la dépense publique (`fig-h-depense-publique`, chapitre Services). La part des 10 % est déjà dans `fig-h-capital`.
- L'introduction présente elle-même, brièvement, les cinq périodes, la grille et les quatre questions, et renvoie à l'annexe B pour le détail (le chapitre 1 a été dissous, voir ci-dessous).
- Trois angles morts comblés, chiffres vérifiés en ligne : les femmes entrent dans le salariat (chapitre Services), l'allongement des études (Trente Glorieuses, section État-providence), les deux mondialisations et le choc chinois (Services, « pas une société dématérialisée »). Le ratio $J/N$ (41 % en 1973, 44 % en 2025) combine deux sources de population (Maddison, INSEE) : à raccorder sur les séries longues INSEE.

- **Le chapitre « Comment lire ce livre : la grille » est dissous** (même jour) : ses outils servaient peu dans la suite. L'introduction reprend les cinq périodes comme régimes énergétiques (avec la frise), la liste des variables, les quatre questions et la convention des traits. Les égalités vont là où elles servent : le salaire au chapitre Charbon, le revenu par habitant aux Trente Glorieuses, la part du capital aux Services ; les « quatre mots de base » (PIB, valeur ajoutée, revenu national, PPA) au chapitre Paysans. Les trois regards, leur schéma et les deux identités forment l'**annexe B, « La grille et ses notations »** (`histoire/annexe-grille.tex`), fusionnée avec les notations.

## État au 2026-11-29 (historique)

*État antérieur à la restructuration du 2026-12-09 : le nombre de pages et l'ordre des chapitres ont changé depuis.*

**Première version complète rédigée** (branche `manuscrit-histoire`), PDF : `build/histoire.pdf` (52 pages ; `make manuscrits`).
- Tous les chapitres sont écrits selon le gabarit du chapitre pilote (`histoire/06-trente-glorieuses.tex`) : chapeau, accroche, encadrés, une figure forte (`figures/histoire/`), les quatre questions, Pour aller plus loin.
- Chapitres de période : de 10 000 à 13 500 signes environ.
- Chiffres : CSV de `data/`, ou vérifiés en ligne (DOI sur OpenAlex). Aucun *(à vérifier)* dans le texte.
- Bibliographie : `histoire/references.bib` (reprise des anciens articles, historique Git) et les ajouts par chapitre dans `histoire/bib/`.
- Une relecture indépendante a été faite et ses corrections appliquées (cohérence des chiffres entre chapitres, redites, définitions de base).

Points encore fragiles, à revoir à la prochaine passe :
- quelques faits viennent de sources secondaires : les luddites et la Standard Oil (via Wikipedia), et le turnover de Ford, 370 % (texte intégral de Raff et Summers non lu) ;
- `dgrst1979structures` (effort de recherche français 1958–1967) : éditeur et date non vérifiés ;
- le chapitre sur le savoir n'a qu'une figure américaine ;
- les définitions de K/Y sont encore répétées entre les chapitres 3 et 5.

## Le propos

À chaque grande transformation, une technique a rendu bon marché un type de travail, ou levé une limite physique. L'histoire montre ce qui arrive alors aux emplois, aux revenus et à la consommation. La société d'aujourd'hui en est le produit : elle est **récente**, **rare**, et repose sur **des conditions précises**. L'IA, qui rend bon marché le travail intellectuel, est la question d'arrière-plan : on la pose en ouverture, on y revient en conclusion, mais le manuscrit tient seul.

## La ligne éditoriale

Un texte **robuste, bien illustré et pédagogique**, dans l'esprit d'un magazine comme *La Recherche* : de la vulgarisation de haut niveau, pour un lecteur cultivé non spécialiste, avec une rigueur de chercheur.

**La forme**
- **Un chapeau par chapitre** : trois ou quatre lignes qui donnent la thèse avant le détail.
- **Une accroche concrète, puis le mouvement d'ensemble** : une scène ou un personnage (les tisserands à bras, le salaire à 5 dollars de Ford), puis les chiffres.
- **Des intertitres qui affirment** : « Le charbon lève la limite de la terre », plutôt que « L'énergie ».
- **Des encadrés** pour ce qui casserait le fil :
  - *Comment le sait-on ?* : la mesure et ses incertitudes ;
  - *Repères* : les définitions (part des salaires, capital / revenu…) ;
  - *Le débat* : quand les chercheurs ne sont pas d'accord.
- Les chercheurs sont cités par leur nom, sobrement (Allen, Piketty, Bergeaud–Cette–Lecat).
- Une courte bibliographie **« Pour aller plus loin »** à la fin de chaque chapitre, plutôt que des notes de bas de page.

**Les figures**
- **La grille complète (12 panneaux) apparaît une seule fois**, en conclusion : c'est la synthèse, que le lecteur relit en reconnaissant chaque panneau.
- **Une figure forte par chapitre** (parfois une seconde, plus petite), extraite de la grille et agrandie : un titre qui énonce le message, l'essentiel annoté sur la courbe, la source en pied.
- Quelques infographies : une frise des cinq périodes, le schéma des trois regards sur le PIB.

**La précision**
- Chaque chiffre a une source et un ordre de grandeur honnête : « environ 63 % », pas « 63,2 % », quand la reconstruction ne permet pas mieux.
- On distingue ce qu'on sait, ce qu'on estime et ce qui fait débat (voir « Comment le sait-on ? » ci-dessous).
- **Aucun *(à vérifier)* ne reste dans le texte final.**

**Le ton** : des phrases courtes, des mots simples, chaque terme technique défini à sa première apparition. La thèse est assumée, l'incertitude est dite.

*Longueur : à fixer, par exemple de 8 000 à 15 000 signes par chapitre, comme un article de magazine.*

## Le sommaire

1. **Introduction** : une société récente, rare, qui repose sur des conditions précises ; puis comment lire le livre : les cinq périodes et la frise, la grille, les quatre questions, la convention des traits.
2. **Une société de paysans (avant 1780)** — *figure forte : l'emploi par secteur, 1400–2025, fil rouge du livre.*
3. **Le charbon et les machines (1780–1914)** — *figure forte : l'énergie par habitant.*
4. **Les chocs (1914–1945)** — *figure forte : le capital rapporté au revenu, la courbe en U.*
5. **Les Trente Glorieuses (1945–1973)** — *figure forte : la productivité et les heures ; seconde figure : la part des salaires.* **Chapitre pilote** pour caler le style.
6. **La société de services (depuis 1973)** — *figure forte : les prix relatifs des services et des biens ; seconde figure : la dépense publique depuis 1870.*
7. **Le savoir devient une industrie** — un chapitre court, à travers les périodes : il fonde le cinquième pilier.
8. **Conclusion : sur quoi repose la société d'aujourd'hui** — la grille complète, les cinq piliers, le tableau des quatre questions, les leçons, et l'ouverture vers l'IA.
9. **Annexes** : A. Comment le sait-on ? Les chiffres et leur incertitude ; B. la grille et ses notations ; C. les sources des séries.

Les chapitres 2 à 6 suivent les cinq périodes de la grille, et chacun se lit avec les panneaux de la même figure (voir « Ce que montrent les graphiques, période par période »).

## La grille de lecture : les grandes variables économiques

On lit l'histoire à travers quelques grandes variables économiques. Elles reposent sur **un socle physique** — l'énergie et la population — et s'organisent autour d'une idée simple : ce qu'une société produit peut se regarder de trois façons. On regarde comment c'est produit, qui reçoit le revenu, et à quoi il sert. Ce sont les trois manières de calculer le PIB.

| | |
|---|---|
| **Le socle physique** | **L'énergie et les ressources** : ce qui limite physiquement la production. **La population** : combien on est, quel âge on a |
| **Les trois regards sur le PIB** | La production (L, K, A), le revenu (w, r, inégalités), la dépense (C, I, G, X − M) |
| **Les prix relatifs** | Ils font bouger la consommation et l'emploi |

### 0. Le socle physique : l'énergie et la population

- **L'énergie (E)** n'est pas toujours dans les manuels de macroéconomie, mais **c'est elle qui découpe l'histoire** : les cinq périodes sont d'abord des régimes énergétiques.
  - Avant 1780, la limite est physique : toute l'énergie vient des surfaces (nourriture, bois, animaux de trait). Produire plus exige plus de terre.
  - De 1780 à 1914, le charbon lève cette limite : la rupture fossile.
  - De 1945 à 1973, le pétrole bon marché fait presque doubler l'énergie par habitant.
  - Depuis 1973, l'énergie par habitant plafonne, et la croissance ralentit. La société de services n'est pas dématérialisée : elle dépend toujours de l'énergie et d'objets produits ailleurs.
- **La population (N)** : le nombre d'habitants, leur âge, leur niveau d'éducation. Avant 1780, elle absorbe les gains de production (le piège de Malthus).

### 1. La production : avec quoi produit-on ?

| Variable | Ce que c'est |
|---|---|
| **Travail** | Le nombre de personnes qui travaillent et leurs heures |
| **Capital** | Les machines, bâtiments, infrastructures, ordinateurs |
| **Ressources naturelles** | La terre, l'énergie, les matières premières |
| **Technologie** | Ce qui permet de produire plus avec les mêmes moyens. On la mesure indirectement, par la productivité |

Le résultat est **la production par habitant** (le PIB par habitant), qui est la mesure de la richesse d'une société.

### 2. Le revenu : qui reçoit ce qui est produit ?

| Variable | Ce que c'est |
|---|---|
| **Salaires** | Ce qui revient au travail |
| **Profits et rentes** | Ce qui revient au capital et à la terre |
| **Inégalités** | La répartition entre les personnes |
| **Impôts et transferts** | Ce que l'État prélève et redistribue |

### 3. La dépense : à quoi sert ce qui est produit ?

| Variable | Ce que c'est |
|---|---|
| **Consommation** | Ce que les ménages achètent : nourriture, objets, services |
| **Investissement** | Ce qui sert à produire plus tard : du nouveau capital |
| **Dépense publique** | L'éducation, la santé, la défense, les retraites |
| **Échanges extérieurs** | Ce qu'on exporte et ce qu'on importe |


### Les prix relatifs

Ce que coûtent les choses les unes par rapport aux autres, par exemple les services par rapport aux objets. Ce sont eux qui font bouger la consommation et l'emploi.

### Les quatre questions

Chaque transformation se lit avec les mêmes questions :

1. **Quelle limite physique tient, et laquelle se lève ?**
2. **Quel travail devient bon marché ?**
3. **Qui perd, et qui gagne ?**
4. **Combien de temps prend l'ajustement ?**

### Les notations

On note les variables par les lettres habituelles des manuels de macroéconomie.

| Variable | Lettre | Remarque |
|---|---|---|
| Production (PIB) | **Y** | |
| Population | **N** | Y/N = PIB par habitant |
| Travail | **L** | Personnes en emploi, ou heures |
| Capital | **K** | K/Y = capital en années de production |
| Énergie | **E** | Pas toujours dans les manuels, mais utile ici |
| Productivité | **Y/L** | Production par heure travaillée |
| Technologie | **A** | Ce qui reste une fois comptés le travail et le capital |
| Salaire | **w** | wL = masse salariale ; wL/Y = part des salaires |
| Rendement du capital | **r** | rK = profits et rentes |
| Consommation | **C** | |
| Investissement | **I** | |
| Dépense publique | **G** | |
| Exportations, importations | **X, M** | |
| Prix | **P** | |

Deux égalités relient ces variables. Ce sont des identités comptables, pas des modèles :

- **Y = C + I + G + X − M** : ce qui est produit est consommé, investi, dépensé par l'État ou échangé avec l'étranger.
- **Y = wL + rK** : ce qui est produit est payé soit au travail, soit au capital.

Trois égalités en découlent. Elles relient entre eux les panneaux de la figure.

- **Y/N = Y/L × L/J × J/N**, où J est le nombre de personnes en emploi. Le revenu par habitant est égal à la productivité horaire, multipliée par les heures par travailleur, puis par la part de la population qui travaille. En France, de 1950 à 2019, la productivité est multipliée par 8,4 et les heures par 0,64. Le PIB par habitant, lui, n'est multiplié que par 4,7. Une partie des gains a donc été prise en temps libre : des heures plus courtes, des études plus longues, la retraite. *(ordres de grandeur : les sources et les bases de prix diffèrent)*
- **w = (wL/Y) × Y/L** : le salaire horaire est égal à la part des salaires multipliée par la productivité. Les salaires ne suivent la productivité que si la part des salaires reste stable. C'est la pause d'Engels écrite en une ligne.
- **rK/Y = r × K/Y** : la part du capital est égale au rendement multiplié par le capital rapporté au revenu. En France, le capital passe de 3,4 années de revenu en 1973 à 6,1 en 2019, alors que la part du capital bouge peu, entre un tiers et deux cinquièmes. Le rendement moyen a donc baissé. La hausse du capital vient surtout des prix des actifs (l'immobilier, la bourse), et pas de nouvelles machines. *(à vérifier : les périmètres ne coïncident pas exactement)*

Deux précautions de notation :

- **Le capital n'est pas le même dans tous les panneaux.** Le panneau K/Y (WID) rapporte le patrimoine national, aux prix de marché, au **revenu national**. Ce n'est ni le capital productif des manuels, ni un rapport au PIB.
- **La part des salaires n'est pas exactement wL/Y.** Le graphique la mesure hors revenu des indépendants. Selon la définition, elle vaut 57, 66 ou 69 % en 1973.

Pour le manuscrit 2 (le modèle de l'IA), enfin, il faut distinguer **le volume et la valeur**. Si l'IA rend un service dix fois moins cher, on peut en consommer beaucoup plus sans que le PIB nominal augmente d'autant. Les gains apparaissent alors dans les prix relatifs, et peu dans les dépenses. De même, une IA qui automatise 30 % des tâches d'un métier ne supprime pas nécessairement 30 % des emplois de ce métier.

### Les graphiques

Pour la partie I : une figure en grille, un petit graphique par variable, sur la plus longue période possible, avec les cinq périodes de la grille en fond et la France au premier plan. Pas de modèle : seulement des observations.

| Graphique | Période | Données |
|---|---|---|
| **E/N** : énergie par habitant | 1560–2009 | Dans le dépôt (`C_energie_longue_periode`) |
| **L par secteur** : agriculture, industrie, services | 1400–2025 | Dans le dépôt (`A_france_emploi_secteurs`) |
| **Heures par travailleur** | 1870–2023 | Dans le dépôt (`E_heures_longue`) |
| **Prix relatifs** services / biens | 1975–2025 | Dans le dépôt (`D_prix_relatifs`) |
| **Y/L** : productivité horaire | 1890–2024 | À compléter : le dépôt n'a que des moyennes par période (Bergeaud, Cette et Lecat) |
| **G/Y** : dépense publique | depuis 1995 | À compléter pour remonter plus loin |
| **Y/N** : PIB par habitant | 1500–2022 | À ajouter : Maddison Project |
| **N** : population | 1500–2022 | À ajouter : Maddison Project |
| **K/Y** : capital | 1820–2022 | À ajouter : World Inequality Database (Piketty) |
| **wL/Y** : part des salaires | depuis 1949 | À ajouter : INSEE, ou World Inequality Database |
| **C/Y, I/Y** : consommation, investissement | 1870–2020 | À ajouter : base Jordà–Schularick–Taylor, INSEE depuis 1949 |
| **Part des 10 % les plus riches** | 1900–2022 | À ajouter : World Inequality Database |

**État au 2026-11-25** : toutes ces séries sont dans `manuscrit/data/` (Maddison 2023, WID, Bergeaud–Cette–Lecat v2.7, INSEE base 2020, Jordà–Schularick–Taylor R6). Une première grille de 12 panneaux est dans `figures/fig-grille-production.tex` et `figures/fig-grille-revenu.tex`, avec un aperçu dans `figures/apercu.tex`. Trois limites : la part des salaires n'est fiable qu'à partir de 1949, la dépense publique totale qu'à partir de 1959, et l'investissement de Jordà–Schularick–Taylor ne se raccorde pas à l'INSEE vers 1950.

Les nouvelles séries vont dans `manuscrit/data/`, au même format que les CSV des articles : un en-tête `#` avec la source, l'URL, la date de consultation, les unités et les ruptures.


## Comment le sait-on ? Calcul et fiabilité des grandeurs

Les grandeurs macroéconomiques ne sont pas lues sur un instrument. Elles sont **construites** à partir d'enquêtes, de registres, de données fiscales et de reconstructions, selon des conventions, puis révisées. Elles portent donc une incertitude, qui n'est presque jamais publiée. Le manuscrit doit le dire, et le montrer. Pour la mesure moderne, renvoyer à l'article d'eco-lab *Ce que mesurent les chiffres* (`eco-lab/articles/donnees-macro`).

### La fiabilité dépend surtout de l'époque

| Époque | Comment on obtient les chiffres | Fiabilité |
|---|---|---|
| **Depuis 1950** | Comptes nationaux officiels (INSEE), enquêtes, registres | Bonne. Révisions de quelques dixièmes de point ; conventions connues |
| **1820–1950** | Reconstructions par des historiens de l'économie (Maddison ; pour la France, Toutain, Lévy-Leboyer et Bourguignon) à partir d'indices de production de quelques secteurs, de recensements, de données fiscales | Moyenne. Les tendances et les taux de croissance sont assez sûrs ; les niveaux beaucoup moins |
| **Avant 1820** | Estimations indirectes : salaires, prix, urbanisation, population | Faible : des ordres de grandeur |

### Variable par variable

| Variable | Comment elle est calculée | Point faible |
|---|---|---|
| **Y/N** (PIB par habitant) | Avant 1950 : production reconstruite secteur par secteur, convertie en dollars d'une année de référence (PPA) | Les niveaux dépendent des PPA, révisées à chaque cycle ; sauts aux raccords de sources (France 1800/1820) |
| **N** (population) | Registres paroissiaux, puis recensements (depuis 1801 en France) | L'une des séries les plus solides ; avant 1820, quelques années repères seulement |
| **L par secteur** | Recensements depuis 1856 ; avant, estimations indirectes | Rupture entre recensements et comptes nationaux (1949–1968) ; avant 1800, incertitude de plusieurs points |
| **Heures** | Quelques repères avant 1950, comptes nationaux ensuite | Très peu de points avant 1950 ; rupture de source en 1938–1950 |
| **E/N** (énergie) | Charbon et pétrole bien enregistrés ; nourriture, fourrage, bois estimés | La convention de comptage de l'électricité primaire change le total de plus d'un tiers |
| **Y/L** (productivité) | Rapport de deux grandeurs mesurées avec erreur, le PIB en volume et les heures | Hérite des deux erreurs ; années de guerre largement interpolées |
| **K/Y** (capital) | Patrimoines évalués à partir des successions, des recensements et des prix de marché (Piketty) | Dépend des prix des actifs ; reconstructions anciennes interpolées ; saut de raccord 1910–1913 |
| **Part des 10 % les plus riches** | Déclarations d'impôt depuis 1915, comptes nationaux distributifs depuis 1980 | Rupture de méthode en 1980 (32,1 % en 1979, 28,8 % en 1980) ; avant 1900, trois repères |
| **wL/Y** (part des salaires) | Rémunérations / valeur ajoutée | Dépend du traitement des indépendants : en 1973, 57 %, 66 % ou 69 % selon la définition |
| **C/Y, I/Y, G/Y** | Comptes nationaux depuis 1949 ; reconstructions avant | Avant 1950, les sources ne se raccordent pas (investissement 1950 : 30 % chez Jordà–Schularick–Taylor, 18 % à l'INSEE) |
| **Prix relatifs des services** | Déflateurs de la valeur ajoutée | Les services publics sont comptés à leur coût : leur productivité mesurée est presque nulle par construction. Une partie de l'effet Baumol est une convention |

### Ce qu'on en retient pour le manuscrit

1. **Lire des tendances et des ordres de grandeur, pas des chiffres précis.** « L'agriculture passe des trois quarts à 2 % de l'emploi » est solide ; « 73,0 % en 1500 » ne l'est pas. Avant 1900, pas plus d'un chiffre significatif.
2. **Montrer la fiabilité sur les figures.** Une convention unique : points pour les estimations indirectes, tirets pour les reconstructions, traits pleins pour les comptes officiels. Marquer les ruptures de source.
3. **Croiser deux sources quand c'est possible**, et montrer l'écart : par exemple la productivité de Bergeaud–Cette–Lecat face au PIB de Maddison, ou l'investissement de l'INSEE face à Jordà–Schularick–Taylor.
4. **Distinguer ce qui est observé et ce qui est modélisé.** Une série rétropolée ou interpolée est la sortie d'un modèle, pas une observation.
5. **Une même grandeur peut avoir plusieurs valeurs « justes »** selon sa définition (part des salaires, dépense publique). Le dire, et choisir explicitement.

## Lire l'histoire avec cette grille

On lit l'histoire comme une suite de cinq périodes. Pour chacune, on regarde les trois volets de la grille : la production, le revenu, la dépense. Les ordres de grandeur sont indicatifs ; ceux qui ne viennent pas des deux articles sont à vérifier.

### Vue d'ensemble

| Période | Production | Revenu | Dépense |
|---|---|---|---|
| **Avant 1780** | Limitée par la terre ; croissance presque nulle | Rentes foncières ; salaires de subsistance | Surtout l'alimentation ; État petit |
| **1780–1914** | Charbon, machines, accumulation de capital | Les profits montent, les salaires suivent tard ; inégalités très fortes | Les biens industriels ; premières grandes exportations |
| **1914–1945** | Guerres, crise, capital détruit | Les inégalités se compressent | La demande s'effondre ; l'État grossit |
| **1945–1973** | Pétrole bon marché, rattrapage, croissance forte | Les salaires suivent la productivité | Consommation de masse ; protection sociale |
| **Depuis 1973** | Énergie stable par habitant ; croissance plus lente | Le capital remonte ; inégalités en hausse (surtout aux États-Unis) | Les services ; un État très présent ; importations de biens |

### 1. Avant 1780 : l'économie organique

- *Production* : presque tout le monde travaille la terre. Produire plus exige plus de terre.
- *Revenu* : ceux qui possèdent la terre (noblesse, Église) touchent les rentes. Les autres vivent près de la subsistance.
- *Dépense* : l'alimentation absorbe l'essentiel du budget. L'investissement est faible. L'État sert surtout à faire la guerre.
- *Population* : quand la production augmente, la population augmente aussi, et le revenu par habitant revient à son niveau de départ (le piège de Malthus).

### 2. 1780–1914 : la révolution industrielle

- *Production* : le charbon lève la limite de la terre. On accumule du capital (usines, chemins de fer), et la croissance devient durable.
- *Revenu* : les profits captent d'abord les gains, et les salaires stagnent jusque vers 1840 (la pause d'Engels). Vers 1910, les inégalités sont à leur maximum en Europe. *(à vérifier)*
- *Dépense* : la part de l'alimentation baisse et les biens industriels se diffusent. C'est la première mondialisation (1870–1914). L'État reste petit.

### 3. 1914–1945 : les chocs

- *Production* : deux guerres et une crise. Une grande partie du capital est détruite.
- *Revenu* : les grandes fortunes s'effondrent et les inégalités se compressent.
- *Dépense* : dans les années 1930, on peut produire, mais la demande ne suit pas. L'État prend une place nouvelle : la guerre, puis le New Deal.

### 4. 1945–1973 : les Trente Glorieuses

- *Production* : un pétrole bon marché et le rattrapage des États-Unis. En France, la croissance dépasse 5 % par an. *(à vérifier)*
- *Revenu* : les salaires suivent la productivité, et les inégalités restent basses.
- *Dépense* : la consommation de masse (voiture, réfrigérateur, logement). La protection sociale se construit.
- *Population* : le baby-boom, et l'exode rural.

### 5. Depuis 1973 : la société de services

- *Production* : l'énergie par habitant cesse d'augmenter dans les pays riches. La productivité et la croissance ralentissent. L'informatique automatise le travail de bureau routinier.
- *Revenu* : le capital remonte. La part des salaires baisse dans plusieurs pays, moins en France. Les inégalités augmentent beaucoup aux États-Unis et peu en France. *(à vérifier)*
- *Dépense* : la consommation se tourne vers les services, et environ 81 % des emplois y sont. La dépense publique atteint environ 57 % du PIB en France. On importe une part croissante des biens.
- *Prix relatifs* : les objets deviennent moins chers et les services plus chers (l'effet Baumol).
- *Population* : le vieillissement.

### Trois leçons

1. **Le changement commence par la production.** Une énergie, une technique ou un capital nouveaux augmentent ce qu'on peut produire.
2. **Le revenu s'ajuste ensuite, avec un retard de plusieurs décennies.** Les gains vont d'abord au capital, puis le partage change. Ce changement n'est pas automatique : il passe par la politique (syndicats, impôts, protection sociale), et parfois par des crises.
3. **La dépense et l'emploi suivent le revenu.** Quand les salaires montent, la consommation change, et l'emploi se déplace vers ce que l'on consomme.

C'est cette séquence qui servira pour l'IA : un choc sur la production d'abord, puis la question de savoir comment le revenu et la dépense s'ajustent, et en combien de temps.

## Ce que montrent les graphiques, période par période

Lecture commentée de la figure `fig-grille-production` et `fig-grille-revenu`. Les chiffres concernent la France et viennent des fichiers de `data/`. Le PIB est en milliers de dollars 2011 (PPA, Maddison), et la productivité en dollars 2020 par heure (Bergeaud, Cette et Lecat).

### Deux sortes de coupures

La figure a deux sortes de coupures. Elles ne disent pas la même chose.

- **Les coupures historiques** (bandes de fond) : 1780, 1914, 1945, 1973. Elles marquent un changement dans l'économie.
- **Les coupures de fiabilité** (style du trait) : elles marquent un changement de source, pas d'économie.
  - le PIB par habitant passe d'estimations à des reconstructions en 1820, puis à des statistiques officielles en 1950 ;
  - la population : 1820 ;
  - l'énergie, la productivité et les heures : 1950 ;
  - le capital : 1970 ;
  - les inégalités : quelques années repères avant 1900, des données fiscales de 1900 à 1979, puis les comptes nationaux distribués à partir de 1980 (la courbe présente un trou à cet endroit).

Les deux sortes de coupures ne coïncident vraiment qu'une fois, vers 1945–1950, quand naissent les comptes nationaux.

### 1. Avant 1780 : l'économie organique

*Pourquoi cette coupure.* La production dépend de la terre. Vers 1780, l'Angleterre commence à mécaniser le textile et à brûler du charbon en masse.

| Variable | Ce qu'on observe |
|---|---|
| PIB par habitant | environ 1,8 en 1700, puis 2,0 en 1780 : presque plat |
| Population | 21 millions en 1700, puis 31 millions en 1820 : la population croît, pas le revenu par habitant (Malthus) |
| Énergie par habitant | Angleterre : 30 GJ en 1700, puis 52 en 1800 (le charbon) ; France : environ 19 en 1800 |
| Emploi | l'agriculture compte 63 % des actifs en 1700, puis 59 % en 1800 |
| Les autres variables | pas de données : les panneaux vides le disent |

*Ce que valent les chiffres.* Ce sont des estimations indirectes (pointillés, points). On retient la forme, pas les niveaux.

### 2. 1780–1914 : la révolution industrielle

*Pourquoi ces coupures.* L'industrialisation commence vers 1780. La guerre l'interrompt net en 1914.

| Variable | Ce qu'on observe |
|---|---|
| Énergie par habitant | elle triple en Angleterre (de 52 à 146 GJ). En France, elle monte aussi (de 19 à 49 GJ), mais reste trois fois plus bas : le retard français |
| PIB par habitant | il triple, de 1,8 en 1820 à 5,6 en 1913. C'est la première croissance durable |
| Emploi | l'agriculture passe de 59 % en 1800 à 52 % en 1856, puis à 41 % en 1901. La France reste longtemps paysanne |
| Capital / revenu | 7 à 8 années de revenu, élevé et stable : une société de patrimoines |
| Part des 10 % les plus riches | environ 50 % |
| Heures par an | environ 3 170 en 1870, soit une soixantaine d'heures par semaine |

*À retenir.* La production monte, mais le capital et les inégalités restent très hauts.

*Ce que valent les chiffres.* Ce sont des reconstructions (tirets) : la tendance est sûre, le niveau ne l'est pas. Pour les inégalités avant 1900, on n'a que trois années repères.

### 3. 1914–1945 : les chocs

*Pourquoi ces coupures.* Deux guerres et la crise de 1929.

| Variable | Ce qu'on observe |
|---|---|
| PIB par habitant | 5,6 en 1913, 7,5 en 1929, 7,1 en 1938, puis 4,1 en 1945 : trente ans de croissance effacés |
| Capital / revenu | 6,9 en 1913, 3,3 en 1929, puis 3,0 en 1945 : destructions, inflation, chute du prix des actifs |
| Part des 10 % les plus riches | 45 % en 1929, puis 31 % en 1945 : les grandes fortunes s'effondrent |
| Heures par an | environ 2 200 en 1929, puis 1 760 en 1938 (la semaine de 40 heures et la crise ; un point qui reflète la conjoncture, pas une tendance) |

*À retenir.* Ce sont les chocs, et non une évolution lente, qui font baisser le capital et les inégalités.

*Ce que valent les chiffres.* C'est la période la plus fragile : les années de guerre sont souvent interpolées. Le saut du capital entre 1910 et 1913 vient en partie d'un raccord de sources.

### 4. 1945–1973 : les Trente Glorieuses

*Pourquoi ces coupures.* La reconstruction commence en 1945. Le premier choc pétrolier frappe en 1973.

| Variable | Ce qu'on observe |
|---|---|
| PIB par habitant | de 8,3 en 1950 à 20,4 en 1973 : multiplié par 2,5 en 23 ans |
| Productivité horaire | de 10 à 35 dollars : multipliée par 3,5, soit plus de 5 % par an |
| Énergie par habitant | de 68 GJ en 1950 à 123 en 1970 : le pétrole bon marché |
| Emploi | l'agriculture passe de 29 % en 1949 à 11 % en 1973 (l'exode rural) ; les services, de 41 % à 55 % |
| Investissement | de 19 % à 27 % du PIB |
| Capital et inégalités | restent bas : environ 3 années de revenu ; environ 34 % pour les 10 % les plus riches |
| Dépense publique | 36 % du PIB en 1960, puis 41 % en 1973 |
| Part des salaires | elle baisse, de 71 % en 1949 à 66 % en 1973. À manier avec prudence : la mesure dépend du traitement des indépendants, qui deviennent salariés à cette époque |

*Ce que valent les chiffres.* Ce sont les premières statistiques officielles (traits pleins) : les comptes nationaux commencent en 1949.

### 5. Depuis 1973 : la société de services

*Pourquoi cette coupure.* Avec le choc pétrolier, l'énergie cesse d'être de plus en plus abondante.

| Variable | Ce qu'on observe |
|---|---|
| Énergie par habitant | elle plafonne autour de 123 GJ de 1970 à 2009 |
| PIB par habitant | de 20,4 en 1973 à 39,1 en 2022 : multiplié par 1,9 en 50 ans (contre 2,5 en 23 ans juste avant) |
| Productivité horaire | de 35 à 82 dollars, en ralentissant ; plate depuis 2019 |
| Emploi | services 55 % → 81 % ; industrie 34 % → 17 % ; agriculture 11 % → 2 % |
| Heures par an | de 1 920 en 1973 à 1 490 aujourd'hui |
| Part des salaires | un pic à 70 % en 1982, puis environ 61 % depuis 1990 |
| Capital / revenu | il remonte, de 3,4 années de revenu en 1973 à environ 6 : la courbe en U |
| Part des 10 % les plus riches | France : de 28 % en 1982 à 34 % ; États-Unis : près de 47 % |
| Dépense publique | 41 % du PIB en 1973, 52 % en 1982, puis 57 % en 2024 |
| Prix des services publics / prix des biens | de 0,42 en 1975 à 1,05 en 2025 : l'effet Baumol |
| Consommation et investissement | stables : environ 52 % et 22 % du PIB |

*À retenir.* La croissance ralentit et l'énergie plafonne. Le capital revient, l'État grossit, et les services deviennent relativement chers.

*Ce que valent les chiffres.* Ce sont des statistiques officielles, mais elles reposent sur des conventions :
- le capital dépend des prix de l'immobilier et de la bourse ;
- les services publics sont comptés à leur coût, si bien qu'une partie de l'effet Baumol vient de la mesure.

### Ce qui traverse les cinq périodes

- **Le revenu par habitant ne décolle qu'avec l'énergie** : le charbon, puis le pétrole. Il ralentit quand l'énergie plafonne. La France suit l'Angleterre avec environ un demi-siècle de retard.
- **La croissance ne répartit pas les gains toute seule.** Entre 1820 et 1913, la production triple, mais le capital et les inégalités restent très élevés. Ils ne baissent qu'avec les chocs et les politiques de 1914–1945. Ils remontent depuis 1980.
- **Les heures sont divisées par deux depuis 1870.** Une partie des gains de productivité a été prise en temps libre.

### Ce que cela prépare pour l'IA

- **L'énergie** : l'IA est-elle une nouvelle source d'abondance, comme le charbon, ou une meilleure organisation de ce qui existe ?
- **Le partage** : si l'histoire se répète, les gains iront d'abord au capital, et le revenu s'ajustera avec des décennies de retard, par la politique.
- **Les services** : depuis cinquante ans, ils sont devenus relativement chers et ont absorbé l'emploi. Si l'IA rend bon marché une partie du travail des services, elle touche le secteur qui a servi de refuge à l'emploi. La question devient celle de l'emploi, puis de la consommation.


## Les chapitres

### Introduction

- **La question d'arrière-plan** : que fait l'IA à une société où la moitié des emplois se font devant un écran ? On la pose, puis on la laisse de côté jusqu'à la conclusion.
- **Pourquoi passer par l'histoire** : la société d'aujourd'hui n'a rien de naturel ni de permanent. Pour voir ce qu'une technique peut ébranler, il faut d'abord savoir sur quoi cette société repose.
  - **Elle est très récente.** Il y a deux siècles, presque tout le monde travaillait la terre. La société de services a à peine cinquante ans.
  - **Elle est rare.** Elle ne concerne que les pays riches. Une grande partie du monde vit encore autrement.
  - **Elle repose sur des conditions précises** : l'énergie abondante, des salaires qui permettent de consommer, le travail devant un écran, un État qui redistribue, une science devenue une industrie.
- Le plan du livre.

### Comment lire ce livre : la grille (dissous le 2026-12-09, voir en tête)

Ancien chapitre court qui présentait l'outil du livre (voir « La grille de lecture » ci-dessus) :
- le socle physique, puis les trois regards sur le PIB et les prix relatifs ;
- les deux identités comptables et les trois égalités qui relient les panneaux, chacune avec un exemple chiffré ;
- les cinq périodes, sous forme de frise ;
- les quatre questions.

*Infographies : les trois regards sur le PIB, la frise. La grille complète (`figures/fig-grille-production.tex` et `figures/fig-grille-revenu.tex`) est en conclusion.*

### Annexe A. Comment le sait-on ? Les chiffres et leur incertitude

Une annexe (d'abord un chapitre avant le récit, déplacé le 2026-12-09 pour entrer plus vite dans l'histoire). Les encadrés *Comment le sait-on ?* des chapitres y renvoient.

- Les grandeurs macroéconomiques sont construites, pas mesurées : sources, conventions, révisions.
- La fiabilité dépend de l'époque : comptes officiels depuis 1950, reconstructions de 1820 à 1950, estimations indirectes avant.
- Trois exemples tirés de nos propres données : la part des salaires (57, 66 ou 69 % en 1973 selon la définition), la rupture de 1980 dans les inégalités, l'écart sur l'investissement en 1950.
- La règle de lecture du manuscrit : des tendances et des ordres de grandeur, et une convention graphique pour la fiabilité.

*Figure : un panneau de la grille agrandi, pour expliquer la convention points / tirets / traits pleins.*
*Source : la section « Comment le sait-on ? » ci-dessus ; renvoi à l'article d'eco-lab sur les données macroéconomiques.*

### 1. Une société de paysans (avant 1780)

*Figure forte : l'emploi par secteur, 1400–2025 — le fil rouge du livre.*


- En 1500, environ trois actifs français sur quatre travaillent la terre ; encore 63 % en 1700.
- Toute l'énergie vient des surfaces : la nourriture, le bois, les animaux de trait. Produire plus exige plus de terre, et la croissance reste lente : le PIB par habitant est presque plat (environ 1,8 à 2 milliers de dollars).
- La population augmente (21 millions en 1700, 31 en 1820), pas le revenu par habitant : le piège de Malthus.
- L'Angleterre et les Pays-Bas commencent à s'écarter du reste de l'Europe ; l'Angleterre brûle déjà du charbon.

*Panneaux : PIB par habitant, population, énergie, emploi par secteur. Les autres panneaux sont vides : on ne sait presque rien du capital, des salaires ou de la dépense.*
*Fiabilité : estimations indirectes seulement.*
*Source : ancien article `societe-de-services` (historique Git), section « L'économie organique ».*

### 2. Le charbon et les machines (1780–1914)

*Figure forte : l'énergie par habitant.*


- **Le charbon lève la limite de la terre.** L'énergie disponible par habitant est multipliée.
- **Les machines remplacent le travail manuel qualifié** : les tisserands à bras, la révolte des luddites.
- **La pause d'Engels** (Allen) : en Angleterre, la production augmente pendant des décennies, mais les salaires ouvriers stagnent, environ de 1790 à 1840. Les gains vont aux profits. *(dates et chiffres à vérifier)*
- **Ce ne sont pas les mêmes personnes.** Les nouveaux emplois en usine vont à d'autres que ceux qui ont perdu le leur : des femmes, des enfants, des migrants venus des campagnes.
- **Les grands trusts américains.** Vers 1880, Standard Oil contrôle environ 90 % du raffinage américain ; en 1901, US Steel produit environ les deux tiers de l'acier américain. Les réponses : la loi antitrust Sherman (1890), le démantèlement de Standard Oil (1911), l'impôt fédéral sur le revenu (1913). *(chiffres à vérifier)*
- **La France industrialise plus lentement**, et garde longtemps beaucoup de paysans (41 % des actifs en 1901). Son énergie par habitant reste trois fois plus basse que celle de l'Angleterre.
- **Une société de patrimoines.** Le capital vaut 7 à 8 années de revenu, et les 10 % les plus riches reçoivent environ la moitié du revenu. Le PIB par habitant triple entre 1820 et 1913, mais ces deux chiffres ne bougent pas.

*Panneaux : énergie, PIB par habitant, emploi par secteur, capital / revenu, inégalités, heures.*
*Fiabilité : reconstructions ; trois années repères seulement pour les inégalités avant 1900.*
*Source : ancien article `societe-de-services` (historique Git), section « La rupture fossile ». À écrire et à sourcer : les salaires, les tisserands, les trusts.*

### 3. Les chocs (1914–1945)

*Figure forte : le capital rapporté au revenu, la courbe en U.*


- **Deux guerres et une crise.** Le PIB par habitant tombe de 7,5 milliers de dollars en 1929 à 4,1 en 1945 : trente ans de croissance effacés.
- **Ford et la chaîne de montage.** Le « salaire à 5 dollars » (1914) sert d'abord à limiter le turnover, plus qu'à faire acheter des voitures aux ouvriers. *(à vérifier)*
- **La crise des années 1930.** On produit, mais la demande ne suit pas. Keynes parle de « chômage technologique » (*Perspectives économiques pour nos petits-enfants*, 1930).
- **Le capital et les inégalités s'effondrent.** Le capital passe de 6,9 années de revenu en 1913 à 3,0 en 1945 ; la part des 10 % les plus riches, de 45 % à 31 %. Ce sont les chocs et les politiques qui font baisser ces deux chiffres, pas une évolution lente.
- **Le temps de travail baisse** : la semaine de 40 heures du Front populaire (1936).
- **L'État prend une place nouvelle** : la guerre, puis le New Deal aux États-Unis.

*Panneaux : PIB par habitant, capital / revenu, inégalités, heures.*
*Fiabilité : la période la plus fragile ; années de guerre souvent interpolées.*
*À écrire et à sourcer : tout le chapitre.*

### 4. Les Trente Glorieuses (1945–1973)

*Figure forte : la productivité horaire et les heures. **Chapitre pilote** : à écrire en premier, pour caler le style.*


- **Une croissance jamais vue.** Le PIB par habitant est multiplié par 2,5 en 23 ans, la productivité horaire par 3,5. L'énergie par habitant presque double : le pétrole bon marché.
- **On investit** : l'investissement monte à 27 % du PIB.
- **Les salaires suivent la productivité, et la consommation de masse absorbe la production de masse.** Le capital et les inégalités restent bas.
- **L'exode rural français.** L'agriculture passe de 29 % des actifs en 1949 à 11 % en 1973, surtout parce que les enfants partent pendant que les parents restent. *(voir Mendras, *La Fin des paysans*)*
- **La protection sociale se construit** : la dépense publique atteint 41 % du PIB en 1973.

*Panneaux : PIB par habitant, productivité, énergie, emploi par secteur, emplois du PIB, dépense publique, part des salaires.*
*Fiabilité : premières statistiques officielles (comptes nationaux depuis 1949). Prudence sur la part des salaires, qui dépend du traitement des indépendants.*
*À écrire et à sourcer : les salaires réels.*

### 5. La société de services (depuis 1973)

*Figure forte : les prix relatifs des services et des biens.*


- **Environ 81 % des emplois sont aujourd'hui dans les services.** On fabrique les objets avec très peu de monde.
- **L'effet Baumol.** Dans les services, le travail humain est le produit : ils deviennent relativement plus chers.
- **La main et l'écran.** Environ 58 % des emplois sont des emplois de bureau. Beaucoup d'emplois manuels sont aussi dans les services : le soin, la vente, le nettoyage.
- **L'informatique automatise le travail de bureau routinier**, et l'emploi se polarise.
- **Ce n'est pas une société dématérialisée.** Elle dépend toujours de l'énergie et des objets, souvent produits ailleurs. L'énergie par habitant plafonne depuis 1973.
- **La croissance ralentit** : le PIB par habitant est multiplié par 1,9 en 50 ans ; la productivité est plate depuis 2019.
- **Le capital et les inégalités remontent** : le capital passe de 3,4 à environ 6 années de revenu (la courbe en U). La part des salaires culmine en 1982, puis se stabilise vers 61 %.
- **L'État grossit** : la dépense publique passe de 41 % à 57 % du PIB.

*Panneaux : toute la grille ; à compléter par l'emploi par secteur dans d'autres pays.*
*Fiabilité : statistiques officielles, mais fondées sur des conventions (prix des actifs pour le capital, services publics comptés à leur coût).*
*Source : ancien article `societe-de-services` (historique Git), sections « La tertiarisation », « La main et l'écran », « Modèles » (Baumol seulement), « Dématérialisation ».*

### 6. Le savoir devient une industrie

- **XVIIᵉ siècle : les académies.** Le savant vit du mécène, puis de l'État.
- **XIXᵉ siècle : l'université allemande et le laboratoire d'entreprise.** La chimie est la première industrie fondée sur la science.
- **1945–1990 : la Big Science**, la science financée par l'État pendant la guerre froide.
- **Depuis 1990 : la recherche devient surtout privée**, et l'IA plus que tout autre domaine.
- **Les mathématiques sont un cas à part** : une discipline peu coûteuse, et une force de la France.

*Figures : la croissance des publications ; la part des entreprises dans les modèles d'IA notables.*
*Source : ancien article `economie-des-sciences` (historique Git), sections 03 à 08, très condensées. On laisse de côté le crédit d'impôt recherche, le manuel de Frascati, les comparaisons pays par pays et les brevets.*

### Conclusion : sur quoi repose la société d'aujourd'hui

La société d'aujourd'hui repose sur cinq piliers :

1. **Une énergie abondante**, surtout fossile.
2. **Un travail assez bien payé pour que les salariés consomment** ce qu'ils produisent.
3. **La moitié des emplois devant un écran**, à traiter de l'information.
4. **Un État qui redistribue** : la protection sociale, l'éducation, les retraites.
5. **Une science devenue une industrie**, de plus en plus privée.

Puis les leçons de l'histoire (voir « Trois leçons » et « Ce qui traverse les cinq périodes » ci-dessus).

**L'ouverture.** Que se passe-t-il si une technique touche le troisième pilier, et à travers lui le deuxième ? C'est le revenu du travail devant un écran qui fait tourner une grande partie de la consommation. Et l'IA, contrairement au charbon et au pétrole, consomme un peu d'énergie mais n'en apporte pas : elle ne lève aucune limite physique. C'est la question du manuscrit 2 (voir « Ce que cela prépare pour l'IA » ci-dessus).

### Annexes

- Les sources des séries (les en-têtes des CSV de `data/`).
- Les notations.

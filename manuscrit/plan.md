# Plan du manuscrit

## Le cadrage

À chaque grande transformation, une technique a rendu bon marché un type de travail. L'IA le fait pour le travail intellectuel. L'histoire montre ce qui arrive alors aux emplois, aux revenus et à la consommation.

Le manuscrit suit un parcours simple :

1. **Comment on en est arrivé là** : le chemin qui mène à la société d'aujourd'hui.
2. **Ce que l'IA change** : ce que l'IA fait à cette société.
3. **Des futurs possibles** : quelques scénarios, éclairés par l'histoire.

## La grille de lecture : les grandes variables économiques

On lit l'histoire à travers quelques grandes variables économiques. Elles s'organisent autour d'une idée simple : ce qu'une société produit peut se regarder de trois façons. On regarde comment c'est produit, qui reçoit le revenu, et à quoi il sert. Ce sont les trois manières de calculer le PIB.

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

### Deux variables de fond

- **La population** : le nombre d'habitants, leur âge, leur niveau d'éducation.
- **Les prix relatifs** : ce que coûtent les choses les unes par rapport aux autres, par exemple les services par rapport aux objets. Ce sont eux qui font bouger la consommation et l'emploi.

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

Pour la partie II, enfin, il faut distinguer **le volume et la valeur**. Si l'IA rend un service dix fois moins cher, on peut en consommer beaucoup plus sans que le PIB nominal augmente d'autant. Les gains apparaissent alors dans les prix relatifs, et peu dans les dépenses. De même, une IA qui automatise 30 % des tâches d'un métier ne supprime pas nécessairement 30 % des emplois de ce métier.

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

**État au 2026-11-25** : toutes ces séries sont dans `manuscrit/data/` (Maddison 2023, WID, Bergeaud–Cette–Lecat v2.7, INSEE base 2020, Jordà–Schularick–Taylor R6). Une première grille de 12 panneaux est dans `figures/fig-variables-longues.tex`, avec un aperçu dans `figures/apercu.tex`. Trois limites : la part des salaires n'est fiable qu'à partir de 1949, la dépense publique totale qu'à partir de 1959, et l'investissement de Jordà–Schularick–Taylor ne se raccorde pas à l'INSEE vers 1950.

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

Lecture commentée de la figure `fig-variables-longues`. Les chiffres concernent la France et viennent des fichiers de `data/`. Le PIB est en milliers de dollars 2011 (PPA, Maddison), et la productivité en dollars 2020 par heure (Bergeaud, Cette et Lecat).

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

## Le sommaire

1. Introduction
2. **Partie I. Comment on en est arrivé là**
   0. Comment le sait-on ? Les chiffres et leur incertitude
   1. Le point de départ : une société de paysans (avant 1780)
   2. La révolution industrielle (1780–1914)
   3. Les chocs (1914–1945)
   4. Les Trente Glorieuses (1945–1973)
   5. La société de services (depuis 1973)
   6. Le savoir devient une industrie
   7. La société d'aujourd'hui : sur quoi elle repose

Les chapitres 1 à 5 suivent les cinq périodes de la grille, et chacun se lit avec les panneaux de la même figure (voir « Ce que montrent les graphiques, période par période »). Le chapitre 6 traverse les périodes : c'est un fil à part, celui de la science.
3. **Partie II. Ce que l'IA change**
   - Un modèle simple pour anticiper le choc : deux secteurs, cinq mécanismes, des scénarios
   - Capital, énergie, reconversion, choc très rapide
   - Qui porte l'ajustement ? Les départs, les licenciements, les jeunes
   - ×5 en 3 ans ou ×3 sur 10 ans : limites physiques, financières et humaines
   - Les limites de l'IA aujourd'hui
4. **Partie III. Des futurs possibles**
   - Que peut faire l'État ? Les prix, la rente, l'éducation, les indicateurs d'alerte

---

## Introduction

- La question : que fait l'IA à une société où la moitié des emplois se font devant un écran ?
- Pourquoi passer par l'histoire : la société d'aujourd'hui est récente et particulière. Pour voir ce que l'IA peut ébranler, il faut d'abord savoir sur quoi cette société repose.
- Le plan.

---

## Partie I. Comment on en est arrivé là

### Le but de cette partie

Replacer l'IA dans le contexte général. La société d'aujourd'hui n'a rien de naturel ni de permanent : elle est le produit d'une histoire, et elle repose sur des conditions précises.

- **Elle est très récente.** Il y a deux siècles, presque tout le monde travaillait la terre. La société de services a à peine cinquante ans.
- **Elle est rare.** Elle ne concerne que les pays riches. Une grande partie du monde vit encore autrement.
- **Elle repose sur des conditions précises** : l'énergie abondante, des salaires qui permettent de consommer, le travail devant un écran, un État qui redistribue, une science devenue une industrie.

Chaque transformation se lit avec les trois mêmes questions :

1. Quel travail devient bon marché ?
2. Qui perd, et qui gagne ?
3. Combien de temps prend l'ajustement ?

### 0. Comment le sait-on ? Les chiffres et leur incertitude

Un court chapitre, avant le récit, pour que le lecteur sache ce que valent les courbes.

- Les grandeurs macroéconomiques sont construites, pas mesurées : sources, conventions, révisions.
- La fiabilité dépend de l'époque : comptes officiels depuis 1950, reconstructions de 1820 à 1950, estimations indirectes avant.
- Trois exemples tirés de nos propres données : la part des salaires (57, 66 ou 69 % en 1973 selon la définition), la rupture de 1980 dans les inégalités, l'écart sur l'investissement en 1950.
- La règle de lecture du manuscrit : des tendances et des ordres de grandeur, et une convention graphique pour la fiabilité.

*Figure : la grille des variables (`figures/fig-variables-longues.tex`), présentée ici une première fois, avec la convention points / tirets / traits pleins.*
*Source : la section « Comment le sait-on ? » ci-dessus ; renvoi à l'article d'eco-lab sur les données macroéconomiques.*

### 1. Le point de départ : une société de paysans (avant 1780)

- En 1500, environ trois actifs français sur quatre travaillent la terre ; encore 63 % en 1700.
- Toute l'énergie vient des surfaces : la nourriture, le bois, les animaux de trait. Produire plus exige plus de terre, et la croissance reste lente : le PIB par habitant est presque plat (environ 1,8 à 2 milliers de dollars).
- La population augmente (21 millions en 1700, 31 en 1820), pas le revenu par habitant : le piège de Malthus.
- L'Angleterre et les Pays-Bas commencent à s'écarter du reste de l'Europe ; l'Angleterre brûle déjà du charbon.

*Panneaux : PIB par habitant, population, énergie, emploi par secteur. Les autres panneaux sont vides : on ne sait presque rien du capital, des salaires ou de la dépense.*
*Fiabilité : estimations indirectes seulement.*
*Source : `articles/societe-de-services`, section « L'économie organique ».*

### 2. La révolution industrielle (1780–1914)

- **Le charbon lève la limite de la terre.** L'énergie disponible par habitant est multipliée.
- **Les machines remplacent le travail manuel qualifié** : les tisserands à bras, la révolte des luddites.
- **La pause d'Engels** (Allen) : en Angleterre, la production augmente pendant des décennies, mais les salaires ouvriers stagnent, environ de 1790 à 1840. Les gains vont aux profits. *(dates et chiffres à vérifier)*
- **Ce ne sont pas les mêmes personnes.** Les nouveaux emplois en usine vont à d'autres que ceux qui ont perdu le leur : des femmes, des enfants, des migrants venus des campagnes.
- **Les grands trusts américains.** Vers 1880, Standard Oil contrôle environ 90 % du raffinage américain ; en 1901, US Steel produit environ les deux tiers de l'acier américain. Les réponses : la loi antitrust Sherman (1890), le démantèlement de Standard Oil (1911), l'impôt fédéral sur le revenu (1913). *(chiffres à vérifier)*
- **La France industrialise plus lentement**, et garde longtemps beaucoup de paysans (41 % des actifs en 1901). Son énergie par habitant reste trois fois plus basse que celle de l'Angleterre.
- **Une société de patrimoines.** Le capital vaut 7 à 8 années de revenu, et les 10 % les plus riches reçoivent environ la moitié du revenu. Le PIB par habitant triple entre 1820 et 1913, mais ces deux chiffres ne bougent pas.

*Panneaux : énergie, PIB par habitant, emploi par secteur, capital / revenu, inégalités, heures.*
*Fiabilité : reconstructions ; trois années repères seulement pour les inégalités avant 1900.*
*Source : `articles/societe-de-services`, section « La rupture fossile ». À écrire et à sourcer : les salaires, les tisserands, les trusts.*

### 3. Les chocs (1914–1945)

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

- **Une croissance jamais vue.** Le PIB par habitant est multiplié par 2,5 en 23 ans, la productivité horaire par 3,5. L'énergie par habitant presque double : le pétrole bon marché.
- **On investit** : l'investissement monte à 27 % du PIB.
- **Les salaires suivent la productivité, et la consommation de masse absorbe la production de masse.** Le capital et les inégalités restent bas.
- **L'exode rural français.** L'agriculture passe de 29 % des actifs en 1949 à 11 % en 1973, surtout parce que les enfants partent pendant que les parents restent. *(voir Mendras, *La Fin des paysans*)*
- **La protection sociale se construit** : la dépense publique atteint 41 % du PIB en 1973.

*Panneaux : PIB par habitant, productivité, énergie, emploi par secteur, emplois du PIB, dépense publique, part des salaires.*
*Fiabilité : premières statistiques officielles (comptes nationaux depuis 1949). Prudence sur la part des salaires, qui dépend du traitement des indépendants.*
*À écrire et à sourcer : les salaires réels.*

### 5. La société de services (depuis 1973)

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
*Source : `articles/societe-de-services`, sections « La tertiarisation », « La main et l'écran », « Modèles » (Baumol seulement), « Dématérialisation ».*

### 6. Le savoir devient une industrie

- **XVIIᵉ siècle : les académies.** Le savant vit du mécène, puis de l'État.
- **XIXᵉ siècle : l'université allemande et le laboratoire d'entreprise.** La chimie est la première industrie fondée sur la science.
- **1945–1990 : la Big Science**, la science financée par l'État pendant la guerre froide.
- **Depuis 1990 : la recherche devient surtout privée**, et l'IA plus que tout autre domaine.
- **Les mathématiques sont un cas à part** : une discipline peu coûteuse, et une force de la France.

*Figures : la croissance des publications ; la part des entreprises dans les modèles d'IA notables.*
*Source : `articles/economie-des-sciences`, sections 03 à 08, très condensées. On laisse de côté le crédit d'impôt recherche, le manuel de Frascati, les comparaisons pays par pays et les brevets.*

### 7. La société d'aujourd'hui : sur quoi elle repose

Une page de synthèse, qui fait le pont avec la partie II. La société d'aujourd'hui repose sur cinq piliers :

1. **Une énergie abondante**, surtout fossile.
2. **Un travail assez bien payé pour que les salariés consomment** ce qu'ils produisent.
3. **La moitié des emplois devant un écran**, à traiter de l'information.
4. **Un État qui redistribue** : la protection sociale, l'éducation, les retraites.
5. **Une science devenue une industrie**, de plus en plus privée.

La partie II reprend chaque pilier et se demande ce que l'IA lui fait. Elle touche directement le troisième, et à travers lui le deuxième : c'est le revenu du travail devant un écran qui fait tourner une grande partie de la consommation.

---

## Partie II. Ce que l'IA change

*À détailler plus tard.*

- L'IA touche le travail de bureau et le travail intellectuel, y compris en science et en mathématiques.
- Un modèle simple : combien d'emplois, qui les occupe, et qui consomme si les revenus du travail baissent (voir ci-dessous).

### Un modèle simple pour anticiper le choc

*Premier essai. Script : `scripts/modele_ia.py` ; sorties : `data/modele_ia_scenarios.csv` (et l'extrait `data/fig_modele_ia.csv`) ; sources des paramètres : `modele-ia-sources.md`.*

*Figure : `figures/fig-modele-ia.tex`. Cinq panneaux (emplois devant un écran, chômage, consommation réelle, patrimoine / revenu, électricité de l'IA) pour cinq scénarios : sans IA ; un gain fort (×3) dont les prix baissent tout de suite, après 10 ans, ou jamais ; un gain ×5 en 3 ans dont les prix baissent tout de suite. Aperçu : page 2 de `figures/apercu.tex`. Sources de l'énergie et du capital : `modele-ia-sources-energie-capital.md`.*

**Ce que le modèle fait, et ce qu'il ne fait pas.** Il ne prévoit rien. Il reprend la grille (production → revenu → dépense) et ajoute un comportement par maillon. Il montre ainsi **quels paramètres décident de l'issue**. Quand l'histoire donne un ordre de grandeur, on s'en sert ; sinon, on pose une hypothèse explicite.

#### Deux secteurs

- **Le secteur écran** : le travail devant un écran, exposé à l'IA, soit environ 47 % des emplois (13,8 millions).
- **Le secteur main** : le soin, le bâtiment, le commerce, la production (15,6 millions). Ici, l'IA ne le touche pas.

Au départ : 31,8 millions d'actifs, 7,7 % de chômage et une part des salaires de 65 % (France, 2025).

#### Cinq mécanismes, un par maillon

1. **Production.** La productivité du secteur écran augmente selon une courbe en S, jusqu'à un gain maximal. La moitié du gain est atteinte en 2032, et il faut 15 ans pour passer de 10 % à 90 % de la diffusion.
2. **Prix.** Le gain finit par faire baisser le prix des services écran, mais avec **un retard**. Pendant ce retard, le gain va aux marges : c'est la pause d'Engels.
3. **Emploi.** Quand les services écran deviennent moins chers, on en achète un peu plus, mais pas beaucoup plus (élasticité ε < 1). La dépense se déplace donc vers le secteur main, et l'emploi aussi, comme il est passé de l'agriculture à l'industrie puis aux services.
4. **Revenu.** Le revenu des ménages comprend les salaires, les allocations chômage et, s'il y en a, les profits redistribués.
5. **Dépense.** Les ménages dépensent 90 % de leur revenu. Des profits, seuls 60 % reviennent en dépense (consommation des propriétaires, investissement). La dépense totale fixe l'emploi : c'est **la boucle de la consommation**.

#### Les paramètres

| Paramètre | Valeur | D'où vient-elle ? |
|---|---|---|
| Gain maximal de productivité, secteur écran | prudent ×1,4 ; fort ×3 ; très rapide ×5 en 3 ans ; très fort ×10 | ×1,4 donne environ +0,7 point de productivité par an, l'ordre de grandeur des estimations macro (Aghion et Bunel 2024 ; l'OCDE et Acemoglu sont plus bas). ×3, ×5 et ×10 sont des hypothèses. Dans une tâche donnée, les gains mesurés vont de +14 % à +56 % |
| Vitesse de diffusion | 15 ans de 10 % à 90 % | Les ordinateurs dans les foyers américains : de 8 % en 1984 à 51 % en 2000. Les entreprises françaises qui utilisent l'IA : 6 % en 2023, 18 % en 2025 |
| Élasticité ε | 0,4 | Les estimations entre grands secteurs sont toutes inférieures à 1 : de 0,26 à 0,57 (Comin, Lashkari et Mestieri 2021) |
| Retard des prix | 0, 10 ou 20 ans | Une hypothèse. La pause d'Engels a duré environ 50 ans *(à vérifier)* |
| Dépense des salaires et des profits | 0,9 et 0,6 | L'écart de 0,3 est estimé pour la France (Onaran et Galanis 2014) ; les niveaux sont moins sûrs |
| Allocation chômage | 0,4 du salaire | Environ 70 % du salaire net, mais 40 % des chômeurs ne sont pas indemnisés |

#### Les résultats

| Scénario | Emplois écran en 2045 | Pic de chômage | Part des salaires (minimum) | Consommation réelle en 2045 (2025 = 100) |
|---|---|---|---|---|
| Sans IA | 13,8 M | 7,7 % | 65 % | 100 |
| Prudent, gains dans les prix | 12,4 M | 7,7 % | 65 % | 116 |
| Prudent, pause de 10 ans | 11,5 M | environ 16 % | 59 % | 107 |
| Fort, gains dans les prix | 9,4 M | 7,7 % | 65 % | 151 |
| Fort, pause de 10 ans | 7,2 M | environ 28 % | 50 % | 119 |
| Fort, gains captés pour de bon | 5,0 M | 35 %, et il monte encore en 2050 | 45 % | 83 |
| Fort, gains captés, la moitié des profits en plus redistribuée | 5,3 M | 30 % | 45 % | 103 |

Le scénario « fort » avec une pause de 10 ans sert de cas central : c'est à lui que se rapportent les tests de sensibilité ci-dessous. Les autres scénarios sont dans `data/modele_ia_scenarios.csv` : la demande élastique, le partage du travail et l'IA très rapide.

#### Ce qu'on en retient

1. **Le chômage vient du partage des gains, pas de la productivité.** Si les gains passent dans les prix, le secteur main absorbe les emplois perdus et le chômage ne bouge pas. La consommation réelle augmente beaucoup, puisque tout devient moins cher : c'est ce qu'a fait l'agriculture. Si les gains restent dans les marges, la part des salaires baisse, la dépense suit, puis l'emploi. C'est la leçon 2 de l'histoire, retrouvée par le calcul.
2. **La vitesse n'a pas de précédent.** Dans le scénario fort, l'emploi écran baisse d'environ 1,2 point de l'emploi total par an si les gains passent dans les prix, et de 3 points pendant une pause de 10 ans. Avec l'IA très forte, il baisse de 8 points par an. Le record historique est celui de l'exode rural : 0,8 point par an (1954–1964). Au-delà de ce rythme, l'histoire n'a jamais montré que les travailleurs pouvaient changer de secteur. Le modèle en tient compte dans la version étendue (voir « La reconversion » ci-dessous).
3. **Redistribuer une partie des profits aide peu.** Si la moitié des profits supplémentaires est redistribuée, le pic de chômage passe seulement de 35 % à 30 %. Ce qui compte, c'est que les gains arrivent aux ménages, par les prix ou par les salaires.
4. **La demande élastique ne sauve pas l'emploi pendant la pause** (scénario dans le CSV). Elle garde plus d'emplois devant un écran à terme, mais ne change pas la boucle du revenu.

#### Extensions : capital, énergie, reconversion, choc très rapide

- **Le capital.** On suppose que le rendement du patrimoine reste à son niveau de 2025 (environ 5,6 %). Le patrimoine suit alors les profits. Si les prix baissent, il reste à environ 6 années de revenu. Si les gains restent dans les marges, il monte vers 10 années, au-dessus du niveau d'avant 1914 : c'est le retour de la « société de patrimoines ». Le capital *physique* de l'IA reste petit en comparaison. Les centres de données coûtent environ 35 milliards d'euros par GW, puces comprises (Epoch AI 2026). Il faudrait de 5 à 45 milliards d'euros, contre 20 000 milliards de patrimoine national (INSEE). **La valeur du capital de l'IA viendrait des profits qu'il capte, pas des machines.**
- **L'énergie.** On suppose environ 0,1 kWh par heure de travail faite par l'IA, dans une fourchette de 0,005 à 1. C'est une construction de l'agent, fondée sur l'énergie par requête et par session d'agent ; elle est fragile. L'IA consommerait alors de 0,7 à 5,7 TWh par an, soit environ 1 % des 451 TWh d'électricité française. Les centres de données français consomment aujourd'hui de 5 à 10 TWh. RTE prévoit de 21 à 32 TWh en 2035, et ces centres serviront aussi des clients étrangers. **L'IA n'est pas une révolution énergétique : elle consomme un peu d'énergie, elle n'en apporte pas.** C'est la grande différence avec le charbon et le pétrole. L'énergie peut en revanche devenir une contrainte locale, à cause des réseaux.
- **La reconversion.** Les nouveaux postes du secteur main ne se remplissent qu'au rythme des départs à la retraite non remplacés dans le secteur écran (environ 330 000 par an), plus 250 000 changements de secteur au plus. Ce plafond correspond au record de l'exode rural, 0,8 point de l'emploi par an. Les autres actifs attendent au chômage. Avec un gain fort diffusé en 15 ans, ce plafond n'est jamais atteint. Avec un choc très rapide, il l'est.
- **Le choc très rapide : ×5 en 3 ans** (l'essentiel entre 2027 et 2029). Même si les prix baissent tout de suite, environ 3,5 millions de postes du secteur main restent vacants, faute de reconversion assez rapide. Le chômage monte à environ 19 % vers 2030, puis revient à son niveau de départ vers 2040. Si, en plus, les prix ne baissent qu'après 10 ans, le chômage reste autour de 40 % pendant près de dix ans. **Avec un choc très rapide, c'est la reconversion, et non plus seulement le partage des gains, qui fixe le chômage.**

| Gain \ durée de diffusion | 3 ans | 5 ans | 8 ans | 15 ans |
|---|---|---|---|---|
| ×3 | 1,6 M/an | 1,0 M/an | 0,65 M/an | 0,38 M/an |
| ×10 | 2,8 M/an | 1,7 M/an | 1,1 M/an | 0,65 M/an |
| ×30 | 3,3 M/an | 2,1 M/an | 1,3 M/an | 0,76 M/an |

*Plus forte baisse annuelle de l'emploi devant un écran, quand les prix baissent tout de suite. À comparer aux 330 000 départs à la retraite par an : au-dessus, ne pas remplacer ceux qui partent ne suffit plus, et il faut licencier. La charge de l'ajustement, elle, retombe sur les jeunes, qui ne trouvent plus de premier poste.*

#### Lire les paramètres : trois notions

- **La courbe en S.** Une technique se diffuse lentement au début (quelques pionniers), puis très vite (presque tout le monde s'y met), puis plafonne (il ne reste plus personne à convertir). Trois paramètres la décrivent :
  - le **gain maximal** fixe la hauteur du plateau ;
  - l'**année du milieu** fixe le moment où la montée est la plus raide ;
  - la **durée de diffusion** fixe le nombre d'années pour passer de 10 % à 90 % du chemin.
- **« Les prix baissent » (gains dans les prix).** Le service coûte moins cher à produire, et son prix baisse. Le client garde de l'argent pour d'autres achats, ce qui crée des emplois ailleurs. C'est ce qu'a fait l'agriculture : l'alimentation est passée d'environ un tiers du budget des ménages en 1950 à environ 15 % aujourd'hui *(à vérifier)*. L'argent libéré est parti vers la voiture, le logement, les loisirs, la santé.
- **« Les prix ne baissent pas » (gains captés) et la pause de 10 ans.** Si le prix ne baisse pas, l'entreprise garde la différence en bénéfices et licencie. Les licenciés consomment moins, et les propriétaires ne dépensent qu'une partie des bénéfices : la dépense baisse, puis l'emploi. À terme, la concurrence force les prix à baisser. La **pause** est ce délai. Le mot vient de la « pause d'Engels » : en Angleterre, environ de 1790 à 1840, la production a augmenté alors que les salaires ouvriers stagnaient (Allen). Le mécanisme diffère, puisque c'étaient alors les salaires qui ne suivaient pas, et non les prix. L'effet est le même : pendant longtemps, les gains ne vont pas à ceux qui travaillent et consomment. **C'est le paramètre le plus important du modèle, et le moins connu** : sans pause, le chômage ne bouge pas ; avec 5 ans, le pic atteint environ 20 % ; avec 20 ans, environ 35 %.

#### Qui porte l'ajustement ? Les départs, les licenciements, les jeunes

- **Le chiffre qui décide : les départs à la retraite.** Environ 330 000 personnes par an quittent les métiers devant un écran (une sur 42). Si l'emploi de ces métiers baisse moins vite que cela, il suffit de **ne pas remplacer ceux qui partent** : pas besoin de licencier. C'est ce qui s'est passé pendant l'exode rural : les parents restaient, les enfants partaient. Dans le scénario fort, la baisse maximale (environ 350 000 par an) est de cet ordre. Dans le scénario ×5 en 3 ans, elle est de 5 à 8 fois plus forte : il faut licencier en masse des gens en milieu de carrière.
- **Le prix caché du scénario doux : les jeunes.** Ne pas remplacer ceux qui partent signifie ne plus embaucher de débutants. Les premiers postes de juriste, de comptable ou de développeur disparaissent, alors qu'ils servaient aussi à apprendre le métier. La question devient moins « comment reformer les licenciés ? » que **« comment réorienter une génération, et vite ? »**. Cela concerne le système éducatif plus que la formation continue.
- **Ce que l'histoire dit de la reconversion des adultes.** Elle marche mal en moyenne. Après la désindustrialisation (Lorraine, Nord, 1975–1990), beaucoup d'ouvriers âgés sont passés par les préretraites ou le chômage de longue durée. Les études sur les licenciements économiques trouvent des pertes de salaire durables, de 15 à 25 % *(à vérifier)*. La reconversion marche mieux quand elle est liée à de vrais besoins d'employeurs : des formations courtes, faites avec des entreprises qui recrutent *(à vérifier)*.
- **La destination : le secteur main.** Le soin, le bâtiment et le commerce manquent déjà de bras, ce qui est une bonne nouvelle. Mais passer de comptable à aide-soignant change le métier, le statut et souvent le salaire, pas seulement les compétences. C'est sans doute le vrai blocage.

#### Les jeunes dans un scénario raisonnable : ×3 sur 5 ou 10 ans

*Discussion du 2026-11-25. Les prix baissent tout de suite ; calcul avec `scripts/modele_ia.py`. Les embauches de débutants sont égales aux départs à la retraite moins les postes perdus, et valent zéro si les pertes dépassent les départs.*

**×3 sur 10 ans (milieu en 2032) :**

| Année | Emplois écran | Postes perdus dans l'année | Départs à la retraite | Embauches de jeunes dans ces métiers |
|---|---|---|---|---|
| 2027 | 13,6 M | 100 000 | 327 000 | 223 000 (68 % de la normale) |
| 2029 | 13,3 M | 215 000 | 321 000 | 105 000 (33 %) |
| 2031 | 12,6 M | 376 000 | 309 000 | **0** |
| 2034 | 11,1 M | 502 000 | 277 000 | **0** |
| 2038 | 9,7 M | 232 000 | 237 000 | 5 000 (2 %) |
| 2040 | 9,5 M | 114 000 | 228 000 | 114 000 (50 %) |

1. **Pour les salariés en place, c'est presque indolore.** Le chômage ne bouge pas. Pendant environ 2031–2036, il faut quand même environ 200 000 changements de secteur par an, au-delà des départs : des licenciements ou des reconversions en milieu de carrière. Ce rythme reste sous le record de l'exode rural.
2. **Pour les jeunes, c'est un choc.** Pendant environ **8 ans (2031–2038), les métiers de bureau n'embauchent plus aucun débutant**. Il manque environ **3,5 millions de premières embauches** entre 2026 et 2050.
3. **Ensuite, les embauches reprennent, mais plus bas.** Les métiers de bureau se stabilisent vers 9,5 millions, au lieu de 13,8, et n'embauchent plus qu'environ 220 000 jeunes par an, au lieu de 330 000.

**×3 sur 5 ans (milieu en 2030)** donne le même schéma, plus concentré : 6 ans sans embauche (2029–2035), un chômage qui monte vers 11 % parce que la reconversion ne suit plus, et 2,3 millions d'embauches manquantes.

**Ce que cela veut dire pour une génération :**

- **L'ordre de grandeur.** Environ 750 000 à 800 000 jeunes entrent chaque année sur le marché du travail *(à vérifier)*. Environ 300 000, soit 4 sur 10, vont aujourd'hui vers un métier de bureau *(estimation grossière)*. Pendant 8 ans, ces 300 000 jeunes par an doivent aller ailleurs.
- **Les places existent, mais on forme pour les mauvais métiers.** Dans le modèle, le secteur main crée de 100 000 à 500 000 emplois par an, grâce à l'argent que les ménages économisent sur les services de bureau. Le problème n'est pas le nombre de postes : licences, masters et écoles de commerce préparent surtout au travail devant un écran.
- **La différence avec l'exode rural.** Les fils de paysans partaient vers mieux : un meilleur salaire, la ville, un statut. Ici, des diplômés iraient vers le soin, le bâtiment ou le commerce, souvent moins payés et moins considérés. Le risque est le **déclassement**, et le sentiment d'une promesse trahie par les études.
- **Le paradoxe de l'apprentissage.** Les postes de débutant servaient à former les experts de demain. Si personne n'entre pendant 8 ans, il manquera dans 10 à 15 ans des professionnels expérimentés, ceux qui savent juger le travail de l'IA.
- **Avec une pause de 10 ans, c'est pire.** Les embauches s'arrêtent dès 2027 et le chômage monte à 20–30 %. Derniers entrés, les jeunes sont les premiers exclus.

**En une phrase : dans un scénario raisonnable, l'IA ne licencie pas massivement, elle ferme la porte d'entrée.** L'ajustement se fait par les générations, comme pendant l'exode rural. Il passe donc d'abord par l'école et l'orientation, pas par la formation continue.

*Limites.* Le modèle traite le secteur écran comme un bloc. En réalité, de nouveaux métiers y apparaîtront, pour piloter et vérifier les systèmes d'IA, et certains débutants y entreront.

#### ×5 en 3 ans : plausible ?

*Discussion du 2026-11-25.* L'hypothèse de départ est que, vu les capacités des derniers modèles, on pourrait avoir ×5 en 3 ans.

- **×5 est plausible pour ce que les modèles savent faire** sur beaucoup de tâches d'écran.
- **En 3 ans, c'est très ambitieux pour ce que l'économie aura réellement adopté.** En 2025, 18 % des entreprises françaises utilisaient l'IA, souvent sur peu de tâches. Au Danemark, l'IA ne faisait gagner que 2,8 % des heures de travail (Humlum et Vestergaard 2025, avec des modèles moins bons que les actuels). Passer à ×5 sur tout le secteur supposerait de supprimer 80 % des heures de 14 millions de personnes en 3 ans.
- **Hypothèse la plus probable** : ×5 de **capacité technique** rapidement, mais une **diffusion** sur 5 à 10 ans. Ce qu'on ne sait pas, c'est jusqu'où les agents d'IA réduiront ce frein en s'intégrant directement aux outils existants. Le scénario ×5 en 3 ans reste utile comme cas extrême.

#### Les limites physiques et financières d'un choc très rapide

Calcul pour la France, avec ×5 en 3 ans. Vers 2030, l'IA ferait environ 44 milliards d'heures de travail par an, deux fois les heures de bureau actuelles, parce que la demande augmente quand les prix baissent. Ce sont des ordres de grandeur ; l'énergie par heure de travail est le chiffre le plus fragile.

| | Hypothèse centrale (0,1 kWh/h) | Hypothèse haute (1 kWh/h) |
|---|---|---|
| Électricité | ≈ 4 TWh/an, soit 1 % de la consommation française | ≈ 44 TWh/an, soit 10 % |
| Capacité de centres de données | ≈ 1 GW | ≈ 10 GW |
| Investissement initial (35 Md€/GW) | ≈ 35 Md€ | ≈ 350 Md€ |
| Coût annuel (puces renouvelées tous les 5 ans) | ≈ 8 Md€/an | ≈ 80 Md€/an |
| Salaires des emplois remplacés (6,4 M) | ≈ 300 Md€/an | ≈ 300 Md€/an |

1. **L'argent n'est pas une limite.** Même dans l'hypothèse haute, l'IA coûte environ 4 fois moins cher que le travail qu'elle remplace ; dans l'hypothèse centrale, 40 fois moins. Les prix actuels des agents, de quelques euros à quelques dizaines d'euros par heure de travail *(à vérifier)*, restent bien en dessous d'un salaire chargé d'environ 40 € de l'heure.
2. **L'électricité ne manque pas en quantité ; ce sont les raccordements qui coincent.** La France exporte beaucoup d'électricité (près de 90 TWh en 2024 *(à vérifier)*). La contrainte est le raccordement des centres de données au réseau : 5,8 GW sécurisés sur 28,6 GW demandés selon RTE, avec plusieurs années de délai.
3. **Les puces sont la vraie limite, surtout si tout le monde va vite en même temps.** Les grands groupes du numérique investissent environ 700 milliards de dollars en 2026, soit environ 18 GW de centres de données par an dans le monde.
   - Pour la France seule, 1 GW représente 5 % de cette production annuelle : c'est faisable. 10 GW en représentent la moitié : c'est impossible.
   - Pour tous les pays riches, avec très grossièrement 30 fois l'emploi de bureau français, il faudrait de 30 à 300 GW, soit de 2 à 15 ans de production mondiale.
4. **Une nuance qui joue dans l'autre sens.** L'énergie nécessaire par tâche d'IA baisse d'au moins 10 fois par an (Agence internationale de l'énergie, 2026). Si cela continue, les besoins de 2030 seraient bien plus faibles, et la limite des puces s'éloignerait d'autant. C'est le paramètre le plus incertain de tous.

**En une phrase : le goulet d'étranglement d'un choc rapide n'est ni l'argent ni l'énergie, mais les puces, les raccordements et, côté humain, la reconversion.**

#### Et dans un scénario raisonnable ? ×3 sur 10 ans

*Prix qui baissent tout de suite ; vers 2045, l'IA fait environ 27 milliards d'heures de travail par an.*

| | Hypothèse centrale (0,1 kWh/h) | Hypothèse haute (1 kWh/h) |
|---|---|---|
| Électricité | ≈ 3 TWh/an, soit 0,6 % de la consommation française | ≈ 27 TWh/an, soit 6 % |
| Centres de données | ≈ 0,6 GW | ≈ 6 GW |
| Investissement cumulé | ≈ 22 Md€, sur 15 ans | ≈ 220 Md€, sur 15 ans |

- **L'électricité tient** : même l'hypothèse haute reste dans la marge des exportations. RTE prévoit déjà de 21 à 32 TWh pour les centres de données en 2035.
- **Les raccordements tiennent** : de 0,6 à 6 GW, montés progressivement sur 10 à 15 ans, alors que 5,8 GW sont déjà sécurisés.
- **L'argent tient** : au plus environ 15 Md€ par an, un peu plus de 0,5 % du PIB, de l'ordre des 109 Md€ annoncés d'ici 2031.
- **Les GPU tiennent pour la France seule** : de 0,04 à 0,4 GW par an, soit 0,2 % à 2 % des environ 18 GW construits chaque année dans le monde.
- **Le seul point tendu : tous les pays riches à la fois.** En multipliant très grossièrement par 30, il faudrait de 1 à 12 GW par an. C'est confortable dans l'hypothèse centrale, mais jusqu'aux deux tiers de la production mondiale dans l'hypothèse haute. La baisse de l'énergie par tâche, environ 10 fois par an, rend cette hypothèse haute de moins en moins probable.

**En résumé : dans un scénario raisonnable, les limites physiques ne freinent pas.** Elles ne mordent que dans un choc très rapide et simultané partout. Ce sont alors les limites humaines qui comptent : la reconversion, les jeunes et le partage des gains.

#### Les limites aujourd'hui (fin 2026)

*De mémoire et d'après les sources de l'agent ; les points (à vérifier) demandent des sources récentes.*

**Les limites physiques et financières.** Elles pèsent surtout sur la course mondiale au calcul.

| Limite | Où ça coince |
|---|---|
| Les puces | L'assemblage avancé (chez TSMC) et la mémoire rapide (HBM), vendue d'avance sur de longues périodes *(à vérifier)*. La fabrication de pointe est concentrée à Taïwan : risque géopolitique, restrictions d'exportation. |
| L'électricité | Les raccordements (plusieurs années d'attente aux États-Unis, en Irlande, aux Pays-Bas), les transformateurs et les turbines à gaz en pénurie *(à vérifier)*. En France : 5,8 GW sécurisés sur 28,6 GW demandés. |
| L'argent | Environ 700 milliards de dollars d'investissement en 2026, de plus en plus financés par la dette. La limite n'est pas le coût face aux salaires, mais la patience des investisseurs : si les revenus tardent, l'investissement peut ralentir brutalement, comme en 2000. |

Ces limites se desserrent vite : à capacité égale, le prix d'usage des modèles baisse d'environ 10 fois par an, et l'énergie par tâche aussi.

**Les limites d'usage, qui freinent vraiment aujourd'hui.** Elles expliquent l'écart entre des modèles très capables et une adoption encore faible.

1. **La fiabilité sur les tâches longues.** Les modèles réussissent bien les tâches courtes, mais échouent encore souvent sur des tâches de plusieurs heures ou de plusieurs jours. La durée des tâches réussies une fois sur deux double environ tous les 7 mois (METR 2025 *(à vérifier)*). C'est rapide, mais la plupart des emplois sont faits de tâches longues et imbriquées.
2. **L'accès aux données et aux outils de l'entreprise** : logiciels anciens, données dispersées, confidentialité, sécurité.
3. **La réorganisation du travail.** Pour obtenir ×5, il faut redessiner les processus, les rôles et les contrats. Avec l'électricité, il a fallu reconstruire les usines autour des moteurs, et cela a pris des décennies.
4. **La responsabilité et la réglementation** : qui répond d'une erreur dans un acte juridique, un diagnostic, une comptabilité ? Le règlement européen sur l'IA, les ordres professionnels et les assurances freinent l'usage dans les métiers réglementés.

**En résumé.** Aujourd'hui, ce qui freine le plus est le côté usage : la fiabilité, l'intégration, la réorganisation et la responsabilité. Si l'adoption décollait d'un coup, les limites physiques prendraient le relais : l'assemblage des puces, la mémoire, les raccordements. L'argent n'est une limite que par la confiance des investisseurs.

#### Prochaines étapes pour le modèle

- **Séparer la capacité technique, qui progresse vite, de la diffusion**, freinée d'abord par l'organisation, puis par les puces et les réseaux. On pourrait ajouter un plafond : la capacité de calcul disponible chaque année limite la diffusion.
- **Ajouter le scénario où la robotique touche aussi le secteur main** : le refuge disparaît.
- **Ajouter un indicateur « embauches de jeunes dans les métiers de bureau »**, avec un panneau dans la figure : c'est sans doute la courbe la plus parlante pour un lecteur.
- **Faire vérifier les points *(à vérifier)*** par des sources récentes de 2026.
- Renommer les scénarios dans le texte comme dans la figure : « les prix baissent tout de suite / après 10 ans / ne baissent pas ».

#### Les limites du modèle

- **Le niveau du chômage n'est pas fiable, mais le sens de l'effet l'est.** Selon la part des profits qui revient en dépense et la durée de la pause, le pic de chômage du cas central va d'environ 15 % à 37 %. Pour comparer : de 1982 à 1990, la part des salaires a baissé de 9 points sans un tel effet sur le chômage, parce que l'investissement, les exportations et la politique monétaire ont compensé. Le modèle ignore ces trois amortisseurs, et il exagère donc l'effet.
- **Le secteur main n'est pas touché.** Si la robotique le touche aussi, le refuge disparaît. Ce scénario reste à ajouter.
- **Pas de salaires flexibles, pas d'État qui s'endette, pas d'étranger.** Les salaires horaires sont fixes, et la dépense autonome est constante.
- **La propriété du capital n'apparaît pas.** Qui reçoit les profits de l'IA, et dans quel pays, change beaucoup la boucle de la consommation.

## Partie III. Des futurs possibles

*À détailler plus tard.*

- Deux ou trois scénarios, et ce que l'histoire suggère pour chacun.

### Que peut faire l'État ?

*Discussion du 2026-11-25. Les chiffres marqués (à vérifier) sont de mémoire.*

Le modèle montre trois leviers qui décident de l'issue :
1. **la part des gains qui passe dans les prix** ;
2. **le délai avant que les prix baissent** (la pause) ;
3. **la vitesse de reconversion**, surtout celle des jeunes.

Chaque levier a des outils publics, et l'histoire en offre des précédents.

#### 1. Faire passer les gains dans les prix

**Le précédent historique.** La pause d'Engels ne s'est pas terminée toute seule. En Angleterre, l'abrogation des lois sur le blé (1846) a fait baisser le prix du pain, et les lois sur les usines ont limité la durée du travail. Aux États-Unis, la loi antitrust de 1890 a conduit au démantèlement de Standard Oil (1911). **La concurrence a été organisée par l'État.**

- **Ouvrir les professions réglementées.** C'est sans doute le levier le plus propre à la France, et le moins évident. Beaucoup de métiers de bureau sont protégés par des tarifs réglementés ou des monopoles : notaires, commissaires de justice, une partie de l'expertise-comptable, certains actes d'avocats. Si l'IA divise par 3 le temps d'un acte notarié mais que son tarif est fixé par décret, le gain ne peut pas passer dans le prix. Il faut revoir ces tarifs à mesure que la productivité monte.
- **Garder de la concurrence sur les modèles d'IA eux-mêmes**, pour que trois ou quatre fournisseurs ne captent pas les gains en amont :
  - soutenir les modèles ouverts et les acteurs européens ;
  - imposer la portabilité des données et l'interopérabilité ;
  - surveiller le cloud et les puces (l'Autorité de la concurrence s'y intéresse déjà *(à vérifier)*).
- **Surveiller les prix des services.** Si le prix des services de bureau ne baisse pas alors que l'IA se diffuse, c'est le signe d'une captation.
- **Une limite.** Une grande partie des profits de l'IA partirait vers des entreprises américaines, sur les prix desquelles la France n'a pas la main. C'est un argument pour agir au niveau européen (droit de la concurrence, règlement sur les marchés numériques).

#### 2. Si les gains sont captés quand même : les reprendre

- **Taxer la rente** : un impôt sur les profits exceptionnels, une taxe sur les services numériques, l'impôt minimum mondial de l'OCDE (15 %). Mais le modèle montre une limite : redistribuer la moitié des profits en plus ne réduit le pic de chômage que d'environ 5 points. Pour compenser, il faudrait redistribuer presque tout, et vite.
- **Prendre une part du capital** : un fonds souverain qui détient des parts des entreprises de l'IA et verse un dividende aux citoyens, comme en Alaska ou en Norvège. Le revenu suivrait alors le capital, au lieu de dépendre de l'emploi.
- **Partager le travail** (heures plus courtes) aide un peu dans le modèle. C'est ce qui a été fait historiquement, avec les heures divisées par deux depuis 1870, mais cela ne suffit pas seul.

#### 3. Réformer l'éducation vite

L'éducation est lente par nature : former un enseignant prend des années, un cursus dure de 3 à 5 ans. Certains leviers agissent pourtant en un ou deux ans.

**Les leviers rapides, de 1 à 3 ans :**

- **Déplacer les flux d'orientation.** Parcoursup et les capacités d'accueil se décident chaque année. On peut ouvrir massivement des places dans les écoles d'infirmiers, les BTS techniques, l'apprentissage dans le bâtiment et la rénovation énergétique, et réduire certaines filières tournées vers le bureau. Précédent : la réforme de l'apprentissage de 2018 a fait passer le nombre d'apprentis d'environ 300 000 à plus de 800 000 par an en cinq ans, grâce à de grosses aides par contrat *(à vérifier)*. Un flux de jeunes peut donc basculer vite quand on y met de l'argent.
- **Rendre attractifs les métiers du secteur main.** C'est le vrai verrou : un diplômé n'ira pas vers un métier moins payé et moins considéré. Or l'État finance déjà directement une grande partie du soin (hôpitaux, maisons de retraite, aide à domicile). Il peut augmenter ces salaires lui-même, en les finançant par les gains de l'IA. **Les deux questions se rejoignent : taxer la rente de l'IA pour mieux payer les métiers où les jeunes doivent aller.**
- **Garder des postes de débutant dans les métiers de bureau.** C'est la réponse au paradoxe de l'apprentissage : des contrats subventionnés de type internat ou apprentissage dans le droit, la comptabilité ou l'informatique, comme l'internat forme les médecins. Le but est de garder une filière d'experts capables de juger le travail de l'IA dans 15 ans.

**Les leviers plus lents, de 5 à 10 ans :**

- **Changer ce qu'on enseigne** : moins d'exercices que l'IA fait déjà, plus de jugement, d'écriture, de raisonnement et de mathématiques, pour savoir si un résultat est juste. Et des compétences pratiques mieux valorisées.
- **Pour les adultes :**
  - le chômage partiel de longue durée, sur le modèle allemand ;
  - une assurance salaire, qui compense en partie la perte quand on se reconvertit vers un métier moins payé ;
  - des formations liées à des employeurs qui recrutent, qui marchent mieux que les formations générales *(à vérifier)*.

#### 4. Mesurer tôt pour réagir vite

Les dégâts viennent du délai. Il faut donc des indicateurs d'alerte, suivis chaque trimestre :
- **les embauches de débutants dans les métiers de bureau** (Dares, Apec) : c'est le signal le plus précoce ;
- **les prix des services de bureau** (INSEE) : est-ce qu'ils baissent ?
- **la part des salaires** dans la valeur ajoutée.

#### En résumé

| Levier du modèle | Action de l'État | Précédent |
|---|---|---|
| Les gains passent dans les prix | Concurrence, ouverture des professions réglementées, action européenne | Lois sur le blé (1846), antitrust (1890–1911) |
| La pause dure moins longtemps | Indicateurs d'alerte, action rapide | — |
| Les gains captés reviennent aux ménages | Taxe sur la rente, fonds souverain | Impôt sur le revenu (1913), fonds norvégien |
| La reconversion des jeunes | Flux d'orientation, salaires du soin, postes de débutant | Apprentissage 2018 |

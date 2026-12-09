# Manuscrit 2 — Qui profitera de l'IA ?

*Titre depuis le 2026-12-09 (avant : « Un modèle simple du choc de l'IA »). Sous-titre : Un modèle simple de l'économie française, 2025–2050.*

*Plan de travail. Décisions du 2026-11-29 : le projet devient deux manuscrits indépendants (voir l'index `plan.md`). Celui-ci présente le modèle ; le document de référence, avec équations, paramètres, figures et limites, est `modele-ia.tex` (PDF : `build/modele-ia.pdf`). Le récit historique est dans le manuscrit 1 (`plan-histoire.md`).*

## Ce qui doit changer pour qu'il tienne seul

- **Reprendre un peu d'histoire, en deux pages** : « Ce que l'histoire apprend aux paramètres », avec un renvoi au manuscrit 1.
  - la pause d'Engels (environ 50 ans *(à vérifier)*) pour le retard des prix ;
  - l'exode rural (0,8 point de l'emploi par an, 1954–1964) pour le plafond de reconversion ;
  - l'effet Baumol pour les prix relatifs des services ;
  - les heures divisées par deux depuis 1870, pour le partage du travail.
- **Rappeler la grille en une page** : production → revenu → dépense, et la précaution volume / valeur (ci-dessous).
- **Y intégrer l'ancienne partie III** (« Que peut faire l'État ? ») : ce sont les leviers que le modèle teste.
- **Y intégrer la note 04** (`site/notes/04-jeunes-superieur-et-recherche.md`, brouillon non publié) : les jeunes, le supérieur et la recherche.
- **Puiser dans `plan-societe-et-fractures.md`**, parties II et III, pour les questions de société : l'entrée dans le métier, qui décide du travail, qui a droit à quelqu'un qui l'écoute, qui a les moyens de savoir.

## Stabiliser le modèle avant d'écrire (proposition du 2026-11-29, faite le 2026-12-05)

*Décision : on stabilise le modèle avant d'écrire le manuscrit 2, en le gardant simple. Sinon, chaque changement du modèle obligerait à reprendre les chiffres du texte. Fait le 2026-12-05 sur la branche `modele-stabilisation` (voir « État au 2026-12-05 » à la fin de cette section). Pas de tag Git.*

**État actuel** (`scripts/modele_ia.py`, environ 400 lignes, France 2025–2050, résolu année par année)
- **Deux secteurs.**
  - Le secteur écran représente 47 % des emplois. Sa productivité suit une courbe en S, réglée par le gain final, l'année où la moitié du gain est atteinte, et la durée de diffusion.
  - Le secteur main n'est pas touché.
- **Un mécanisme par maillon de la grille.**
  - Les prix : une part des gains passe dans les prix, après un retard (la « pause »).
  - L'emploi : la demande ne se déplace que peu vers ce qui devient moins cher (élasticité de 0,4).
  - Le revenu et la dépense : la boucle de la consommation. Les salaires sont dépensés à 90 %, les profits à 60 %.
- **Extensions** :
  - le patrimoine suit les profits ;
  - une part des profits part à l'étranger (la fuite) ;
  - l'énergie et le coût de l'IA par heure de travail ;
  - la reconversion, plafonnée au rythme de l'exode rural ;
  - les embauches de débutants.
- **14 scénarios**, avec des tableaux de sensibilité et deux figures produits par le script.
- **Le sens des effets est robuste.** Le chômage vient du partage des gains, et l'IA ferme d'abord la porte d'entrée aux débutants. Les niveaux sont exagérés, et c'est voulu : il n'y a ni investissement, ni exportations, ni politique monétaire pour amortir le choc.

**À faire : de la cohérence, sans nouveau mécanisme**
1. **Moins de scénarios, et les mêmes noms partout.**
   - 5 scénarios principaux, avec les noms de la figure :
     - sans IA ;
     - gain fort, les prix baissent tout de suite ;
     - gain fort, les prix baissent après 10 ans ;
     - gain fort, les prix ne baissent pas ;
     - ×5 en 3 ans, les prix baissent tout de suite.
   - Les autres deviennent des variantes, dans les tableaux de sensibilité : prudent, redistribution, fuite, partage du travail, demande élastique.
   - Corriger une incohérence : le scénario « très rapide, pause d'Engels » utilise un gain ×10, alors que le texte parle de ×5.
2. **Corriger la boucle pendant la reconversion.** Les personnes qui attendent au chômage gardent leur salaire dans la dépense. Le modèle sous-estime donc l'effet en chaîne du choc très rapide. Il suffit de refaire le calcul de la dépense une fois de plus.
3. **Une seule définition du secteur écran.** Le modèle retient 47 %, le manuscrit 1 dit 58 % d'emplois de bureau (ISCO 1-4). Proposition : 47 % pour la part *exposée* à l'IA, avec une source, et une phrase qui explique l'écart.
4. **Les tableaux « limites physiques » produits par le script** (`tab_*.tex`). Ils sont encore à l'ancien coût de 35 Md€ par GW (voir plus bas).
5. **Sourcer ou retirer les chiffres marqués *(à vérifier)*** :
   - le coût du travail, 40 €/h (`SALAIRE_CHARGE`) ;
   - la durée de la pause d'Engels : la caler sur le manuscrit 1 (Allen : cœur de la pause 1800–1830, soit 30 à 40 ans, pas 50) ;
   - le nombre de jeunes qui entrent chaque année sur le marché du travail ;
   - les autres points marqués dans ce fichier.

**On ne fait pas, pour rester simple**
- **La robotique** dans le secteur main : elle est citée comme une limite.
- **Le plafond de calcul**, et la séparation entre la capacité technique et la diffusion. La courbe en S représente la diffusion dans les organisations, et le modèle suppose que la capacité technique est déjà là. Ce qui freine (les puces, les raccordements, l'organisation) reste dans le texte.
- **Les amortisseurs** (investissement, exportations, politique monétaire). Le modèle se présente comme « sans amortisseurs » : il montre le sens des effets, pas leur niveau.

**Pour figer le modèle**
- un seul fichier de sorties cité par le texte ;
- un test : sans IA, le chômage reste à 7,7 % ;
- la mise à jour de `modele-ia.tex` et de ce plan.

**État au 2026-12-05** (branche `modele-stabilisation`)
1. Fait. `PRINCIPAUX` (5 scénarios, noms de la figure) et `VARIANTES` dans le script ; le ×10 disparaît ; `tab_modele_resultats.tex` est en deux blocs.
2. Fait. Les personnes en attente touchent l'allocation au lieu du salaire ; la dépense est recalculée par point fixe (fonction `resoudre`). Le pic du choc ×5 passe de 19 à 20,4 % ; les autres scénarios ne bougent pas.
3. En partie. 47 % = part *exposée*, 58,3 % = ISCO 1-4 (Eurostat 2025) : l'écart est expliqué au chapitre « Le point de départ ». La source précise de 47 % reste à trouver (`\afaire`).
4. Rien à faire : les tableaux sont déjà à 29 Md€ par GW (Epoch 2026).
5. Les chiffres non sourcés sont marqués `\afaire` dans le texte.
- Test ajouté : sans IA, le chômage reste à 7,7 % toutes les années (assertion dans `main()`).
- Nouveau tableau `tab_modele_pas_a_pas.tex` : le cas central suivi en 2025, 2032 et 2040.

## Le document pédagogique (`modele-ia.tex`, décembre 2026)

*Décision du 2026-12-05 : `modele-ia.tex` devient une explication du modèle pour un public non averti, qui va jusque dans les formules, en style magazine (La Recherche) comme le manuscrit 1. Pas de chapitre pilote.*

- **Forme** : un `report`, un fichier par chapitre dans `modele/`, avec les macros communes de `editorial.tex` (chapeau, encadrés, plus un encadré « Pas à pas » pour dériver une formule sur un exemple chiffré).
- **Pour chaque mécanisme** : l'idée en mots, un exemple chiffré (le fil rouge : une économie de 100 actifs), la formule avec chaque symbole expliqué, ce qu'elle implique, et le lien vers le code.
- **Chapitres** : introduction et carte du modèle ; le point de départ ; la production (courbe en S) ; les prix ; l'emploi (CES) ; la boucle de la consommation ; la reconversion et les jeunes ; le patrimoine, l'énergie et le coût ; quatre scénarios possibles (`modele/08-scenarios.tex`) ; ce que le modèle ne fait pas (`modele/09-limites.tex`). **Annexes** : toutes les équations, les paramètres et leurs sources, les symboles (l'annexe « du texte au code » prévue n'a pas été écrite).
- **Notations sans doublon** (glossaire, `modele/glossaire.tex`) : $\gamma$ pour le gain maximal, $\Delta$ pour la durée de diffusion, $Z$ pour la dépense autonome, $\mu$ pour le taux d'utilisation (et non $\upsilon$, trop proche de $v$), $I_{\mathrm{GW}}$ et $A_{\mathrm{GW}}$ pour l'investissement et le coût annuel par GW (et non $c_K$, $c_A$, trop proches de $c_k$).
- **Figures pédagogiques** (`figures/modele/`) : la carte du modèle, les courbes en S, le partage de la dépense, la boucle de la consommation.

Le manuscrit est rédigé : 10 chapitres et 3 annexes (`modele-ia.tex`). Le sommaire provisoire plus bas et les sections « Un modèle simple pour anticiper le choc » et suivantes sont **historiques** : ils décrivent le premier essai du modèle (scénarios « fort », ×5 en 3 ans, cas central « prix après 10 ans »), dont les chiffres ne sont plus ceux du livre.

## Quatre futurs possibles (décision du 2026-12-09)

*Discussion : `propositions-scenarios.md`, section « Décisions du 9 décembre 2026 ».*

*Réalisé autrement que prévu (état au 2026-12-09) :*

- **Pas de nouveau chapitre** : `modele/08-scenarios.tex` a été réécrit en « Quatre scénarios possibles ». Il croise le partage (partagés ou captés) et la vitesse (lent ou rapide), avec un gain ×3 partout, teste les leviers de l'État sur « lent, captés », donne la sensibilité et le test des amortisseurs. Les limites restent `modele/09-limites.tex`. Il n'y a pas de chapitre « tests de mécanisme ».
- **Dans le script** : les anciennes listes `PRINCIPAUX` et `VARIANTES` ont disparu ; `FUTURS`, `LEVIERS`, `SENSIBILITE` et le paramètre de test `kappa` (0 partout, `KAPPA_AMORTI = 5` pour le test des amortisseurs). Le fil rouge « lent, captés » donne les valeurs par défaut de `scenario()`. `ecrire_futurs` écrit `tab_modele_futurs.tex` et `tab_modele_politique.tex` ; les figures lisent `fig_modele_ia.csv`, `fig_modele_ia_ext.csv` et `fig_modele_ia_prix.csv`.
- **Fait** : `site/modele/modele.js` reprend `FUTURS`, `LEVIERS`, `kappa` et les nouvelles valeurs par défaut ; `test_modele.mjs` passe.
- **À faire** :
  - caler $\kappa$ ;
  - comparer la fuite des futurs captés (environ 4 points de valeur ajoutée) aux dépenses de logiciels et de cloud.

## Le sommaire (provisoire, historique)

*Sommaire d'avant la rédaction. Le sommaire réel est celui de `modele-ia.tex` (voir « Le document pédagogique » ci-dessus).*

1. **Introduction** : une moitié des emplois devant un écran, et une technique qui rend ce travail bon marché.
2. **Ce que l'histoire apprend aux paramètres** : un rappel de la grille, et les précédents (Engels, l'exode rural, Baumol). Renvoi au manuscrit 1.
3. **Un modèle simple** : deux secteurs, cinq mécanismes, les paramètres.
4. **Les scénarios et les résultats** : le partage des gains décide du chômage ; la fuite des profits.
5. **Capital, énergie, reconversion, choc très rapide** : les limites physiques, financières et humaines.
6. **Qui porte l'ajustement ?** Les départs, les licenciements, les jeunes (avec la note 04).
7. **Les limites de l'IA aujourd'hui.**
8. **Que peut faire l'État ?** Les prix, la rente, l'éducation, les indicateurs d'alerte.
9. **Conclusion** : quelques futurs possibles, et ce que le modèle ne dit pas.

## Une précaution : le volume et la valeur

Si l'IA rend un service dix fois moins cher, on peut en consommer beaucoup plus sans que le PIB nominal augmente d'autant. Les gains apparaissent alors dans les prix relatifs, et peu dans les dépenses. De même, une IA qui automatise 30 % des tâches d'un métier ne supprime pas nécessairement 30 % des emplois de ce métier.

## Ce que l'IA change

*À détailler plus tard.*

- L'IA touche le travail de bureau et le travail intellectuel, y compris en science et en mathématiques.
- Un modèle simple : combien d'emplois, qui les occupe, et qui consomme si les revenus du travail baissent (voir ci-dessous).

### Un modèle simple pour anticiper le choc

*Section historique : le premier essai du modèle (novembre et début décembre 2026). Les scénarios, les paramètres par défaut et les chiffres ci-dessous ne sont plus ceux du livre : voir `modele-ia.tex` et les tableaux `data/tab_modele_*.tex` produits par le script.*

*Document complet, avec équations, paramètres, figures et limites : `modele-ia.tex` (PDF : `build/modele-ia.pdf`). Premier essai. Script : `scripts/modele_ia.py` ; sorties : `data/modele_ia_scenarios.csv` (et l'extrait `data/fig_modele_ia.csv`) ; sources des paramètres : `modele-ia-sources.md`.*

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
| Fuite : part des profits en plus qui part à l'étranger | 0 ; 0,25 (de 0,1 à 0,5) | 83 % des dépenses de cloud et logiciels des entreprises vont à des fournisseurs américains (Asterès/Cigref 2025). Mais la fuite porte sur les profits, pas sur la dépense : 0,25 est un jugement |
| Baisse de l'électricité par heure faite par l'IA | 10 % par an (de 0 à 30 %) | L'AIE observe au moins ×10 par an par tâche, mais les tâches s'alourdissent : hypothèse |

#### Les résultats

| Scénario | Emplois écran en 2045 | Pic de chômage | Part des salaires (minimum) | Consommation réelle en 2045 (2025 = 100) |
|---|---|---|---|---|
| Sans IA | 13,8 M | 7,7 % | 65 % | 100 |
| Prudent, gains dans les prix | 12,4 M | 7,7 % | 65 % | 116 |
| Prudent, pause de 10 ans | 11,5 M | environ 16 % | 59 % | 107 |
| Fort, gains dans les prix | 9,4 M | 7,7 % | 65 % | 151 |
| Fort, pause de 10 ans | 7,2 M | environ 28 % | 50 % | 118 |
| Fort, pause de 10 ans, 25 % des profits en plus à l'étranger | 7,0 M | environ 31 % | 50 % | 115 |
| Fort, gains captés pour de bon | 5,0 M | 35 %, et il monte encore en 2050 | 45 % | 83 |
| Fort, gains captés, la moitié des profits en plus redistribuée | 5,3 M | 30 % | 45 % | 103 |
| Fort, gains captés, 25 % des profits en plus à l'étranger | 4,6 M | 39 %, et il monte encore en 2050 | 45 % | 81 |

Le scénario « fort » avec une pause de 10 ans sert de cas central : c'est à lui que se rapportent les tests de sensibilité ci-dessous. Les autres scénarios sont dans `data/modele_ia_scenarios.csv` : la demande élastique, le partage du travail et l'IA très rapide.

#### Ce qu'on en retient

1. **Le chômage vient du partage des gains, pas de la productivité.** Si les gains passent dans les prix, le secteur main absorbe les emplois perdus et le chômage ne bouge pas. La consommation réelle augmente beaucoup, puisque tout devient moins cher : c'est ce qu'a fait l'agriculture. Si les gains restent dans les marges, la part des salaires baisse, la dépense suit, puis l'emploi. C'est la leçon 2 de l'histoire, retrouvée par le calcul.
2. **La vitesse n'a pas de précédent.** Dans le scénario fort, l'emploi écran baisse d'environ 1,2 point de l'emploi total par an si les gains passent dans les prix, et de 3 points pendant une pause de 10 ans. Avec l'IA très forte, il baisse de 8 points par an. Le record historique est celui de l'exode rural : 0,8 point par an (1954–1964). Au-delà de ce rythme, l'histoire n'a jamais montré que les travailleurs pouvaient changer de secteur. Le modèle en tient compte dans la version étendue (voir « La reconversion » ci-dessous).
3. **Redistribuer une partie des profits aide peu.** Si la moitié des profits supplémentaires est redistribuée, le pic de chômage passe seulement de 35 % à 30 %. Ce qui compte, c'est que les gains arrivent aux ménages, par les prix ou par les salaires.
4. **Les profits partis à l'étranger aggravent la boucle.** Ils ne sont ni dépensés en France ni redistribuables, et ils n'entrent pas dans le patrimoine national. Avec 25 % de fuite, le pic de chômage passe d'environ 28 à 31 % avec la pause, et de 35 à 39 % si les prix ne baissent jamais.
5. **La demande élastique ne sauve pas l'emploi pendant la pause** (scénario dans le CSV). Elle garde plus d'emplois devant un écran à terme, mais ne change pas la boucle du revenu.

#### Extensions : capital, énergie, reconversion, choc très rapide

- **Le capital.** On suppose que le rendement du patrimoine reste à son niveau de 2025 (environ 5,6 %). Le patrimoine suit alors les profits. Si les prix baissent, il reste à environ 6 années de revenu. Si les gains restent dans les marges, il monte vers 10 années, au-dessus du niveau d'avant 1914 : c'est le retour de la « société de patrimoines ». Le capital *physique* de l'IA reste petit en comparaison. Les centres de données coûtent environ 29 milliards d'euros par GW de puissance de site, puces comprises (Epoch AI 2026, converti à 1,13 $/€). Il faudrait quelques milliards à quelques dizaines de milliards d'euros, contre 20 000 milliards de patrimoine national (INSEE). L'IA coûte environ 0,15 € par heure de travail faite (de 0,01 à 1,5 €), contre environ 40 € pour un salarié. **La valeur du capital de l'IA viendrait des profits qu'il capte, pas des machines.**
- **L'énergie.** On suppose environ 0,1 kWh par heure de travail faite par l'IA, dans une fourchette de 0,005 à 1. C'est une construction de l'agent, fondée sur l'énergie par requête et par session d'agent ; elle est fragile. Sans baisse de ce chiffre, l'IA consommerait de 0,7 à 5,7 TWh par an, soit environ 1 % des 451 TWh d'électricité française. Avec une baisse de 10 % par an, l'hypothèse désormais retenue, elle consommerait moins de 0,5 TWh, sauf en cas de choc très rapide (environ 2 TWh). Les centres de données français consomment aujourd'hui de 5 à 10 TWh. RTE prévoit de 21 à 32 TWh en 2035, et ces centres serviront aussi des clients étrangers. **L'IA n'est pas une révolution énergétique : elle consomme un peu d'énergie, elle n'en apporte pas.** C'est la grande différence avec le charbon et le pétrole. L'énergie peut en revanche devenir une contrainte locale, à cause des réseaux.
- **La reconversion.** Les nouveaux postes du secteur main ne se remplissent qu'au rythme des départs à la retraite non remplacés dans le secteur écran (environ 330 000 par an), plus 250 000 changements de secteur au plus. Ce plafond correspond au record de l'exode rural, 0,8 point de l'emploi par an. Les autres actifs attendent au chômage. Avec un gain fort diffusé en 15 ans, ce plafond n'est jamais atteint. Avec un choc très rapide, il l'est.
- **Le choc très rapide : ×5 en 3 ans** (l'essentiel entre 2027 et 2029). Même si les prix baissent tout de suite, environ 3,5 millions de postes du secteur main restent vacants, faute de reconversion assez rapide. Le chômage monte à environ 19 % vers 2030, puis revient à son niveau de départ vers 2045. Si, en plus, les prix ne baissent qu'après 10 ans, le chômage reste autour de 40 % pendant près de dix ans. **Avec un choc très rapide, c'est la reconversion, et non plus seulement le partage des gains, qui fixe le chômage.**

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

*Les deux tableaux ci-dessous ont été calculés avec l'ancienne valeur (35 Md€/GW) et sans baisse des kWh par heure. Le modèle utilise désormais 29 Md€/GW et une baisse de 10 % par an : voir `modele-ia.tex`.*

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
- **Faire vérifier les points *(à vérifier)*** par des sources récentes de 2026.
- Renommer les scénarios dans le texte comme dans la figure : « les prix baissent tout de suite / après 10 ans / ne baissent pas ».

#### Les limites du modèle

- **Le niveau du chômage n'est pas fiable, mais le sens de l'effet l'est.** Selon la part des profits qui revient en dépense et la durée de la pause, le pic de chômage du cas central va d'environ 15 % à 37 %. Pour comparer : de 1982 à 1990, la part des salaires a baissé de 9 points sans un tel effet sur le chômage, parce que l'investissement, les exportations et la politique monétaire ont compensé. Le modèle ignore ces trois amortisseurs, et il exagère donc l'effet.
- **Le secteur main n'est pas touché.** Si la robotique le touche aussi, le refuge disparaît. Ce scénario reste à ajouter.
- **Pas de salaires flexibles, pas d'État qui s'endette, pas d'étranger.** Les salaires horaires sont fixes, et la dépense autonome est constante.
- **La propriété du capital n'est qu'un paramètre.** La part des profits qui part à l'étranger (la fuite) est fixée, sans dynamique de concurrence ni de prix des fournisseurs.

## Des futurs possibles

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

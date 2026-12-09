# Propositions de scénarios pour le modèle de l'IA

*Nicolas Brosse · version du 8 décembre 2026. Document de travail : il prépare la phase « scénarios » du manuscrit 2 (`modele-ia.tex`). Les chiffres viennent de `scripts/modele_ia.py`, sans modification du modèle. Ce sont des premiers essais, à reprendre dans le script si les scénarios sont retenus.*

## Décisions du 9 décembre 2026 (faites dans le manuscrit 2, chapitre « Quatre futurs possibles »)

*Les décisions ci-dessous remplacent les propositions qui suivent quand elles diffèrent. Chiffres : `data/tab_modele_futurs.tex` et `data/tab_modele_politique.tex`.*

- **Un croisement propre.** Chaque axe est défini une seule fois, avec un gain ×3 partout.
  - Partagés : $R$ = 2, $\theta$ = 1, $f$ = 0. $R$ = 0 est écarté : il donne un chômage nul par construction.
  - Captés : $R$ = 10, $\theta$ = 0,5, $f$ = 0,25. $f$ = 0,5 supposerait que les plateformes captent la moitié des marges.
  - Lent : $t_m$ = 2035, $\Delta$ = 20. Rapide : $t_m$ = 2029, $\Delta$ = 5.
- **Pas de scénario « borne ».** Le ×5 en 3 ans et l'ancienne tempête D disparaissent des futurs ; « rapide, captés » joue le rôle de la tempête.
- **Pas d'extension F dans le modèle.** Les limites sont énoncées et appuyées sur un test ($\kappa$ = 5, paramètre `kappa`) : les pics baissent d'un sixième à près de moitié, et l'ordre des futurs ne change pas.
- **Le scénario de politique est appliqué à « lent, captés »**, levier par levier. La concurrence fait l'essentiel, surtout en faisant passer *tout* le gain dans les prix ($\theta$ = 1), plus qu'en raccourcissant la pause.
- **E (les robots dans le secteur main)** : plus tard, cité comme limite.
- **Le site** (`site/modele/modele.js`) n'est pas encore mis à jour : son test échoue sur les nouveaux noms de scénarios.

## Le constat de départ

Les scénarios actuels du chapitre 8 sont des **tests de mécanisme**. Chacun change un ou deux paramètres par rapport au cas central, pour qu'on puisse attribuer chaque écart à une cause. C'est le bon choix pour expliquer le modèle, mais ce ne sont pas encore des **futurs possibles**. Un lecteur ne peut pas se dire « voilà le monde dans lequel on entre ». Par exemple, « prix jamais » n'a pas de fuite, et « ×5 en 3 ans » n'a pas de pause.

Le manuscrit lui-même indique comment construire de vrais scénarios. Deux mécanismes décident de l'issue :

1. **le partage des gains** (le retard $R$, la part $\theta$ qui passe dans les prix, la fuite $f$), qui fait tourner la boucle de la consommation ;
2. **la vitesse du choc** (le gain $\gamma$, la diffusion $t_m$ et $\Delta$), confrontée à la vitesse de reconversion $\rho$.

Je propose donc de croiser ces deux axes. Cela donne quatre scénarios cohérents, plus un scénario de politique et deux tests des hypothèses cachées du modèle. Chaque scénario a un récit, une valeur pour chaque paramètre, un précédent historique tiré du manuscrit 1, et des signaux qui permettent de le reconnaître (chapitre 9).

## Les quatre scénarios du croisement

|  | **Gains partagés** (prix ou salaires) | **Gains captés** (marges, étranger) |
|---|---|---|
| **Diffusion lente** | A. La diffusion tranquille | B. La rente des plateformes |
| **Choc rapide** | C. Le choc de reconversion | D. La tempête |

Premiers résultats (le scénario « sans IA » est indiqué pour comparaison) :

| Scénario | Paramètres | Pic de chômage | Part des salaires (minimum) | Consommation réelle 2045 | Patrimoine 2045 (années) | Années sans embauche de débutants |
|---|---|---|---|---|---|---|
| Sans IA | — | 7,7 % | 65 % | 100 | 6,2 | 0 |
| A. Diffusion tranquille | ×2, $t_m$ = 2035, $\Delta$ = 20 ans, $R$ = 0 | 7,7 % | 65 % | 128 | 6,2 | 0 |
| A′. idem, pause de 3 ans | idem, $R$ = 3 | 11,9 % (2038) | 62 % | 123 | 6,5 | 0 |
| B. La rente des plateformes | ×3, $R$ = 10, $\theta$ = 0,5, $f$ = 0,5 | 36,8 % (2040) | 48 % | 95 | 7,5 | 15 |
| C. Le choc de reconversion | ×5 en 3 ans, $R$ = 0 | 20,4 % (2031) | 65 % | 177 | 6,2 | 5 |
| C′. idem, reconversion doublée | idem, $\rho$ = 500 000 par an | 17,6 % (2030) | 65 % | 177 | 6,2 | 5 |
| D. La tempête | ×5 en 3 ans, $R$ = 10, $f$ = 0,25 | 45,2 % (2035) | 41 % | 159 | 6,2 | 7 |

### A. La diffusion tranquille

**Le récit.** L'IA s'installe comme l'informatique dans les années 1990 : vite dans quelques métiers, lentement dans les organisations. Le gain est réel, mais modéré (×2), et il faut vingt ans pour passer de 10 à 90 % de la diffusion. La concurrence entre fournisseurs et entre cabinets fait baisser les prix au fur et à mesure.

**Pourquoi il est pertinent.** C'est le scénario le plus proche des données disponibles aujourd'hui : 18 % des entreprises françaises utilisent l'IA en 2025, et les premiers effets mesurés sur les salaires et les heures sont faibles (Humlum et Vestergaard 2025). Les estimations macroéconomiques prudentes (Aghion et Bunel 2024) se situent entre ×1,4 et ×2. Il faut un scénario dans lequel « tout se passe bien », pour que les autres aient un point de comparaison crédible.

**Ce qu'il apprend.** Même dans ce cas, l'emploi devant un écran baisse de 13,8 à 11,3 millions en 2045. Le déplacement se fait par les départs à la retraite non remplacés, sans chômage. La variante A′ montre que ce calme est fragile : **une pause de trois ans seulement suffit à faire monter le chômage à 11,9 %**. C'est la leçon la plus utile pour la politique : la vitesse à laquelle les prix suivent compte plus que la puissance de l'IA.

**Précédent historique.** Les Trente Glorieuses (manuscrit 1, chapitre 6) : la productivité est multipliée par 3,5, la part des salaires reste stable et les gains sont partagés.

**Signaux.** Les prix des services aux entreprises baissent ; la part des salaires reste stable ; les embauches de débutants se maintiennent.

### B. La rente des plateformes

**Le récit.** L'IA est forte (×3), mais elle est fournie par quelques acteurs, surtout étrangers. Ils facturent cher, et la moitié seulement du gain finit par passer dans les prix ($\theta$ = 0,5), au bout de dix ans. La moitié des profits supplémentaires part à l'étranger ($f$ = 0,5).

**Pourquoi il est pertinent.** C'est le scénario propre à la France et à l'Europe. 83 % des dépenses de cloud et de logiciels des entreprises françaises vont à des fournisseurs américains (Asterès 2025). Le chapitre 9 reconnaît que la fuite est « un paramètre unique » alors que c'est précisément ce qui se discute : un oligopole la ferait monter. Ce scénario donne un visage à la trajectoire « concentration du revenu et du pouvoir » du plan `plan-societe-et-fractures.md`.

**Ce qu'il apprend.** C'est le pire des scénarios lents : le chômage culmine à 36,8 % et la consommation réelle de 2045 reste **sous son niveau de 2025** (95), alors que l'économie produit trois fois plus par heure devant un écran. Le patrimoine national monte moins que dans « prix jamais » (7,5 contre 9,7 années) : une partie du gain finit dans les prix, et la moitié des profits supplémentaires ne compte pas dans le patrimoine français. La rente existe, mais elle profite surtout à l'étranger.

**Précédent historique.** La pause d'Engels de la révolution industrielle anglaise (manuscrit 1, chapitre 4). Il faut toutefois y ajouter une dimension que l'histoire n'avait pas : la rente sort du pays.

**Signaux.** Des marges élevées chez les fournisseurs d'IA ; des prix des services écran qui ne baissent pas ; une part croissante des dépenses informatiques versée à l'étranger.

### C. Le choc de reconversion

**Le récit.** Les agents d'IA arrivent vite : l'essentiel d'un gain ×5 se diffuse entre 2027 et 2029. La concurrence fait baisser les prix tout de suite. Le problème n'est donc pas le partage, mais le rythme : il faut licencier en milieu de carrière, et les personnes ne se reconvertissent pas assez vite.

**Pourquoi il est pertinent.** Ce scénario reprend ce qu'annoncent une partie des laboratoires d'IA, et c'est le seul dans lequel le chômage vient **de la vitesse et non du partage**. Il pose la question de l'éducation et de la formation, que le chapitre 6 du manuscrit traite déjà (les jeunes, les départs à la retraite).

**Ce qu'il apprend.** À terme, ce scénario est le plus riche (consommation réelle à 177 en 2045). Mais le chômage culmine à 20,4 % en 2031. La variante C′ est instructive : **doubler la capacité de reconversion** (500 000 changements de secteur par an) ne fait baisser le pic que de 3 points, à 17,6 %. Ce n'est pas un problème de formation que l'on règle seulement avec des places de formation : il faudrait aussi ralentir le choc, ou soutenir les revenus pendant l'attente.

**Précédent historique.** L'exode rural, au rythme record de 0,8 point de l'emploi par an (1954--1964). Ici, le rythme est de 5 à 8 fois plus rapide.

**Signaux.** Des licenciements dans les métiers écran, et non plus seulement des embauches gelées ; un allongement des durées de reconversion.

### D. La tempête

**Le récit.** Le choc est rapide (×5 en 3 ans) et les gains sont d'abord captés (pause de 10 ans, 25 % de fuite). Les deux mécanismes se cumulent.

**Pourquoi il est pertinent.** C'est le **test de résistance** : il fixe la borne haute, et il rappelle que les deux risques ne sont pas indépendants. Un choc très rapide laisse peu de temps à la concurrence pour s'installer, ce qui rend une pause plus probable.

**Ce qu'il apprend.** Le chômage culmine à 45,2 % en 2035. Ce chiffre n'est pas crédible en niveau, parce que le modèle n'a pas d'amortisseurs (chapitre 9), et il faut le dire. Mais il montre que les effets s'additionnent plus qu'ils ne se compensent. À présenter comme une borne, pas comme un scénario « probable ».

**Signaux.** Ceux de B et de C en même temps.

## Un scénario de politique : le partage négocié

**Le récit.** On part de la pause d'Engels avec fuite (le cas central actuel, avec $f$ = 0,25) et on combine trois leviers, comme après 1945 : une politique de concurrence qui réduit la pause à 5 ans ; un partage du travail qui prend un cinquième des gains en temps libre ($\eta$ = 0,2) ; une redistribution de 30 % des profits supplémentaires ($\tau$ = 0,3).

**Pourquoi il est pertinent.** Le chapitre 8 montre que chaque levier, pris seul, aide peu (la redistribution seule : de 34,6 à 29,6 %). La vraie question de politique est celle de la **combinaison**. Ce scénario relie aussi le modèle à l'ancienne partie « Que peut faire l'État ? », intégrée au plan du manuscrit 2.

**Premiers résultats.** Le pic de chômage passe de 31,3 à 19,4 %, la consommation réelle de 2045 de 115 à 131, et le patrimoine reste à 6,6 années. Mais appliqués à la tempête (D), les mêmes leviers, avec une reconversion doublée, ne ramènent le pic qu'à 39,6 % : face à un choc rapide, **seule une baisse rapide des prix protège vraiment**. C'est un résultat fort, à vérifier.

## Deux tests des hypothèses cachées (avec une extension du modèle)

Ces deux scénarios demandent de modifier le script. Je les propose parce qu'ils visent les deux hypothèses qui orientent tous les résultats, dans des sens opposés.

### E. Sans refuge : l'IA puis les robots

**Le récit.** Dix à quinze ans après l'IA, la robotique augmente la productivité du secteur main (logistique, commerce, une partie du bâtiment), selon une seconde courbe en S, plus lente et plus faible.

**Pourquoi il est pertinent.** Tous les scénarios actuels supposent que le secteur main est un refuge (chapitre 9, « Le secteur main n'est pas touché »). C'est l'hypothèse la plus favorable du modèle. Si elle tombe, même « fort, prix tout de suite » ferait du chômage pendant la transition.

**Extension.** Une courbe en S pour la productivité du secteur main, avec les mêmes mécanismes de prix. Le changement dans `scenario()` est modeste : un second gain, un second milieu, une seconde durée.

### F. Avec amortisseurs

**Le récit.** Le même cas central, mais avec trois forces de rappel : l'investissement dans les centres de données, la baisse des taux de la banque centrale, et un État qui laisse filer son déficit pendant la crise (comme en 2009 ou en 2020).

**Pourquoi il est pertinent.** C'est la principale raison pour laquelle les niveaux de chômage sont trop hauts (chapitre 9). Ce n'est pas un scénario en soi, mais un **réglage à appliquer à tous les autres** : il permettrait de passer de « l'économie sans défense » à des niveaux comparables à l'épisode de 1982--1990, où la part des salaires a perdu 7 points sans chômage de masse.

**Extension.** Rendre la dépense autonome $Z$ réactive : $Z_t = Z_0 \,(1 + \kappa\,(u_t - u_0))$, où $u$ est le taux de chômage, avec $\kappa$ calé sur un épisode historique. On peut aussi y ajouter l'investissement en centres de données, déjà calculé dans le bloc énergie.

## Recommandation

1. **Retenir les quatre scénarios du croisement (A à D) comme scénarios principaux de la phase suivante**, avec « sans IA » comme référence. Ils couvrent les deux mécanismes du modèle, chacun a un précédent dans le manuscrit 1, et ils se reconnaissent à des signaux observables. Les scénarios actuels restent dans le livre comme tests de mécanisme : ils expliquent pourquoi les quatre scénarios diffèrent.
2. **Ajouter le partage négocié** comme scénario de politique, appliqué à B et à D.
3. **Faire l'extension F (amortisseurs) avant de publier des niveaux** : sans elle, B et D donnent des chiffres que le lecteur retiendra et qui sont trop hauts. L'extension E peut venir ensuite.
4. **Garder les mêmes indicateurs pour chaque scénario** : pic de chômage, part des salaires, consommation réelle, patrimoine, et les années sans embauche de débutants. Ce dernier indicateur est le plus parlant pour le lecteur, et c'est celui qui distingue A (aucune) de B (15 ans).

Points à trancher : le gain de A (×2 ou ×1,4), la valeur de $\theta$ dans B (0,5 est un jugement), et la place de D (scénario à part entière ou simple borne).

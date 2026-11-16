# D — Les disciplines n'ont pas la même économie

Consulté le 2026-11-11. Les clés renvoient à `notes/D.bib` et les données sont dans `data/D_*.csv`. Tout chiffre non confirmé dans une source consultée porte la mention **NON VÉRIFIÉ**.
Les données de l'item 1 portent sur la **science académique** au sens des publications. Les items 3, 6 et 7 mélangent des budgets publics de recherche et la R&D d'entreprise (Frascati) : chaque point le précise.

## Fichiers

| Fichier | Contenu |
|---|---|
| `data/D_specialisation_openalex.csv` | OpenAlex, articles 2000/2010/2023, 10 pays + monde, 10 champs : effectifs, parts, indice de spécialisation (tous champs, et hors SHS). Deux comptages : `entier` et `mono_pays`. |
| `data/D_ost_specialisation_2017_22.csv` | OST/Hcéres, tableau 3b (WoS, comptage fractionnaire, 2017–22) : indices pour les 10 pays et 11 disciplines OST. |
| `data/D_taille_equipes_openalex.csv` | OpenAlex, monde : auteurs par article selon le champ, de 1960 à 2023 (moyenne pour 1–100 auteurs, médiane, part des articles à un seul auteur, part à 10 auteurs ou plus, part à plus de 100). |
| `data/D_us_budgets_agences.csv` | NIH (1938–2023), NSF (1951–2025), DOE Office of Science (2022–24), en dollars courants et en dollars 2024 (déflateur du PIB). |
| `data/D_us_recherche_fondamentale_champs.csv` | Obligations fédérales américaines pour la recherche fondamentale par champ : 1970–98 et 2006–25. |
| `data/D_cern_contributions.csv` | CERN, barèmes 2018–2026 : parts et montants de FR, DE, GB, IT, ES, CH, NL, PL. |
| `data/D_grandes_infrastructures.csv` | Points isolés : CERN, DOE SC, NIH, NSF, ESA, ITER, avec un indicateur de vérification. |
| `data/D_intensite_rd_secteurs.csv` | Scoreboard UE 2024 : intensité de R&D par secteur (chimie, santé, TIC…). |
| ~~`data/D_medailles_fields.csv`~~ | Supprimé à la consolidation : doublon de `data/A_fields_medailles.csv` (même source, mêmes 68 médailles, poids fractionnaires). |
| `data/D_epoch_modeles_notables.csv` | Epoch AI : modèles notables par an et par secteur, calcul maximal et médian, coût maximal. |

## Méthode OpenAlex (item 1 et item 2)

- Requêtes : `https://api.openalex.org/works?filter=publication_year:Y,type:article,institutions.country_code:XX&group_by=primary_topic.field.id`, sans clé ni e-mail.
- Monde = `institutions.country_code:!null` : articles ayant au moins une affiliation localisée. Ils sont 0,97 M sur 2,47 M en 2000, et 4,30 M sur 5,65 M en 2023.
- Champ = le *field* du `primary_topic`. Chaque article a un seul champ.
- **Comptage entier.** OpenAlex ne fait pas de fractionnaire en `group_by`. J'ai donc ajouté une variante `countries_distinct_count:1`, limitée aux articles d'un seul pays.
- L'**indice hors SHS** retire du dénominateur les champs 12, 14, 18, 20, 32 et 33 : la couverture SHS en 2023 (revues locales) gonfle le monde.
- Taille des équipes : `group_by=authors_count`. L'API ne renvoie que les 200 modalités les plus fréquentes et le curseur échoue au-delà. Il manque donc moins de 0,6 % des articles en physique 2000–23 et en médecine 2020–23 (ceux de plus de 200 auteurs environ). La moyenne est calculée sur les articles de 1 à 100 auteurs.

## Faits stylisés

**F1. Chaque pays a son profil disciplinaire, et ce profil est stable.**

Indice de spécialisation, OpenAlex, hors SHS, 2023 (entier / mono-pays) :

| | Maths | Physique-astro | Chimie | Médecine | Biochimie-génétique | Informatique |
|---|---|---|---|---|---|---|
| France | 1,61 / 1,73 | 2,38 / 1,58 | 1,05 / 1,00 | 1,05 / 1,28 | 1,21 / 1,13 | 0,70 / 0,72 |
| États-Unis | 1,12 / 1,14 | 1,42 / 1,21 | 0,69 / 0,67 | 1,39 / 1,50 | 1,50 / 1,53 | 0,67 / 0,61 |
| R-U | 1,02 / 1,17 | 1,75 / 1,29 | 0,71 / 0,74 | 1,18 / 1,37 | 1,22 / 1,20 | 0,85 / 0,78 |
| Allemagne | 1,10 / 1,16 | 2,49 / 1,69 | 1,31 / 1,49 | 0,99 / 1,10 | 1,43 / 1,36 | 0,70 / 0,78 |
| Italie | 1,27 / 1,22 | 2,16 / 1,25 | 0,76 / 0,74 | 1,21 / 1,33 | 1,08 / 1,03 | 0,66 / 0,68 |
| Japon | 0,77 / 0,83 | 1,75 / 1,46 | 1,24 / 1,29 | 1,22 / 1,33 | 1,28 / 1,29 | 0,60 / 0,57 |
| Corée | 0,74 / 0,56 | 1,10 / 0,83 | 0,81 / 0,71 | 0,95 / 1,09 | 1,11 / 1,17 | 1,01 / 0,93 |
| Chine | 0,81 / 0,81 | 1,06 / 1,12 | 1,30 / 1,39 | 0,54 / 0,55 | 1,26 / 1,35 | 1,24 / 1,17 |
| Inde | 1,07 / 1,01 | 0,95 / 0,86 | 1,50 / 1,48 | 0,81 / 0,84 | 0,65 / 0,65 | 1,32 / 1,34 |
| Russie | 1,66 / 1,74 | 2,20 / 2,31 | 1,79 / 1,81 | 0,64 / 0,64 | 0,88 / 0,88 | 0,57 / 0,58 |

En 2000, avec le même indice (entier), la France est à 1,47 en maths et la Russie à 3,18 en physique. La Chine passe de 1,67 en maths (2000) à 0,81 (2023), et l'informatique devient sa spécialité.

Croisement avec l'OST (`ost2024position`, WoS fractionnaire, 2017–22) : France maths 1,7, physique 1,2, biologie fondamentale 1,2, chimie 0,8, recherche médicale 1,0, informatique 1,1. Les deux sources concordent sur les maths (1,6–1,7). Elles divergent en physique (voir Désaccords).

**F2. La France pèse beaucoup plus en mathématiques qu'ailleurs.**
- Part mondiale OpenAlex (entier) en 2023 : 2,9 % des articles, mais 4,8 % des articles de maths. En 2000 : 5,7 % et 8,6 %.
- OST : 13,8 % des articles de 5 revues de maths de premier rang (2010–22), au 2e rang derrière les États-Unis (41,2 %), avec un indice d'impact de 0,9.
- Médailles Fields (`A_fields_medailles.csv`, affiliation au moment de la médaille) : 17 lauréats sur 68 ont au moins une affiliation française (16 sur 64 jusqu'en 2022). En fractionnaire : France 14,0, États-Unis 29,5, R-U 9,5.
- Huit lauréats liés à l'IHÉS (fondé en 1958 par Motchane sur le modèle de l'IAS, `ihes2026history`).
- Coût : la NSF finance environ 585 M$ de recherche fondamentale fédérale en mathématiques et statistique (2024), contre 2 829 M$ pour la physique et 17 606 M$ pour les sciences de la vie (`D_us_recherche_fondamentale_champs.csv`). Les maths coûtent peu par chercheur : surtout des salaires, sans équipement lourd.

**F3. Les équipes grossissent partout, mais à des niveaux très différents selon les champs.**

Moyenne d'auteurs (articles de 1 à 100 auteurs) et part des articles à un seul auteur, OpenAlex, monde :

| Champ | 1960 | 1980 | 2000 | 2023 | Seul auteur 1960 → 2023 |
|---|---|---|---|---|---|
| Maths | 1,28 | 1,44 | 1,72 | 2,62 | 80 % → 26 % |
| Informatique | 1,31 | 1,63 | 2,16 | 3,47 | 77 % → 18 % |
| Physique-astro | 1,85 | 2,58 | 3,50 | 5,16 | 53 % → 15 % |
| Chimie | 1,98 | 2,84 | 3,41 | 5,22 | 38 % → 7 % |
| Médecine | 1,85 | 2,86 | 3,81 | 6,03 | 54 % → 11 % |
| Biochimie-génétique | 1,88 | 2,72 | 4,01 | 6,76 | 47 % → 8 % |
| Sciences sociales | 1,25 | 1,36 | 1,41 | 2,28 | 84 % → 44 % |
| Arts et humanités | 1,28 | 1,28 | 1,25 | 1,55 | 83 % → 70 % |

- En 2023, 20 % des articles de biochimie-génétique ont 10 auteurs ou plus, contre 11 % en physique et 1 % en maths. En physique, 0,7 % des articles dépassent 100 auteurs (grandes collaborations).
- Recoupement avec `wuchty2007teams` (WoS) : en sciences, la moyenne passe de 1,9 à 3,5 auteurs entre 1955 et 2000. En maths, elle passe de 1,22 à 1,84, et la part des articles en équipe de 19 % à 57 %. OpenAlex donne 1,28 → 1,72, ce qui est cohérent.
- Un article d'équipe a 6,3 fois plus de chances qu'un article solo d'atteindre 1 000 citations.

**F4. Le « fardeau de la connaissance » : on découvre plus tard, et en équipe.**
- `jones2009burden` (brevets 1975–99) : l'âge à la première invention augmente de 0,66 an par décennie. Les équipes passent de 1,73 à 2,33 inventeurs. La spécialisation progresse d'environ 6 % par décennie.
- `jones2010age` : l'âge des grandes innovations recule d'environ 6 ans au cours du XXe siècle.
- `jones2011dynamics` : l'âge moyen des travaux primés par un Nobel augmente de 13,4 ans en physique, 10,2 en chimie et 7,4 en médecine, entre la période d'avant 1905 et celle d'après 1985. En physique, l'âge moyen est de 48 ans depuis 1980. La physique quantique des années 1920–30 est une exception « jeune » : 78 % des travaux primés sont faits avant 40 ans vers 1934, contre 19 % en 2000.

**F5. La physique et le biomédical sont les disciplines des grandes machines et des gros budgets, mais selon deux modèles.**
- Physique : des infrastructures mutualisées entre États.
  - Le CERN reçoit 1 222 MCHF des États membres en 2024. Les barèmes, proportionnels au revenu national, donnent : Allemagne 21,1 %, R-U 15,1 %, France 13,4 % (164 MCHF), Italie 9,9 %.
  - La part française baisse : 14,1 % en 2018, 13,0 % en 2026.
  - DOE Office of Science : 8,24 Md$ en 2024, dont 1,20 Md$ pour la physique des hautes énergies et 2,63 Md$ pour les sciences de l'énergie (sources de lumière, neutrons).
  - ITER : le coût côté UE est réestimé de 21,6 à 25,8 Md€ (prix 2024, Cour des comptes européenne, source secondaire).
- Biomédical : un financement massif par projets.
  - Le NIH passe de 52,7 M$ (1950) à 399 M$ (1960), 3,4 Md$ (1980), 17,8 Md$ (2000), 27,2 Md$ (2003, après le doublement) et 47,7 Md$ (2023).
  - En dollars 2024 (déflateur du PIB) : 0,54 Md$ en 1950, 44,3 Md$ en 2003, 43,8 Md$ en 2010, 48,9 Md$ en 2023. Le budget stagne en volume entre 2003 et 2015.
  - La NSF, toutes disciplines confondues : 9,06 Md$ en 2024, soit 5 fois moins que le NIH. Elle plafonne vers 9 Md$ (dollars 2023) depuis 2010.

**F6. La recherche fondamentale fédérale américaine a basculé vers les sciences de la vie, puis en partie reflué.**

Parts des obligations fédérales pour la recherche fondamentale :

| Année | Total (M$) | Sciences de la vie | Sciences physiques | dont physique | dont chimie | Maths + informatique | Ingénierie |
|---|---|---|---|---|---|---|---|
| 1970 | 1 926 | 36,2 % | 31,2 % | 17,6 % | 6,6 % | 3,1 % | 10,5 % |
| 1990 | 11 286 | 45,9 % | 23,6 % | 13,1 % | 4,4 % | 3,6 % | 9,8 % |
| 2008 | 27 154 | 57,3 % | 12,5 % | 7,3 % | 2,7 % | 5,2 % | 10,1 % |
| 2024 | 47 494 | 37,1 % | 19,9 % | 6,0 % | 3,1 % | (informatique seule : 8,2 %) | 8,3 % |

La baisse de 2021–24 tient en partie à la nouvelle nomenclature (catégorie « other fields », 4,5 Md$) : à interpréter avec prudence.

**F7. La chimie est la première industrie fondée sur la science, devenue une industrie à intensité de R&D moyenne.**
- `murmann2003knowledge` : avec les colorants synthétiques (mauvéine, Perkin, 1856), une découverte scientifique donne pour la première fois naissance à une industrie. Les Britanniques mènent pendant 8 ans, puis les firmes allemandes (BASF, Bayer, Hoechst) dominent jusqu'en 1914. Les raisons : universités de chimie organique et droit des brevets.
- Du Pont (`hounshell1988science`) : un programme de recherche fondamentale à la fin des années 1920 (Carothers) mène au nylon. Les détails sont **NON VÉRIFIÉS** (livre non consulté).
- Aujourd'hui (Scoreboard 2024, exercice 2023) : intensité de R&D de 2,4 % en chimie (2,0 % de la R&D du top 2000), contre 13,5 % en santé (pharmacie et biotechnologies), 10,9 % dans le logiciel et 8,2 % dans le matériel TIC. Moyenne : 5,1 %.

**F8. L'IA a basculé vers le privé en une décennie.**
- Epoch AI (calcul propre) : 50 % de modèles notables purement industriels en 2020, 58 % en 2023, 83 % en 2024 et 92 % en 2025. En comptant les collaborations avec l'industrie : 97 % en 2024. Les modèles purement académiques passent de 31–37 % (2015–17) à 2 % (2025).
- Calcul d'entraînement maximal : 3,1×10²³ FLOP (GPT-3, 2020), 5×10²⁵ (GPT-4, 2023), 9,4×10²⁶ (2026). Coût estimé du calcul : 2,1 M$ (GPT-3), 37 M$ (GPT-4), 388 M$ (Grok 4, 2025).
- AI Index : près de 90 % des modèles notables viennent de l'industrie en 2024, contre 60 % en 2023. Plus de 90 % des modèles frontières en 2025.
- Docteurs en IA (États-Unis et Canada) recrutés par l'industrie : 40,9 % en 2011 (41,6 % vers l'académie), 70,7 % en 2022. Retournement partiel signalé par l'AI Index 2026 : la hausse de 22 % des nouveaux docteurs entre 2022 et 2024 est partie dans l'académie.
- `ahmed2023industry` (via Brookings) : les docteurs partant dans l'industrie passent de 21 % (2004) à environ 70 % (2020). L'industrie produit 11 % des plus grands modèles en 2010 et 96 % en 2021. Les modèles industriels sont 29 fois plus gros en moyenne.

**F9. L'informatique est le seul grand champ où la Chine et l'Inde sont spécialisées, et pas les pays riches.** En 2023 (OpenAlex, entier), la Chine signe 29,5 % des articles mondiaux d'informatique (5,0 % en 2000) et l'Inde 9,8 %. Les États-Unis passent de 34,7 % à 10,5 % et la France de 5,6 % à 2,1 %. Dans les pays riches, l'informatique de pointe se fait dans les entreprises (F8) et se publie souvent en conférences, que le type `article` couvre mal.

## Désaccords

- **Physique : OpenAlex entier ≫ OST.** France 2,38 contre 1,2. Le comptage entier multiplie les grandes collaborations internationales (CERN, astronomie) dans chaque pays. Le mono-pays (1,58) se rapproche de l'OST. Pour la physique, je recommande de citer l'OST.
- La chimie de la France vaut 1,0 dans OpenAlex et 0,8 dans l'OST. Les États-Unis valent 0,67–0,69 dans OpenAlex et 0,5 dans l'OST. Ce sont des différences de nomenclature et de corpus.
- Part de l'industrie dans les modèles d'IA : de 83 % à 97 % en 2024 selon qu'on compte ou non les collaborations. L'AI Index donne « près de 90 % ».
- Médailles Fields : le comptage par affiliation (17 pour la France) diffère du comptage par nationalité, plus courant dans la presse française. Ce dernier n'est pas calculé ici (**NON VÉRIFIÉ**).

## Points non vérifiés et lacunes

- **Lacunes de séries** :
  - budget du CERN sur longue période avant 2018 (seulement 2 points : 1988 pour le R-U, 1994 pour l'Allemagne) ;
  - DOE Office of Science avant 2022 ;
  - recherche fondamentale fédérale américaine 1999–2005 ;
  - synchrotrons (ESRF, SOLEIL) non collectés ;
  - ANBERD (intensité par valeur ajoutée) non collecté : seule l'intensité sur ventes du Scoreboard est disponible.
- ESA (7,79 Md€ en 2024, 7,68 Md€ en 2025, contribution de la France 1,05 Md€) et ITER : sources secondaires, **NON VÉRIFIÉ** sur les sites de l'ESA et de la Cour des comptes européenne. Clés de répartition d'ITER (UE ≈ 45 %, autres membres ≈ 9 %) : **NON VÉRIFIÉ**.
- Part allemande de la production mondiale de colorants en 1913 (85–90 %) : **NON VÉRIFIÉ** dans Murmann.
- Ahmed et al. (2023) : chiffres pris dans la synthèse Brookings, pas dans l'article.
- Palmarès Fields 2026 : Wikipedia seulement.
- Poids des ENS parmi les médaillés français, Bourbaki : non chiffrés (**NON VÉRIFIÉ**).
- La croissance des effectifs OpenAlex entre 2000 et 2023 mêle croissance réelle et couverture : ne comparer que des parts et des indices.

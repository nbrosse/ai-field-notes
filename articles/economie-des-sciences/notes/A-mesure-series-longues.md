# A — Mesurer la science en longue période : revues, publications, brevets, prix, « notables »

Consulté le 2026-11-11. Les clés renvoient à `notes/A.bib`. Les données sont dans `data/A_*.csv`.
Tout chiffre non confirmé dans une source consultée porte la mention **NON VÉRIFIÉ**.
Niveau de mesure : publications, prix et « notables » relèvent de la **science académique**. Les brevets mesurent l'invention technique, plus proche de la **R&D totale** (entreprises comprises, au sens de Frascati), et n'en sont qu'un indicateur de sortie partiel.

## Fichiers

| Fichier | Contenu |
|---|---|
| `data/A_openalex_monde_annuel.csv` | OpenAlex, 1665–2025 : nombre d'articles (`type:article`), d'articles de revue, de travaux de tous types, d'articles sans pays d'affiliation, et part avec un pays connu (à partir de 1900). |
| `data/A_openalex_pays_annuel.csv` | OpenAlex, 1900–2025, en format large : articles ayant au moins un auteur affilié en US, GB, DE, FR, IT, JP, KR, CN, IN ou RU (comptage entier), et part dans les articles dont le pays est connu. |
| `data/A_openalex_pays_quinquennal.csv` | Mêmes données en format long, par tranche de 5 ans (1950–2025), avec la couverture des affiliations. |
| `data/A_brevets_usa_1790_2020.csv` | USPTO 1790–2020 : demandes et délivrances (invention, dessins, plantes) et brevets délivrés à des étrangers. |
| `data/A_brevets_offices_1883_2024.csv` | Demandes et délivrances par office, en format long. OMPI historique 1883–1979 (`WIPO_HIST_2015`), puis Banque mondiale/OMPI 1980–2024 (`WDI_WIPO`) ; FR, US, GB, DE, DD, IT, JP, KR, CN, IN, SU/RU et monde. |
| `data/A_brevets_france_1791_1870.csv` | France 1791–1870 : repères tirés de Galvez-Behar (2019), sans série annuelle. |
| `data/A_nobel_pays_decennie.csv` | Nobel de physique, chimie et médecine par décennie (1901–2026), par pays d'affiliation (fractionnaire) et par pays de naissance. |
| `data/A_fields_medailles.csv` | Médailles Fields 1936–2026 : une ligne par lauréat et par pays d'affiliation au moment du prix, avec un poids fractionnaire. |
| `data/A_wikidata_scientifiques_naissance.csv` | Comptage Wikidata (calcul de l'auteur) : mathématiciens, physiciens, chimistes, astronomes et biologistes, par siècle de naissance (1400–1949) et pays actuel du lieu de naissance. |

## Faits stylisés

**F1. Croissance exponentielle, doublement en 10 à 20 ans selon la définition retenue** (`price1963little`, chap. 1, p. 5–8 de l'éd. 1986).
- Les effectifs ou les publications doublent en 10 à 15 ans.
- Le doublement est de 10 ans pour les mesures larges, de 15 ans pour une définition stricte, et approche 20 ans pour la science « de très haute qualité ».
- À titre de comparaison, la population et le nombre d'universités doublent en environ 50 ans.
- 15 ans × 3 siècles = 20 doublements, soit un facteur d'environ 10⁶ depuis 1660.
- En 1963, Price compte environ 50 000 périodiques fondés, dont environ 30 000 encore vivants, environ 6 M d'articles cumulés, et au moins 500 000 articles de plus par an.
- Aux É.-U., les diplômés scientifiques et techniques passent de 1 000 (1800) à 10 000 (1850), 100 000 (1900) et environ 1 M (1963).
- 87,5 % des scientifiques ayant jamais vécu sont vivants en 1963 (« coefficient d'immédiateté », sous l'hypothèse d'un doublement en 15 ans et de carrières de 45 ans).

**F2. Les estimations récentes confirment l'ordre de grandeur et datent les ruptures** (`bornmann2021growth`, sur WoS, Scopus, Dimensions et Microsoft Academic). Croissance moyenne : 4,10 %/an, soit un doublement en 17,3 ans. Quatre segments :

| Période | Croissance (%/an) | Doublement (ans) |
|---|---|---|
| 1675–1809 | 2,87 | 24,5 |
| 1815–1882 | 5,62 | 12,6 |
| 1881–1952 | 3,78 | 18,7 |
| après 1952 | 5,08 | 14,0 |

Sur les références citées, `bornmann2015growth` trouve moins de 1 %/an jusqu'au milieu du XVIIIe siècle, 2 à 3 %/an jusqu'à l'entre-deux-guerres, puis 8 à 9 %/an jusqu'en 2010.

**F3. OpenAlex reproduit ces taux à partir de 1815** (calcul de l'auteur, `data/A_openalex_monde_annuel.csv`, régression log-linéaire).
- Niveaux, en articles par an : 64 344 (1900), 243 556 (1950), 2,47 M (2000), 6,08 M (2024). Tous types de travaux : 10,75 M en 2024.
- Taux sur les segments de Bornmann et al. (articles ; articles de revue) :

| Période | Articles (%/an) | Articles de revue (%/an) | Doublement (ans) |
|---|---|---|---|
| 1815–1882 | 4,1 | 5,7 | 12,6 à 17,1 |
| 1881–1952 | 2,4 | 2,3 | 29–30 |
| 1952–2018 | 5,0 | 5,4 | 13,2 à 14,2 |
| 1900–2018 | 4,3 | | 16,4 |

- Sur 1900–2018, OpenAlex donne donc 4,3 %/an, contre 4,10 % chez Bornmann et al.
- Ralentissement autour des deux guerres : 137 979 articles en 1938, 104 844 en 1945.
- Avant 1800, la série n'est pas exploitable comme série de production (voir les ruptures).

**F4. Le centre de gravité des publications passe des É.-U. à la Chine en 15 ans** (`data/A_openalex_pays_quinquennal.csv`). Part, en %, des articles dont le pays d'affiliation est connu ; comptage entier, donc la somme dépasse 100 :

| Période | US | GB | DE | FR | IT | JP | KR | CN | IN | RU | couverture |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1970–74 | 46,1 | 10,9 | 6,2 | 2,6 | 1,4 | 9,7 | 0,1 | 0,1 | 2,2 | 1,9 | 27,8 |
| 1980–84 | 42,6 | 9,7 | 6,3 | 3,7 | 2,3 | 11,4 | 0,2 | 0,4 | 2,4 | 1,5 | 33,0 |
| 1990–94 | 37,5 | 8,6 | 6,6 | 5,1 | 3,5 | 12,1 | 0,5 | 1,6 | 2,1 | 1,4 | 43,6 |
| 2000–04 | 29,6 | 8,1 | 6,9 | 5,5 | 3,6 | 10,5 | 1,9 | 7,6 | 2,0 | 2,3 | 39,5 |
| 2010–14 | 21,2 | 5,9 | 5,2 | 4,5 | 3,0 | 5,7 | 3,0 | 20,5 | 3,4 | 2,2 | 45,7 |
| 2020–24 | 14,8 | 4,7 | 3,9 | 3,1 | 2,8 | 3,4 | 2,2 | 17,7 | 5,8 | 3,8 | 72,4 |
| 2025 | 12,5 | 4,1 | 3,3 | 2,3 | 2,5 | 2,9 | 2,0 | 20,8 | 6,4 | 2,8 | 73,5 |

- En nombre d'articles, la Chine dépasse le Japon en 2004 et les É.-U. en 2011 (533 320 contre 508 754). En 2025 : 1,07 M pour la Chine contre 0,65 M pour les É.-U.
- L'Inde dépasse la France en 2016 et le Royaume-Uni en 2020.
- La France recule d'environ 5,5 % (2000–04) à 2,3 % (2025), alors que son nombre d'articles reste entre 120 000 et 140 000 par an depuis 2015 (123 009 en 2015, 138 089 en 2020, 120 029 en 2024) : c'est un recul relatif.
- Ces parts sont très sensibles à la couverture (voir les ruptures). Les chiffres d'avant 1980 sont indicatifs.

**F5. Les brevets montrent les mêmes basculements, avec un pic d'avance : Japon dès 1968, Chine en 2011** (`data/A_brevets_offices_1883_2024.csv`). Demandes par office :

| Office | 1900 | 1913 | 1938 | 1960 | 1979 | 2000 | 2024 |
|---|---|---|---|---|---|---|---|
| US | 39 673 | 68 117 | 66 851 | 79 721 | 100 494 | 273 498 | 603 194 |
| DE | 21 925 | 49 532 | 56 217 | 57 123 | 55 184 | 62 142 | 59 262 |
| GB | 23 922 | 30 077 | 37 973 | 44 914 | 44 666 | 32 747 | 18 952 |
| FR | 12 789 | 16 696 | 18 031 | 36 446 | 32 174 | 17 353 | 14 129 |
| JP | 2 006 | 7 359 | 18 211 | 43 484 | 174 569 | 436 865 | 306 855 |
| SU/RU | 3 064 | – | 8 900 | 44 800 | 157 750 | 32 337 | 26 698 |
| CN | – | – | – | – | – | 51 906 | 1 828 054 |
| Monde | | | | | | 1 371 900 | 3 725 000 |

- L'office japonais dépasse l'USPTO en 1968. L'office chinois le dépasse en 2011 (comme pour les articles OpenAlex) et reçoit 49 % des demandes mondiales en 2024.
- L'URSS de 1979 approche le Japon (157 750, y compris les certificats d'auteur ? **NON VÉRIFIÉ**). Après 1991, la Russie tombe à environ 30 000.
- La baisse des offices français, britannique et allemand après 1978 vient surtout du transfert des dépôts vers l'OEB, non compté ici : c'est un artefact d'office.

**F6. Les États-Unis délivrent des brevets depuis 1790, et l'échelle change avec la loi de 1836** (`uspto2020activity`).
- Brevets d'invention délivrés : 3 (1790), 41 (1800), 702 (1836), 12 926 (1880), 24 656 (1900), 43 039 (1950), 157 494 (2000), 352 066 (2020).
- La part des brevets délivrés à des résidents étrangers passe d'environ 10 % en 1950 (4 408) à 64 % des brevets d'invention en 2020 (223 727 / 352 066, mais le numérateur inclut les dessins et les plantes).
- France : 15 brevets par an en 1791–1801, contre environ 16 demandes de privilège par an dans les années 1780 (`galvezbehar2019patent`). Le nombre stagne jusqu'à Charles X, puis augmente vite ; la loi de 1844 l'accélère, et il triple entre le début des années 1840 et la fin des années 1850.
- Brevets dont la durée est connue : 1 192 en 1791–1819, 1 436 en 1820–29, 3 301 en 1830–39. Paris concentre 53–55 % des brevetés dans les années 1840.
- En 1885, l'office français reçoit 8 917 demandes, contre 34 697 pour l'USPTO (OMPI).

**F7. Nobel : l'Allemagne domine avant 1933, les États-Unis à partir des années 1940** (`nobel2026api`, affiliation au moment du prix, comptage fractionnaire, physique + chimie + médecine).

| Décennie | Total | US | GB | DE | FR | JP | RU/URSS | autres |
|---|---|---|---|---|---|---|---|---|
| 1901–10 | 36 | 1 | 6 | 12 | 7 | 0 | 1 | 7 |
| 1921–30 | 33 | 3 | 7 | 8 | 2 | 0 | 0 | 12 |
| 1931–40 | 35 | 9 | 7 | 10 | 2 | 0 | 0 | 6 |
| 1941–50 | 36 | 16,5 | 7 | 3 | 0 | 0,5 | 0 | 9 |
| 1951–60 | 52 | 30 | 9 | 3 | 0 | 0 | 4 | 5 |
| 1971–80 | 67 | 40 | 13,5 | 3,5 | 1 | 0 | 1 | 7,5 |
| 1991–2000 | 63 | 43 | 2 | 4 | 2,5 | 1 | 1 | 7,5 |
| 2001–10 | 76 | 44,5 | 9,5 | 4 | 4 | 6 | 1 | 4,5 |
| 2011–20 | 79 | 44 | 8,5 | 2,5 | 4 | 7,5 | 0 | 11,5 |
| 2021–26 | 44 | 24,5 | 2 | 5,5 | 2 | 3,5 | 0 | 5,5 |

- Parts en affiliation : sur 1901–1940, DE 29 %, GB 18 %, US 12 %, FR 12 %. Sur 1951–2000, US 59 %, GB 13 %, DE 7 %, FR 3 %. Sur 2001–2026, US 57 %, GB 10 %, JP 9 %, DE 6 %, FR 5 %.
- Effet d'attraction : sur 1901–2026, les É.-U. totalisent 324 lauréats par affiliation mais seulement 217 par naissance.
- La Chine : 1,5 lauréat par affiliation, 8 par naissance.
- Le prix arrive avec plusieurs décennies de retard sur la découverte : `schlagberger2016nobel` distingue le doctorat, le travail primé et le prix.

**F8. Fields : la France est la deuxième nation mathématique en affiliation** (`imu2026fields`, `wikipedia2026fields`).
- Sur 68 médaillés de 1936 à 2026 : US 29,5, FR 14, GB 9,5, URSS 2, JP 1,5, IT 1, DE 1, autres 8,5, sans affiliation 1 (Perelman).
- Sur 1994–2010 (18 médaillés), FR 6,5 contre US 7,5. Trois d'entre eux sont affiliés (au moins en partie) à l'IHÉS : Bourgain 1994, Kontsevich 1998, Lafforgue 2002. Deligne (1978) et Connes (1982) l'étaient avant cette période.
- Les mathématiques françaises font exception au déclin relatif observé dans les publications (F4) et les Nobel (F7).

**F9. Les « centres » scientifiques se déplacent : Italie → Angleterre → France → Allemagne → États-Unis.** C'est un constat qualitatif, solide sur l'ordre mais fragile sur les dates.
- Yuasa (1962) définit le centre par plus de 25 % des réalisations mondiales et observe un déplacement tous les 80 à 100 ans (`yuasa1962center`, original non consulté). Ben-David (1971) explique ces déplacements par les institutions (`bendavid1971scientist`).
- Le comptage Wikidata de l'auteur (`data/A_wikidata_scientifiques_naissance.csv`) donne la part des pays dans les cinq disciplines, rapportée au total des personnes dont le lieu de naissance est connu :

| Né en | n | IT | FR | GB | DE | NL | US | RU | JP |
|---|---|---|---|---|---|---|---|---|---|
| 1500–1599 | 1 111 | 18,9 | 9,7 | 5,4 | 27,6 | 4,8 | 0,1 | 0,3 | 0,0 |
| 1600–1699 | 1 578 | 12,0 | 16,1 | 8,7 | 24,2 | 6,0 | 0,2 | 1,1 | 0,7 |
| 1700–1799 | 4 143 | 10,3 | 16,3 | 10,2 | 23,8 | 2,2 | 2,2 | 1,5 | 0,4 |
| 1800–1899 | 19 800 | 5,2 | 7,1 | 7,3 | 21,3 | 1,6 | 9,5 | 4,5 | 0,9 |
| 1900–1949 | 43 230 | 2,8 | 3,0 | 4,1 | 16,2 | 1,2 | 14,2 | 7,1 | 1,9 |

- L'ordre Italie → France → É.-U. ressort : l'Italie recule dès le XVIIe siècle, la France culmine au XVIIIe, les É.-U. montent au XIXe et au XXe.
- L'Allemagne est très **surreprésentée** à toutes les époques. C'est probablement l'effet des imports massifs du fichier d'autorité allemand (GND) dans Wikidata (**NON VÉRIFIÉ** comme cause). Il ne faut pas en tirer de conclusion substantielle.
- Le nombre de notables nés par siècle (lieu connu) est multiplié par 1,4 (XVIe → XVIIe), 2,6 (XVIIe → XVIIIe) et 4,8 (XVIIIe → XIXe). La croissance s'accélère, ce qui est cohérent avec F2.

**F10. Effectifs mondiaux de chercheurs : 8,854 M en ETP en 2018** (`unesco2021science`).
- +13,7 % entre 2014 et 2018, contre +4,6 % pour la population.
- Intensité de R&D mondiale : de 1,73 à 1,79 % du PIB.
- Pour le passé, il n'existe que les ordres de grandeur de Price (F1) : environ 1 M de diplômés scientifiques et techniques aux É.-U. vers 1960, et un doublement en 10 à 15 ans. Aucune série mondiale cohérente de chercheurs avant les enquêtes UNESCO ou OCDE des années 1960–70 n'a été trouvée.

## Ruptures de séries

1. **Couverture des affiliations dans OpenAlex.** C'est la rupture majeure. Part des articles avec un pays connu : 3,9 % (1900), 13,7 % (1950), 19 % (1960), 26 % (1970), 30 % (1980), 42 % (1990), 39 % (2000), 44 % (2010), 47 % (2015), 57 % (2018), 62 % (2020), 70 % (2021), 77 % (2022–2024).
   - Le saut de 2019–2022 vient de l'indexation (OpenAlex remplace MAG et améliore les affiliations), non de la science.
   - La couverture ancienne est biaisée vers les éditeurs anglophones et japonais (J-STAGE ?). En 1950, OpenAlex compte 3 105 articles japonais contre 347 français, ce qui est invraisemblable : il manque les *Comptes rendus* et les revues francophones (**NON VÉRIFIÉ** comme explication).
   - Les parts par pays avant 1980 ne sont donc pas interprétables.
2. **Pas de SU dans OpenAlex.** Les institutions sont géocodées aux frontières actuelles (RU, UA…). DE couvre RFA et RDA réunies.
3. **Type « article » dans OpenAlex.** Le nombre d'articles plafonne entre 2015 et 2024 (≈ 6 M), alors que le total des travaux continue de croître (de 9,3 à 10,8 M). La reclassification des types est probable. 2025 est en cours d'indexation (tous types : 14,5 M, chiffre gonflé).
4. **OpenAlex avant 1800.** Il existe des comptes pour 1600–1664, antérieurs aux premières revues. Ce sont des rééditions, des livres mal datés ou des numérisations : à ne pas utiliser comme série.
5. **Brevets.**
   - USPTO : demandes seulement depuis 1840 ; les délivrances 1836–1842 incluent les dessins ; incendie de 1836 (« X-patents »).
   - OMPI : la source change en 1979/1980. Les séries portent sur les offices et non sur la nationalité des déposants. L'OEB est créé en 1977–78 et ses dépôts ne sont pas comptés ici.
   - DE 1950 = 130 124 demandes : rattrapage à la réouverture de l'office en 1949 (**NON VÉRIFIÉ** comme explication).
6. **Nobel et Fields.** Les pays sont ramenés aux frontières actuelles (Strasbourg 1901–1918 = FR ; Breslau = PL ; Kharkiv = UA). La décennie 2021–2030 est partielle (2021–2026).

## Désaccords entre sources

- **Dates de Yuasa** (secondaires uniquement) :
  - Italie 1540–1610, Angleterre 1660–1730, France 1770–1830, Allemagne 1810–1920, É.-U. depuis 1920 (version courante, reprise par une source de vulgarisation, CIO.com).
  - Italie 1504–1610, Royaume-Uni 1660–1750, France 1760–1840, Allemagne 1875–1920, É.-U. depuis 1920 (Wikipedia « Yuasa Phenomenon », qui cite Wang 2018 et Zeng 2009).
  - Les deux versions se chevauchent : France et Allemagne en 1810–1830 dans la première. **À vérifier sur l'original** ou sur `zhao1985shifting`.
- **Taux de croissance.** Bornmann & Mutz (2015) donnent 2,96 %/an pour le WoS sur 1980–2012. OpenAlex donne 5,8 %/an (articles) sur la même période. La différence tient à la couverture : OpenAlex inclut des revues non anglophones et régionales que le WoS sélectionne. Price (doublement en 15 ans, soit 4,7 %/an), Bornmann et al. 2021 (17,3 ans) et OpenAlex 1900–2018 (16,4 ans) s'accordent.
- **Brevets US** : OMPI et USPTO divergent légèrement certaines années (1883 : 34 073 contre 33 073 ; 1950 : 67 556 contre 67 264).
- **Nobel, affiliation ou naissance.** Les deux conventions donnent des classements différents pour les É.-U. (324 contre 217), la Chine (1,5 contre 8) et le groupe « autres » (101,5 contre 194). La convention par affiliation mesure la capacité d'un système à attirer et à équiper les chercheurs ; elle est préférable pour l'article.

## Points non vérifiés et lacunes

- Valeurs annuelles du nombre de revues chez Price (*Science Since Babylon*, fig. 1.1). Les jalons souvent cités (100 revues vers 1800, 1 000 vers 1850, 10 000 vers 1900) sont **NON VÉRIFIÉ**. Le livre n'est consultable qu'en prêt restreint ; seule l'édition 1986 de *Little Science, Big Science* a été lue.
- Nombre de revues actives par an d'après OpenAlex : impossible sans clé API (la pagination des `group_by` renvoie 401).
- **France 1791–1882** : pas de série annuelle chiffrée. Le graphique de Galvez-Behar n'est pas tabulé ; *La République des inventeurs* (2008) n'a pas été consulté. Piste : la base « brevets du XIXe siècle » de l'INPI.
- Murray (2003) : seulement « 4 002 figures significatives » et « 97 % occidentales en sciences », d'après des comptes rendus. Les tableaux par pays n'ont pas été consultés (**NON VÉRIFIÉ**).
- Schich et al. (2014) et Laouenan et al. (2022) : seuls les résumés ont été lus. Les bases n'ont pas été téléchargées (taille).
- Wikidata : la requête « personnes distinctes toutes disciplines » a expiré. Les comptes par discipline ne doivent pas être additionnés (une personne peut relever de plusieurs disciplines) ; le tableau de F9 les additionne quand même, comme ordre de grandeur. La médecine (Q39631, « médecin ») est exclue, car elle mêle praticiens et chercheurs.
- URSS : nature exacte des demandes comptées par l'OMPI (brevets ou certificats d'auteur) **NON VÉRIFIÉ**.
- Affiliations des médaillés Fields : tirées de Wikipedia, non recoupées au cas par cas avec l'IMU.
- Effectifs mondiaux de chercheurs avant 2010 (UNESCO Science Report 2015, etc.) : non consultés.

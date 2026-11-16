# A — Emploi et valeur ajoutée par grand secteur, longue période

Consulté le 2026-11-08. Les clés renvoient à `notes/A.bib`. Données dans `data/A_*.csv`.
Sauf mention contraire, « industrie » = mines + manufacturier + énergie/eau + **construction**.
Tout chiffre non confirmé dans une source consultée porte la mention **NON VÉRIFIÉ**.

## Fichiers

| Fichier | Contenu |
|---|---|
| `data/A_france_emploi_secteurs.csv` | France : agriculture seule de 1400 à 1800 (Allen via `broadberry2013africa`) ; trois secteurs aux dates de recensement de 1856 à 1968 (`owid2017hrv`, d'après Mitchell) ; séries annuelles 1949–2025 (`insee2026emploi`) avec industrie hors construction, manufacturier, construction et effectifs en milliers. |
| `data/A_pays_emploi_secteurs.csv` | Format long par pays et année (1300–2024), avec cinq familles de sources (code `source_code`) : BCV2013, BG2013/Allen, BGZ2011 (qui reprend Broadberry 1998), HRV2014, GGDC 10-sector, ILO/WDI. |
| `data/A_va_nominal_volume.csv` | Parts de VA à prix courants et en volume. France 1949–2025 (INSEE, prix chaînés 2020). Dix pays en 1950–2010 (GGDC, prix 2005 ; prix 1991 pour la RFA). |
| `data/A_pics_emploi_industriel.csv` | Année et niveau du pic de l'emploi industriel et manufacturier : INSEE pour la France, GGDC pour les dix pays. |

## Faits stylisés

**F1. Avant 1800, l'Europe est agricole aux deux tiers ou aux trois quarts. L'Angleterre et les Pays-Bas sont les exceptions précoces.** Part de l'agriculture dans la population active, d'après `broadberry2013africa`, tableau 3 (Allen 2000 sauf pour l'Angleterre) :

| | 1400 | 1500 | 1600 | 1700 | 1750 | 1800 |
|---|---|---|---|---|---|---|
| France | 71,4 | 73,0 | 67,8 | 63,2 | 61,1 | 59,2 |
| Italie | 60,9 | 62,3 | 60,4 | 58,8 | 58,9 | 57,8 |
| Pays-Bas | – | 56,8 | 48,7 | 41,6 | 42,1 | 40,7 |
| Angleterre | 57,2 | 58,1 | – | 38,9 | 36,8 | 31,7 |
| Pologne | 76,4 | 75,3 | 67,4 | 63,2 | 59,3 | 56,2 |

L'Italie de 1300 est déjà à 63,4 % : avec un tiers d'actifs hors de l'agriculture, elle reflète l'économie urbaine et marchande du Centre-Nord. Ce sont des **ordres de grandeur** : la méthode est indirecte (urbanisation, population rurale non agricole).

**F2. La Grande-Bretagne « s'industrialise » en emploi bien avant la révolution industrielle.** Source : `broadberry2013britain`, tableau 7B (Angleterre jusqu'en 1700, Grande-Bretagne ensuite). Agriculture / industrie / services, en % :
1381 : 57,2/19,2/23,6 · 1522 : 58,1/22,7/19,2 · 1700 : 38,9/34,0/27,2 · 1759 : 36,8/33,9/29,3 · 1801 : 31,7/36,4/31,9 · 1851 : 23,5/45,6/30,9.
- Dès 1381, 40 % des actifs sont hors de l'agriculture.
- Le grand transfert a lieu entre 1522 et 1700.
- En VA nominale, les services forment déjà 49,2 % du total en 1851 (tableau 7A).

**F3. La France s'industrialise lentement et reste longtemps rurale.**
- Selon Marchand et Thélot, l'agriculture représente les deux tiers des actifs au début du XIXe siècle, pour environ 13 M d'actifs (`marchand1997travail`, cité par `veron1998travail`).
- Allen donne 59,2 % en 1800. **Il y a donc désaccord** : environ 67 % contre 59 %.
- Séries de recensement (`owid2017hrv`, d'après Mitchell), agriculture / industrie / services, en % : 1856 : 51,7/26,9/21,4 · 1911 : 41,0/33,1/25,9 · 1931 : 35,6/33,3/31,1 · 1946 : 36,0/29,7/34,3 · 1954 : 26,3/35,5/38,2.
- En 1911, l'agriculture française (41 %) pèse encore autant que celle des États-Unis en 1900 (40,2 %, HRV). Elle pèse 3,5 fois plus que celle du Royaume-Uni (11,8 %).
- **Trou documenté** : je n'ai trouvé aucune ventilation industrie/services vérifiée pour la France entre 1800 et 1855. Les tableaux de Marchand et Thélot sont inaccessibles, le PDF Gallica étant bloqué par un captcha.

**F4. Comparaisons vers 1870 et 1913 : trois profils** (`broadberry2001openness`, `broadberry2011italy`, `owid2017hrv`). Agriculture / industrie / services, en % :

| Pays | ~1870 | ~1910–13 | 1950 |
|---|---|---|---|
| Royaume-Uni | 22,2/42,4/35,4 (1871) | 11,8/44,1/44,1 (1911) | 5,1/46,5/48,4 |
| États-Unis | 50,0/24,8/25,2 (1870) | 32,0/31,8/36,2 (1910) | 11,0/32,9/56,1 |
| Allemagne | 49,5/29,1/21,4 (1871) | 34,5/37,9/27,6 (1913) | 24,3/42,1/33,6 |
| France | 51,0/26,1/22,8 (1866) | 41,0/33,1/25,9 (1911) | 26,3/35,5/38,2 (1954, recensement) |
| Italie | 68,1/15,8/16,2 (1871) | 59,1/23,5/17,4 (1911) | 44,3/31,0/24,8 (1951) |
| Japon | 84,9/4,9/10,2 (1872, HRV) | 63,0/17,7/19,3 (1910, HRV) | 48,1/22,7/29,1 (HRV) |
| Inde | 73,4/14,5/12,1 (1875) | 75,5/10,3/14,2 (1911) | 73,6/10,2/16,2 (1950/51) |

Lecture :
- Le Royaume-Uni est un cas unique : une très faible part agricole dès 1870 et une industrie proche de 45 % pendant un siècle (1851–1970).
- Les États-Unis passent de l'agriculture aux services sans que l'industrie dépasse environ 34 %.
- L'Inde ne connaît **aucun** changement structurel entre 1875 et 1970 : l'agriculture reste vers 73–76 %.
- Chine : aucune donnée avant 1952. En 1952 (GGDC), la répartition est 83,5/7,4/9,1.

**F5. Des années 1950 à aujourd'hui, la convergence vers les services est générale.** Dernier point disponible, 2024 (estimations modélisées OIT, `ilo2026modelled`), agriculture / industrie / services, en % :
- France 2,4/19,5/78,1 ; Royaume-Uni 0,9/16,1/83,0 ; États-Unis 1,6/19,0/79,4 ; Pays-Bas 1,7/14,0/84,2.
- Allemagne 1,1/26,3/72,6 ; Italie 3,4/26,7/69,9 ; Japon 2,9/23,3/73,8 ; Corée 5,2/23,7/71,1.
- Chine 22,2/31,6/46,2 ; Inde 42,4/25,4/32,3.
- La Chine passe de 59,6 % d'agriculteurs en 1991 à 22,2 % en 2024.
- L'Inde baisse jusqu'en 2019 (40,7 %), puis **remonte** : 43,5 % en 2023 et 42,4 % en 2024. Cette remontée vient des estimations modélisées de l'OIT (effet Covid et révisions ?) ; l'interprétation est **NON VÉRIFIÉE**.

**F6. France, 1949–2025 (`insee2026emploi`, emploi intérieur en personnes, base 2020).**
- **Agriculture** : 5,67 M (29,2 %) en 1949, puis 2,82 M (13,3 %) en 1970, 1,30 M en 1990 et 0,69 M (2,3 %) en 2025.
- **Industrie hors construction** : la part forme un plateau de 24–25 % de 1949 à 1975 (25,1 % en 1964 comme en 1974). Elle tombe ensuite à 18,4 % (1990), 11,5 % (2010) et 10,1 % (2025).
- **Pic de l'industrie en niveau, en 1974** :
  - hors construction : 5,52 M ;
  - manufacturier : 5,25 M (23,8 %) ;
  - y compris construction : 7,51 M (34,1 %, part maximale en 1973–74).
- **Industrie hors construction en 2025** : 3,11 M, soit −44 % par rapport à 1974. Le niveau est stable depuis 2015 (2,98 M) et remonte légèrement après 2020.
- **Services** : 41,1 % (1949), 52,9 % (1970), 68,6 % (1990), 78,7 % (2010), 81,1 % (2025).
- Ce sont les services, et non la désindustrialisation, qui expliquent la quasi-totalité de la croissance de l'emploi total : de 19,4 M à 30,6 M.
- **Désaccord** : un cours de lycée (secondaire, non retenu) parle de « 8,3 millions d'actifs dans l'industrie » en 1975. Ce chiffre englobe probablement la construction et des actifs au sens du recensement. Il est **NON VÉRIFIÉ** et incompatible avec l'INSEE (7,3 M y compris construction en 1975).

**F7. Le pic de l'emploi industriel (GGDC, persons engaged, `data/A_pics_emploi_industriel.csv`).**

| Pays | Part manufacturière maximale | Industrie y c. construction, part maximale |
|---|---|---|
| RFA | 35,8 % (1970) | 46,9 % (1965) |
| Royaume-Uni | 32,2 % (1961) | 45,9 % (1955) |
| Italie | 29,2 % (1979) | 38,6 % (1974) |
| Corée | 28,1 % (1988) | 36,2 % (1991) |
| Pays-Bas | 26,4 % (1963) | 38,3 % (1964) |
| France | 25,8 % (1973) | 37,1 % (1973) |
| États-Unis | 25,6 % (1953, début de série) | – |
| Japon | 24,6 % (1973) | – |
| Chine | 20,2 % (1958, Grand Bond, artefact) ; ~19 % en 2010 | – |
| Inde | 12,5 % (2002) | – |

- Pour le Royaume-Uni, le vrai pic de l'industrie au sens large est plus ancien : environ 44–47 % de 1911 à 1955 (Broadberry, HRV).
- Pour la France, GGDC (37,1 %) dépasse l'INSEE (34,1 %), avec la même année de pic, 1973. Les sources et le champ diffèrent : GGDC suit l'ancienne base des comptes.

**F8. Désindustrialisation prématurée (`rodrik2016premature`, chiffres du WP NBER 20935).**
- Sur un panel de 42 pays, la part de l'emploi manufacturier culmine autour de 20 % à environ 5 500 $ de 1990. La part réelle de la VA manufacturière ne culmine qu'au-delà de 70 000 $.
- Tableau 9, pic de l'emploi manufacturier : **21,5 % à 12 088 $ avant 1990, contre 18,9 % à 4 447 $ après 1990**.
- Pic de la VA réelle : 27,9 % à 49 021 $, puis 24,1 % à 22 026 $.
- La Grande-Bretagne, la Suède et l'Italie ont culminé vers 14 000 $. L'Inde et de nombreux pays d'Afrique subsaharienne culminent vers 700 $.
- Depuis 1990, le pic d'emploi survient à environ un tiers du revenu des pionniers.
- Cohérent avec nos données : Inde 12,5 % au maximum, Chine vers 19–20 %, contre 32–36 % au Royaume-Uni et en RFA.

**F9. Valeur ajoutée : la montée des services est pour une bonne part un effet de prix (Baumol).**
- **France** (`insee2026va`, volumes chaînés aux prix de 2020) :
  - services : 48,9 % de la VA en 1949, 79,4 % en 2025 en valeur, soit **+30 points** ; en volume, seulement d'environ 74 % à 81 %, soit **+7 points** ;
  - industrie y compris construction : 33,6 % puis 19,0 % en valeur ; en volume, 22,6 % puis 17,6 %, avec un maximum de 27,8 % en 1974 ;
  - manufacturier : 26,2 % puis 11,2 % en valeur, mais environ 11–13 % en volume sur toute la période ;
  - agriculture : 17,5 % puis 1,6 % en valeur ; 3,1 % puis 1,4 % en volume.
- **États-Unis** (GGDC, prix 2005) : la part manufacturière de la VA passe de 25,9 % (1950) à 11,1 % (2010) en valeur, mais **reste à 11–13 % en volume** sur toute la période. Rodrik le confirme : le prix relatif des biens manufacturés a plus que diminué de moitié depuis le début des années 1960, et la part manufacturière réelle est restée constante.
- **Japon et Royaume-Uni** : même schéma, plus atténué.
- **Inde** : les parts nominales et en volume restent proches. Le différentiel de productivité entre industrie et services y est faible.
- **Mise en garde** : HRV (2014), sur EU KLEMS, jugent les profils nominaux et réels « qualitativement assez semblables » : services en hausse, agriculture en baisse dans les deux mesures. L'effet de prix modifie l'**ampleur**, pas le **sens**, sauf pour l'industrie : sa part réelle est stable ou en bosse tardive, sa part nominale en baisse.
- **Exception coréenne** : l'industrie y atteint environ 45 % de la VA réelle, avec une forte baisse du prix relatif des biens manufacturés (HRV ; Rodrik parle d'une baisse « de 250 % »).

**F10. L'agriculture a toujours une part de VA inférieure à sa part d'emploi aux bas niveaux de revenu.**
- Angleterre, 1381 : 57 % de l'emploi pour 45,5 % de la VA (BCV). France, 1949 : 29 % de l'emploi pour 17,5 % de la VA (INSEE). Inde, 2010 : 55 % de l'emploi pour 19 % de la VA (GGDC).
- Les services ne descendent jamais sous ~10 % de l'emploi ni sous ~20 % de la VA dans les séries historiques (HRV).

## Désaccords entre sources

1. **France vers 1800** : deux tiers d'agriculteurs selon Marchand et Thélot (via Véron), 59,2 % selon Allen.
2. **Angleterre 1560–1820** : Clark (2012) trouve 59–61 % d'agriculteurs en 1560–1660 et 42 % en 1817. BCV trouvent 38,9 % en 1700 et 31,4 % en 1813–20 (Shaw-Taylor et Wrigley corrigés, BCV tableau 9). L'écart tient aux femmes et à la classification des mineurs.
3. **France 1954–1968** : selon le recensement (Mitchell/HRV), l'industrie représente 35,5 % puis 40,4 % des actifs. Selon les comptes nationaux de l'INSEE, 30,4 % puis 33,3 %. Les services font 38–44 % dans le premier cas, 43–52 % dans le second. Les champs diffèrent : population active ou emploi, avec un classement différent des artisans, des transports, etc.
4. **France 1946–1949** : 36,0 % d'agriculteurs au recensement de 1946, 29,2 % selon l'INSEE en 1949. Le traitement des aides familiaux agricoles diffère probablement (**NON VÉRIFIÉ**).
5. **États-Unis 2010** : industrie à 14,6 % selon GGDC (persons engaged), 19,5 % selon l'OIT modélisée. Japon 2010 : 23,8 % contre 25,5 %. Les estimations OIT tendent à donner plus d'industrie aux pays riches (enquêtes emploi ou établissements ? **NON VÉRIFIÉ**).
6. **Japon** : la décomposition BGZ (tableau 7) range une « facilitating industry » de 1 à 6 % que j'ai classée en services. Ce classement est **NON VÉRIFIÉ**, et en 1950 HRV donnent 22,7 % d'industrie contre 21,9 % pour BGZ.

## Ruptures de série et limites

- **HRV France** : recensements de Mitchell jusqu'en 1968, EU KLEMS à partir de 1970. Saut visible : l'industrie passe de 40,4 % à 35,9 %. Ne pas raccorder sans le signaler.
- **INSEE base 2020** : séries rétropolées depuis 1949. L'emploi a été révisé lors de campagnes antérieures : la note méthodologique 2017 signale une révision de 1949–2016, non lue en détail. L'année 2025 est provisoire.
- **Volumes chaînés INSEE** : non additifs. En 1949, la somme des composantes dépasse le total de ~8 %. Nos parts en volume sont normalisées par la somme des quatre agrégats. Les niveaux anciens dépendent de cette convention : retenir les ordres de grandeur, pas la décimale.
- **Volumes GGDC à base fixe (2005)** : ils sont très déformés loin de la base. Corée 1953 : services à 74 % en volume contre 40 % en nominal. Chine 1953 : agriculture à 77 % en volume contre 47 % en nominal. À n'utiliser que pour les pays riches et après 1960.
- **GGDC Chine** : 1958–1962 (Grand Bond en avant) produit des pics artificiels, avec 20,2 % de manufacturier en 1958 puis 82,5 % d'agriculteurs en 1963.
- **Allemagne** : RFA seule jusqu'en 1990 dans Broadberry et GGDC ; Allemagne réunifiée dans l'OIT (1991+).
- **Avant 1800** : agriculture seule (Allen), sauf l'Angleterre qui a trois secteurs (BCV). **Trou** : Pays-Bas et Italie du Nord n'ont pas de ventilation industrie/services vérifiée avant 1800. Pour la Hollande en 1510/14, van Zanden (2002) parle d'une économie « déjà très moderne », mais la part agricole précise est **NON VÉRIFIÉE** (article non accessible). Il faudrait aussi consulter Chilosi et Ciccarelli (Banca d'Italia QSE 47, 2021) pour l'Italie de 1861 ; c'est une piste non exploitée.
- **Rodrik** : chiffres lus dans le WP NBER de 2015 ; la version publiée dans JEG (2016) peut différer légèrement.
- **OIT modélisée** : une partie est imputée. 2025 est exclu car il s'agit d'une projection.

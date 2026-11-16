# Thème C : énergie, matières et transformation structurelle

Notes de recherche pour l'article « De la Renaissance à la société de services ».
Consultation des sources : 2026-11-08. Références : `notes/C.bib`. Données : `data/C_*.csv`.

Conventions :
- **[lu]** : chiffre lu dans la source primaire (fichier de données ou PDF).
- **[résumé]** : chiffre tiré du résumé officiel de l'article.
- **[secondaire]** : chiffre rapporté par une source secondaire concordante.
- **NON VÉRIFIÉ** : chiffre non confirmé, à contrôler avant de l'utiliser.

---

## 0. Fichiers de données produits

| Fichier | Contenu | Source principale |
|---|---|---|
| `data/C_energie_longue_periode.csv` | Énergie par source (PJ et GJ/hab), en format long. Angleterre-Galles 1560-2009, France, Allemagne, Pays-Bas 1800-2009, Italie 1861-2009, Royaume-Uni (Fouquet) 1500-2010 en totaux seulement. Énergies traditionnelles comprises. | Warde 2007 ; Kander, Malanima et Warde 2013, via Rubio-Varas et Muñoz-Delgado 2019 (Mendeley) ; Fouquet 2014 |
| `data/C_energie_par_hab_recent.csv` | Énergie primaire par habitant (kWh, GJ), TWh, intensité kWh/$, part fossile ; 1965-2024 ; FR, RU, DE, US, CN, IN, IT, JP, Monde | OWID energy-data (EI Statistical Review 2025, EIA), méthode de substitution |
| `data/C_energie_mondiale_par_source.csv` | Monde 1800-2025, TWh par source, biomasse traditionnelle comprise | OWID (EI 2026 ; Smil 2017) |
| `data/C_france_empreinte_carbone.csv` | France 1990-2025 : inventaire territorial (Secten), empreinte, part importée, t/hab, plus l'édition d'octobre 2025 pour comparaison | SDES, Chiffres clés du climat, édition 2026 |
| `data/C_emissions_conso_prod_pays.csv` | CO2 de production et de consommation, 1990-2024, 8 pays et le monde | OWID co2-data (Global Carbon Budget 2025) |
| `data/C_empreinte_matieres.csv` | France 2008-2023 : RMC par catégorie, DMC, PIB ; comparaison européenne 2023 | SDES, juin 2026 (Eurostat, outil RME) |
| `data/C_depenses_energie_part_PIB.csv` | Repères de la dépense énergétique en % du PIB (États-Unis 1850-2012, monde, Royaume-Uni) | Fizaine et Court 2016 ; King et al. 2015 |

**Avertissement de méthode (électricité primaire).** On peut comptabiliser l'énergie primaire de trois façons, qui ne se raccordent pas :
1. **Substitution** (OWID, Energy Institute) : chaque kWh nucléaire, hydraulique, éolien ou solaire est compté comme l'énergie fossile qu'il aurait fallu brûler pour le produire, avec un rendement de l'ordre de 36-40 %.
2. **Contenu physique** (AIE, Eurostat, SDES) : le nucléaire est compté à la chaleur du réacteur (rendement de 33 %) ; l'hydraulique, l'éolien et le solaire sont comptés à l'électricité produite.
3. **Contenu électrique** (base Kander et al.) : toute électricité primaire est comptée à l'électricité produite. Par exemple, le nucléaire français de 2000 vaut 1 510 PJ, soit environ 415 TWh × 3,6.

Pour la France, très nucléarisée, l'écart est énorme. En 2000, on obtient environ 124 GJ/hab dans la base Kander et 189 GJ/hab chez OWID (substitution) [lu, nos deux CSV]. **Il ne faut jamais coller les deux séries sans le dire.** De plus, la base Kander inclut la nourriture humaine et le fourrage des animaux, ce que ne font pas les statistiques modernes.

---

## 1. Faits stylisés

### A. Énergie sur longue période

**F1. L'économie organique : un plafond bas et stable.**
- En Angleterre et Galles, la consommation passe de 20,0 GJ/hab en 1560 à 17,4 en 1600 [lu, Warde 2007, App. I].
- En 1850 encore, plusieurs pays du continent restent autour de 18-22 GJ/hab : Italie 18,0 GJ (1861) et 18,8 GJ (1900), France 21,1 GJ, Allemagne 18,0 GJ, Pays-Bas 24,9 GJ [lu, `C_energie_longue_periode.csv`].
- Ces niveaux reposent presque entièrement sur la biomasse. France 1800 : bois 65 %, nourriture humaine 20 %, fourrage 10 %, charbon 4 %. Italie 1861 : bois 51 %, nourriture 21 %, fourrage 19 % [lu].
- C'est l'« économie organique » de Wrigley (2010) : chaleur et travail mécanique dépendent de la photosynthèse, donc des surfaces.

**F2. L'exception anglaise est précoce et charbonnière.**
- En Angleterre et Galles, le charbon fournit déjà 10 % de l'énergie en 1560, 49 % en 1700 et 77 % en 1800 [lu, Warde 2007 et Kander et al.].
- La consommation par habitant passe de 30,5 GJ en 1700 à 50,8 GJ en 1800 (Warde), puis à 94,9 GJ en 1850 et 146 GJ en 1900 (Kander) [lu].
- Selon Warde (2007, tableau 6), les fossiles fournissent en 1850 :

  | Pays | Part des fossiles en 1850 |
  |---|---|
  | Angleterre et Galles | 91 % |
  | Pays-Bas | 41 % |
  | Italie | 7 % |
  | Suède | 2 % |
  | Espagne | 2 % |

  [lu]
- Warde résume : la consommation par habitant a été multipliée par environ 10 de 1600 à 2000, mais par 3,5 seulement de 1800 à 2000, parce que l'Angleterre était déjà très haut en 1800. Le reste de l'Europe a fait ce facteur 10 après 1800 [lu, Warde 2007, p. 72].
- Pour Wrigley, remplacer le charbon de 1800 aurait demandé environ un tiers de la surface de la Grande-Bretagne en forêt, ou 15 millions d'acres. Ce chiffre vient de recensions [secondaire] et reste **NON VÉRIFIÉ** dans le livre.

**F3. Rattrapage continental, puis plateau ou recul après les chocs pétroliers.**
- Allemagne : de 18 GJ/hab (1850) à 74 (1900), 173 (1973) et 143 (2009). Charbon : 85 % du total en 1900.
- France : de 49 GJ/hab (1900) à 68 (1950), 137 (1973) et 123 (2009).
- Italie : de 24 GJ/hab (1950) à 96 (1973) et 114 (2009).

  [lu, base Kander, contenu électrique, nourriture comprise]
- Avec la méthode de substitution (OWID), l'énergie primaire par habitant culmine dans les pays riches puis recule :

  | Pays | Pic (GJ/hab) | 2024 (GJ/hab) |
  |---|---|---|
  | Royaume-Uni | 171 (1973) | 101 |
  | Allemagne | 202 (1979) | 136 |
  | États-Unis | 341 (1979) | 277 |
  | France | 189 (2001) | 136 |
  | Japon | 179 (2005) | 140 |

  [lu, `C_energie_par_hab_recent.csv`]
- La Chine (124 GJ/hab) et le monde (78 GJ/hab) sont à leur maximum historique en 2024 [lu].
- Ce recul est **territorial**. Il ne compte pas l'énergie contenue dans les biens importés (voir F12).

**F4. À l'échelle mondiale : des additions plus que des substitutions.**
- Le charbon, le pétrole et le gaz atteignent tous leur maximum historique en 2025 :

  | Source | 2025 (TWh) | 2000 (TWh) |
  |---|---|---|
  | Charbon | 46 100 | 27 500 |
  | Pétrole | 55 800 | 43 000 |
  | Gaz | 41 900 | 24 000 |

  [lu, OWID d'après EI 2026, méthode de substitution]
- La biomasse traditionnelle (estimation de Smil, figée par OWID à sa valeur de 2015) reste d'environ 11 000 TWh, contre 5 600 TWh en 1800.
- En part relative, les fossiles reculent : 81,3 % de l'énergie primaire mondiale en 2024, contre 93,7 % en 1965 [lu, OWID]. En valeur absolue, ils continuent de croître.
- C'est la base empirique de Fressoz (2024, *Sans transition*) : l'histoire de l'énergie est faite d'additions et de symbioses. Par exemple, le charbon a longtemps consommé du bois pour les étais de mine. Selon Reporterre, cité par une recension, les mines anglaises consommaient environ 4,5 millions de m³ de bois d'étai vers 1900, plus que le bois brûlé en Angleterre vers 1750 (environ 3,6 millions de m³) [secondaire, **NON VÉRIFIÉ** dans le livre].
- Objections à Fressoz :
  - À l'échelle nationale, des substitutions réelles existent. Le charbon passe de 87,9 % de l'énergie « moderne » d'Angleterre et Galles en 1950 à 10,5 % en 2000 (Warde, tableau 5). Au Royaume-Uni, le charbon recule aussi en valeur absolue, de 146 Mtep en 1950 à 39 Mtep en 2000 [lu, série Fouquet].
  - Le vocabulaire de la « transition » désigne des parts, pas des niveaux.

**F5. Le prix des services énergétiques s'effondre plus vite que celui de l'énergie.**
- Au Royaume-Uni, le prix réel de l'éclairage a été divisé par environ 3 000 entre 1800 et 2000 (par environ 30 entre 1800 et 1900).
- Sur la même période, la consommation totale de lumière a été multipliée par environ 40 000 (le « 220 par habitant » noté ici précédemment était une erreur ; Fouquet et Pearson 2006 donnent environ 6 500 par habitant) ; le revenu par habitant a été multiplié par environ 10 [lu, Fouquet et Pearson 2012].
- C'est le mécanisme central pour comprendre que la part de l'énergie dans le PIB peut baisser alors que les services énergétiques explosent.

### B. Part de l'énergie dans le PIB

**F6. La dépense énergétique a beaucoup varié en part du PIB, et ses pics coïncident avec les crises.**
- États-Unis [lu, Fizaine et Court 2016, `C_depenses_energie_part_PIB.csv`] :

  | Période | Dépense énergétique (% du PIB) |
  |---|---|
  | 1850 | 16 % (dont bois 14 points) |
  | vers 1900 | 8 % |
  | 1910-1945 | environ 14 % |
  | 1945 → 1973 | de 8 % à 4 % |
  | 1974 | 10 % |
  | 1979 | 14,5 % |
  | 1998 | 4,2 % (minimum) |
  | 2008 | 7,8 % |
  | 2010-2012 | environ 7 % |
  | moyenne 1850-1950 | 11 % |
  | moyenne 1950-2012 | 5,7 % |

- Monde (King et al. 2015, cité par Fizaine et Court) : 10,3 % en 1979, 3,0 % en 1998, 8,1 % en 2008.
- Royaume-Uni, fin du Moyen Âge (d'après Fouquet) : 30-40 % du produit hors nourriture humaine, 50-70 % nourriture humaine comprise. En 1850, le charbon seul pèse 9,5 % du PIB au Royaume-Uni, contre 2 % aux États-Unis et 1,5 % dans le monde.
- **Seuil** : au-delà d'environ 11 % du PIB (IC à 95 % : 9-13,1 %), la croissance américaine devient nulle sur 1960-2010. Cela correspond à un EROI sociétal minimal d'environ 11:1. Les tests de Granger vont de la part de la dépense vers la croissance [lu].
- Bashmakov (2007) propose une « loi » de stabilité du ratio, avec un seuil de 8-10 % aux États-Unis. Pour Fizaine et Court, cette loi tient après 1945 mais pas sur le très long terme [lu].

### C. Découplage

**F7. Intensité énergétique : forte baisse, découplage relatif net.**
- kWh d'énergie primaire par dollar international (OWID, substitution, PIB Maddison) [lu] :

  | Pays | 1965 | 2022 | Évolution |
  |---|---|---|---|
  | France | 1,85 | 0,86 | -53 % |
  | Royaume-Uni | 2,74 | 0,77 | -72 % |
  | États-Unis | 3,47 | 1,36 | -61 % |
  | Chine | 1,71 | 1,65 | -4 %, pic de 2,83 en 1977 |

- Ces chiffres sont cohérents avec le fait stylisé de Csereklyei et al. (2016) : l'élasticité de l'énergie au revenu est inférieure à 1, et l'intensité baisse dans les pays qui s'enrichissent [résumé].

**F8. Découplage absolu territorial réel pour l'énergie et le CO2 dans plusieurs pays riches depuis 1990.**
- Évolutions 1990-2022 (OWID ; PIB Maddison 2023) [lu, calcul] :

  | Pays | PIB | Énergie primaire | CO2 de production | CO2 de consommation |
  |---|---|---|---|---|
  | France | +63 % | -13 % | -25 % | -10 % |
  | Royaume-Uni | +74 % | -20 % | -48 % | -25 % |
  | États-Unis | +111 % | +17 % | -1 % | +10 % |

- **Attention** : le PIB Maddison de l'Allemagne donne +94 % sur 1990-2022, ce qui paraît anormalement élevé (problème de raccord de la réunification ?). Valeur **NON VÉRIFIÉE**, à ne pas citer sans contrôle.
- Les deux revues systématiques vont dans ce sens, avec des réserves :
  - Haberl et al. (2020), 835 articles : le découplage relatif est fréquent pour les matières et les GES, mais pas pour l'exergie utile. Le découplage absolu durable est rare ; il est récent dans quelques pays pour le CO2 de production, et plus faible pour le CO2 de consommation. Les taux observés sont insuffisants pour les objectifs climatiques [résumé].
  - Vadén et al. (2020), 179 articles : il existe des preuves de découplage absolu entre CO2 et PIB, mais aucune de découplage absolu des ressources à l'échelle d'une économie [résumé].

### D. Matières

**F9. Matières : extraction mondiale en forte hausse.**
- Selon le Global Resources Outlook 2024 de l'UNEP et de l'International Resource Panel [secondaire, rapport non lu directement] :
  - l'extraction mondiale passe de 30 Gt en 1970 à 106 Gt en 2020, soit plus de 2,3 % par an ;
  - elle pourrait augmenter jusqu'à +60 % d'ici 2060 par rapport à 2020 (environ 160 Gt) ;
  - l'extraction et la transformation des ressources représentent plus de 55 % des émissions de GES ;
  - les pays à haut revenu consomment 6 fois plus de matières par habitant que les pays à bas revenu.
- Wiedmann et al. (2015, PNAS, 186 pays) [résumé] :
  - en équivalent matières premières, les flux importés pèsent en moyenne environ 3 fois la masse physique des biens échangés ;
  - +10 % de PIB s'accompagnent de +6 % d'empreinte matières ;
  - le découplage affiché par les indicateurs territoriaux (DMC) est surestimé.

**F10. France : empreinte matières en baisse, mais supérieure à la consommation intérieure.**
- Empreinte (RMC) : de 1 102 Mt (17,2 t/hab) en 2008 à 835 Mt (12,2 t/hab) en 2023, soit -24 % en masse [lu, SDES 2026].
- Consommation intérieure (DMC) : de 13,7 t/hab à 10,7 t/hab.
- Répartition de l'empreinte en 2023 : minéraux non métalliques 5,8 t/hab, biomasse 3,5, combustibles fossiles 1,9, minerais métalliques 1,0 t/hab.
- En équivalent matières premières, les importations pèsent 643 Mt, contre 294 Mt en masse brute (×2,2) [lu].
- Productivité matières (PIB/RMC) : +43 % entre 2009 et 2023 [lu].
- Comparaisons 2023 : UE-27 13,7 t/hab ; Pays-Bas 7,8 ; Allemagne 12,4 ; Finlande 38,4 [lu].
- **Révisions** : l'édition 2024 donnait 13,4 t/hab pour 2022 ; l'édition 2026 donne 12,9 t/hab, après un changement de source pour les flux internationaux (environ -4 % sur la RMC).
- La baisse 2022-2023 des fossiles (-24 %) pèse lourd dans la tendance récente. Elle tient en partie à la conjoncture (prix de 2022-2023).

### E. Carbone

**F11. France : l'empreinte carbone dépasse les émissions territoriales d'environ 60 %, et la moitié est importée.**
- SDES, édition 2026 [lu, `C_france_empreinte_carbone.csv`] :

  | Année | Territorial (Mt CO2e) | Empreinte (Mt CO2e) | Part importée | Empreinte par habitant |
  |---|---|---|---|---|
  | 1990 | 547 | 705 | 40 % | 12,1 t |
  | 2008 (pic de l'empreinte) | 530 | 821 | 51 % | 12,8 t |
  | 2019 | 438 | 639 | 48 % | 9,5 t |
  | 2025 (provisoire) | 359 | 571 | 52 % | 8,3 t |

- Évolution 1990-2025 :
  - émissions territoriales : -34 % ;
  - empreinte : -19 % ;
  - émissions intérieures hors export : -35 % ;
  - émissions importées : **+5 %** (296 Mt contre 282 Mt).
- La désindustrialisation déplace donc une partie des émissions sans les supprimer.
- En 2023, les importations viennent de l'UE hors France (13 % de l'empreinte), de la Chine (11 %), des États-Unis (3 %) et de la Russie (3 %) [lu, page SDES d'octobre 2025].
- **Révisions** : l'empreinte 2023 valait 644 Mt dans l'estimation de novembre 2024, 583 Mt en octobre 2025 et 590 Mt dans l'édition 2026. Toujours citer l'édition.

**F12. Comparaisons internationales : les pays riches et désindustrialisés sont importateurs nets de CO2.**
- CO2 fossile et ciment seul, Global Carbon Budget 2025 via OWID, 2023 [lu] :

  | Pays | Production (Mt CO2) | Consommation (Mt CO2) | Écart | Par habitant (prod. → conso.) |
  |---|---|---|---|---|
  | France | 270 | 407 | +51 % | 4,1 → 6,1 t |
  | Royaume-Uni | 308 | 487 | +58 % | 4,5 → 7,1 t |
  | Allemagne | 594 | 768 | +29 % | 7,0 → 9,1 t |
  | États-Unis | 4 918 | 5 432 | +10 % | 14,3 → 15,8 t |
  | Chine | 12 172 | 10 857 | -11 % (exportatrice nette) | |

- Le Royaume-Uni est le cas le plus net : CO2 de production -49 % sur 1990-2023, mais CO2 de consommation -27 % seulement [lu].
- Ces chiffres ne sont pas comparables à ceux du SDES : périmètre CO2 seul contre tous GES, et méthode MRIO du GCP contre méthode SDES-Insee.

**F13. La « tertiarisation » ne dématérialise pas : le numérique pèse, et vite.**
- Monde (AIE, Energy and AI, 2025) [lu, résumé exécutif] :
  - les centres de données consomment environ 415 TWh en 2024, soit environ 1,5 % de l'électricité mondiale ;
  - la consommation devrait plus que doubler, vers environ 945 TWh, d'ici 2030 ;
  - parts en 2024 : États-Unis 45 %, Chine 25 %, Europe 15 %.
- France (ADEME, janvier 2025, données 2022) [lu] :
  - le numérique pèse 29,5 Mt CO2e, soit 4,4 % de l'empreinte carbone ;
  - il consomme 11 % de l'électricité (51,5 TWh, 65 TWh avec les centres de données à l'étranger) et 1,7 t de ressources par habitant ;
  - répartition : terminaux 50 %, centres de données 46 %, réseaux 4 % ; fabrication 60 % ;
  - environ 53 % des usages sont hébergés à l'étranger.
- L'étude précédente (données 2020) donnait 17,2 Mt (2,5 %). La hausse vient surtout de l'**extension du périmetre** aux centres de données étrangers, pas seulement de la croissance des usages.

**F14. Les « quatre piliers » matériels (Smil 2022).**
- Ciment, acier, plastiques et ammoniac restent massivement fossiles.
- Ordres de grandeur annuels rapportés par des résumés, fin des années 2010 : ciment environ 4,5 Gt, acier environ 1,8 Gt, plastiques environ 370 Mt, ammoniac environ 150 Mt [secondaire ; seul l'acier est corroboré par une recension]. **NON VÉRIFIÉ** dans le livre.
- À utiliser comme illustration qualitative : une économie de services repose sur un socle matériel qui ne se « tertiarise » pas.

---

## 2. Le débat énergie-croissance

### 2.1 Le cœur technique : élasticité ou part de coût ?

Soit une fonction de production Y = F(K, L, E). L'**élasticité de production** de l'énergie, ε_E = ∂ln Y / ∂ln E, mesure la variation du PIB quand l'énergie varie de 1 %.

Le **théorème des parts de coût** (Hulten 1978 ; tradition de la comptabilité de la croissance de Denison et Solow) dit ceci : en concurrence parfaite, à rendements constants et pour de petites variations, les entreprises égalisent productivité marginale et prix. On a alors ε_E = p_E·E / (p·Y), c'est-à-dire la part de l'énergie dans les coûts. Dans les pays de l'OCDE, cette part vaut aujourd'hui environ 5-8 % (Lindenberger et al. 2017 ; Fizaine et Court 2016 pour les États-Unis : 4,2-7,8 % entre 1998 et 2012). D'où l'argument standard : « une baisse de 10 % de l'énergie ne coûte qu'environ 0,5-0,8 % de PIB ».

Tout le débat porte sur la validité de cette égalité pour l'énergie.

### 2.2 Camp « biophysique » : l'énergie est un facteur sous-estimé

| Auteurs | Données et méthode | Résultat clé | Statut |
|---|---|---|---|
| Giraud et Kahraman (2014) | 33 pays, 1970-2011, modèle à correction d'erreur, cointégration, tests de Granger | Dépendance de long terme du PIB à l'énergie primaire « bien supérieure » à la part de coût. Ordre de grandeur cité : environ 0,6 (de 0,5 à 0,7 dans la plupart des pays de l'OCDE), contre une part de coût d'environ 8 %. Causalité de Granger de l'énergie vers le PIB. | Document de travail du CES. Valeurs **NON VÉRIFIÉES** dans les tableaux (le PDF HAL est bloqué ; chiffres issus d'un résumé IAEE et de diapositives). |
| Ayres et Warr (2005, 2009) | États-Unis (et Japon) au XXe siècle ; « travail utile » = exergie × rendement de conversion, utilisé comme facteur | Avec le travail utile, le résidu de Solow se réduit fortement : le « progrès technique » est en grande partie un gain de rendement thermodynamique. | Livre et articles de revue. Ampleur précise **NON VÉRIFIÉE**. |
| Kümmel ; Lindenberger et Kümmel (2011) ; Lindenberger et al. (2017) | Allemagne, Japon, États-Unis depuis 1960, fonction LinEx, élasticités estimées sans imposer les parts de coût | Élasticité de l'énergie bien supérieure à sa part de coût (environ 5 %) ; élasticité du travail bien inférieure à sa part (environ 70 %). | Revues (Energy, BPRQ). Valeurs numériques **NON VÉRIFIÉES**. |
| Keen, Ayres et Standish (2019) | Argument théorique | L'énergie entre dans le capital et dans le travail. Sans énergie, pas de production. Ils proposent une Cobb-Douglas fondée sur l'énergie et des exposants calibrés sur des comparaisons entre pays plutôt que sur les parts de coût. | Note théorique (Ecological Economics). |
| Fizaine et Court (2016) | États-Unis 1850-2012, dépense énergétique / PIB, MCO et Granger | Seuil d'environ 11 % du PIB au-delà duquel la croissance devient nulle ; EROI minimal d'environ 11:1. | Energy Policy, revue à comité de lecture. |
| Giraud et al. : GEMMES (Bovari, Giraud et Mc Isaac 2018) | Modèle stock-flux cohérent Goodwin-Keen : dette privée, partage salaire/profit, dommages climatiques | Le réchauffement ou une transition trop brusque poussent à l'endettement privé et menacent la stabilité financière ; +2 °C hors d'atteinte sans émissions négatives. | Ecological Economics. C'est un modèle de scénarios, pas une estimation de l'élasticité. |
| Jancovici / The Shift Project | Corrélations PIB-énergie (souvent pétrole) en séries mondiales ; prospective d'approvisionnement | La production des 16 premiers fournisseurs de pétrole de l'UE serait inférieure de 10 à 20 % à celle de 2019 dans les années 2030, donc risque de contrainte sur le PIB européen [secondaire]. | **Non académique** : think tank et vulgarisation, pas d'évaluation par les pairs. Utile comme position publique en France, pas comme preuve. |

Arguments théoriques du camp biophysique :
- L'énergie est **essentielle**, au sens où l'élasticité de substitution est faible : on ne remplace pas l'énergie par du capital à l'infini.
- Les marchés de l'énergie ne sont pas concurrentiels (rentes, OPEP, prix régulés) ; or le théorème suppose la concurrence.
- La part de coût mesure un **prix**, pas une **contribution physique**. Les céréales sont aussi une petite part du PIB, et personne n'en conclut qu'elles sont peu importantes.

### 2.3 Camp « standard » (ou synthèse de Stern) : l'énergie compte surtout quand elle est rare

| Auteurs | Données et méthode | Résultat clé |
|---|---|---|
| Stern (2011), revue | Synthèse des modèles et de l'économétrie des séries temporelles | Énergie et PIB sont cointégrés, et l'énergie cause le PIB au sens de Granger quand le capital est inclus : Stern **concède** donc le lien statistique. Mais quand l'énergie est abondante, son effet sur la croissance est faible. L'intensité baisse surtout par le progrès technique et par le passage à des énergies de meilleure qualité (électricité). |
| Stern et Kander (2012) | Suède, 200 ans, Solow étendu avec CES | Élasticité de substitution entre agrégat capital-travail et énergie inférieure à 1. Énergie rare : la production est bridée (régime malthusien). Énergie abondante : on retrouve Solow comme cas limite. L'énergie est un facteur majeur de la croissance suédoise avant 1950 ; ensuite, le progrès technique augmentant le travail domine. |
| Kander et Stern (2014) | Suède 1850-1950, CES emboîtée, comptabilité de la croissance | Avant 1890, l'innovation dans les énergies **traditionnelles** contribue plus, car leur part de coût est plus grande. Après 1890, l'énergie moderne contribue davantage, mais le progrès technique augmentant le travail devient le premier moteur. Dans la version de travail, énergie et progrès technique augmentant l'énergie expliquent plus d'un tiers de la croissance [**NON VÉRIFIÉ** dans la version publiée]. |
| Csereklyei, Rubio-Varas et Stern (2016) | 99 pays, 1971-2010, plus données historiques | L'élasticité de l'énergie au revenu est inférieure à 1, l'intensité converge et la part de coût de l'énergie baisse sur le long terme. |
| Hulten (1978) | Théorie de la comptabilité de la croissance | Effet d'un choc ≈ part de coût (au premier ordre). |
| Bachmann et al. (2022/2024) ; Moll, Schularick et Zachmann (2023) | Allemagne, choc gazier russe, ex ante (modèle multisectoriel) puis ex post | Ex ante : perte de 0,5 % à 3 % du PIB. Ex post : -20 % de gaz consommé (industrie -26 %, ménages -17 %), une légère contraction d'un trimestre, puis stagnation. La production industrielle se découple de celle des secteurs énergo-intensifs. C'est le test le plus récent, et il est favorable au camp « substitution ». |

Le **pont théorique** est Baqaee et Farhi (2019). Le théorème de Hulten n'est vrai qu'au **premier ordre**. Avec des complémentarités (élasticité de substitution faible), l'effet d'un **grand** choc sur un intrant à faible part de coût est très supérieur à sa part. Les deux camps peuvent donc avoir raison selon la **taille** du choc et l'**horizon** :
- petits chocs, long terme, substitution possible : la part de coût est un bon guide ;
- grands chocs, court terme, faible substituabilité : l'énergie est quasi limitative.

Kümmel, Grahl et Lindenberger (2022) ont répondu à Bachmann et al. précisément sur ce point. Le résultat ex post allemand (Moll et al. 2023) suggère qu'une élasticité faible mais **non nulle** suffit à rendre le choc gérable, du moins avec accès aux marchés mondiaux.

### 2.4 Faiblesses de chaque camp

**Faiblesses du camp biophysique :**
1. **Causalité inverse et variable omise.** Les régressions de cointégration et de Granger du PIB sur l'énergie ne distinguent pas bien « l'énergie cause la croissance » de « la croissance tire la demande d'énergie ». Stern lui-même ne trouve une causalité robuste qu'en système multivarié, avec le capital.
2. **Élasticité élevée et part de coût faible sont difficiles à concilier** sans expliquer qui capte la rente. Si l'énergie « produit » 60 % du PIB mais n'en coûte que 6 %, il faut un mécanisme (monopsone, externalité, mesure) ; il est rarement modélisé.
3. **Fonctions estimées sur séries non stationnaires et colinéaires** (K, L et E croissent ensemble) : les élasticités sont fragiles et dépendent de la spécification (LinEx, Cobb-Douglas).
4. **Seuils** (11 % de Fizaine et Court ; 8-10 % de Bashmakov) : ils sont estimés surtout sur les États-Unis, avec peu d'épisodes (1974, 1979-1981, 2008). La causalité passe aussi par la politique monétaire (réponse de la Fed aux chocs pétroliers).
5. **Les positions publiques (Jancovici / Shift)** extrapolent souvent des corrélations mondiales et des prévisions de pic pétrolier dont le passé est chargé de fausses alertes.

**Faiblesses du camp standard :**
1. **Le théorème des parts de coût est un résultat d'équilibre marginal.** Il ne dit rien des grands chocs, ni du très long terme où l'énergie a transformé les possibilités de production (Révolution industrielle). Stern et Kander (2012) le reconnaissent pour la période pré-1950.
2. **Comptabilité monétaire.** La baisse de la part de coût reflète la baisse des prix (F5 : éclairage divisé par 3 000), pas une moindre dépendance physique.
3. **Le découplage est mesuré sur un périmètre territorial.** Il ignore l'énergie et le CO2 importés (F11-F12) ainsi que les matières (F9-F10).
4. **Le cas allemand de 2022-2023** est partiel : un seul pays, un choc sur un seul vecteur (le gaz), un accès au GNL mondial et des prix élevés « exportés » vers d'autres. Ce n'est pas un test d'une baisse **mondiale** de l'énergie disponible.
5. Le **progrès technique** reste un résidu exogène. Le camp biophysique l'interprète comme du rendement énergétique ; c'est une hypothèse alternative que le camp standard ne réfute pas.

**Position raisonnable pour l'article.** Les deux camps s'accordent sur trois faits :
1. Énergie et PIB sont cointégrés.
2. L'énergie a été le facteur limitant de l'économie organique, et sa levée (charbon) est centrale dans le décollage.
3. L'intensité énergétique baisse dans les pays riches.

Le désaccord porte sur trois points :
1. L'**élasticité marginale actuelle** : 0,05 ou 0,6.
2. Le rôle d'une contrainte d'**approvisionnement future**.
3. La signification du découplage observé, territorial ou en empreinte.

Il faut présenter ces modèles comme des **grilles de lecture**. Le choix de la fonction de production n'est pas neutre, et les données ne départagent pas clairement les camps aux horizons longs.

---

## 3. Lien avec la transformation structurelle (société de services)

- **Effet de composition.** La tertiarisation abaisse l'intensité énergétique territoriale. Mais une partie de la baisse correspond à une délocalisation des activités énergo-intensives : en France, les émissions importées augmentent de 5 % entre 1990 et 2025 alors que les émissions intérieures baissent de 35 % (F11). Stern (2011) juge l'effet sectoriel secondaire par rapport au progrès technique et à la qualité de l'énergie ; c'est à confronter aux données d'empreinte.
- **Les services ne sont pas immatériels.** Ils reposent sur l'électricité (dont 11 % pour le numérique en France), sur les bâtiments (ciment), les transports et les terminaux (métaux) : voir F13 et F14.
- **Prix des services énergétiques.** Ils ont baissé de plusieurs ordres de grandeur (F5), ce qui a permis à la part du budget consacrée à l'énergie de baisser (F6) et, selon une lecture de type Baumol, aux dépenses de se réorienter vers les services.

---

## 4. Limites et incertitudes

1. **Séries historiques reconstruites.** Avant 1850, la nourriture, le fourrage, le bois et le vent sont estimés indirectement, à partir de la population, des cheptels et des surfaces boisées. Les marges d'erreur ne sont pas publiées dans les fichiers consultés : à traiter comme des ordres de grandeur.
2. **Raccord des séries.** La base Kander (contenu électrique, nourriture comprise, fin en 2009) et OWID (substitution, sans biomasse traditionnelle par pays, 1965-2024) ne se raccordent pas. Ne pas tracer une courbe continue sans le dire.
3. **Angleterre et Galles 1560-1799 (Warde).** Ambiguïté de libellé entre « nourriture » et « fourrage » : nous suivons l'en-tête de l'appendice, cohérent avec Kander et al. en 1800, mais le tableau 4 du texte de Warde semble inverser les libellés.
4. **Royaume-Uni (Fouquet).** Totaux seulement, pas de population dans le fichier. Le total de 1500 (0,91 Mtep, soit environ 38 PJ) est nettement inférieur à l'estimation de Warde pour l'Angleterre et Galles en 1560 (64 PJ) : les sources divergent.
5. **Révisions des empreintes.** Les empreintes carbone et matières sont révisées à chaque édition, de -5 à -10 % sur les années récentes. Citer l'édition et l'année.
6. **Le CO2 seul (GCP/OWID) et les GES tous gaz (SDES) ne sont pas comparables** en niveau.
7. **PIB.** Les PIB Maddison utilisés dans les intensités OWID sont en dollars internationaux de 2011 ; la croissance de l'Allemagne 1990-2022 paraît suspecte.
8. **Chiffres à vérifier avant publication.** Valeurs exactes de Giraud et Kahraman (2014), d'Ayres et Warr et de Kümmel ; chiffres de Smil (quatre piliers) et de Fressoz (bois d'étai) ; chiffres du GRO 2024, lus uniquement via des sources secondaires ; estimation de Wrigley sur la surface forestière équivalente.
9. **Biomasse traditionnelle mondiale après 2015.** Valeur constante par construction chez OWID, et non mesurée.
10. **Mises à jour non consultées.** L'AIE a pu publier des mises à jour d'Energy and AI après 2025.

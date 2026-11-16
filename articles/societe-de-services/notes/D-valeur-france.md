# Thème D : productivité, valeur, échanges extérieurs, spécificités françaises

Notes de recherche documentaire du 2026-11-08 pour l'article « De la Renaissance à la société de services ».
Règle suivie : chaque chiffre renvoie à une source primaire ou à un fichier `data/D_*.csv` (calcul reproductible). Les mentions **NON VÉRIFIÉ** signalent ce qui n'a pas pu être confirmé dans une source primaire. Les clés `[clé]` renvoient à `notes/D.bib`.

Pour la plupart des séries, les dernières années (2024–2025) sont **provisoires**. Les extractions Eurostat datent d'octobre et novembre 2026.

---

## 0. Fichiers de données produits

| Fichier | Contenu | Source |
|---|---|---|
| `data/D_productivite_secteurs.csv` | VA en valeur, en volume et déflateur ; heures, emploi, VA par heure, par branche A10. France 1975–2025, Allemagne 1991–2025, Italie et Espagne 1995–2025 | Eurostat `nama_10_a10`, `nama_10_a10_e` |
| `data/D_prix_relatifs.csv` | Prix relatif de la VA par branche (déflateur de la branche / déflateur total), ratio O-Q/C. France et Allemagne | Eurostat `nama_10_a10` |
| `data/D_prix_conso_services_biens.csv` | IPCH : services, biens industriels hors énergie, santé, éducation, communications. France, Allemagne, zone euro, 1996–2025 | Eurostat `prc_hicp_aind` |
| `data/D_manuf_va_pays.csv` | Part de l'industrie manufacturière : en % du PIB (Banque mondiale, 10 pays) et en % de la VA (Eurostat) ; emploi manufacturier en milliers et en % | Banque mondiale NV.IND.MANF.ZS ; Eurostat `nama_10_a64(_e)` |
| `data/D_depense_publique.csv` | Dépense publique en % du PIB (12 pays et agrégats, 1995–2025), COFOG 2023–2024, VA et production non marchande des APU, part des rémunérations | Eurostat `gov_10a_main`, `gov_10a_exp`, `nasa_10_nf_tr` |
| `data/D_france_balance_biens_services.csv` | Balance des paiements de la France 1999–2025 en Md€ : biens, services (détail par poste dès 2008), compte courant, revenus (IDE, portefeuille, salaires), PIB, RNB | Eurostat `bop_c6_a` (données Banque de France) ; `nama_10_gdp` ; `nasa_10_nf_tr` |
| `data/D_balance_comparaison_FR_DE_UK.csv` | Soldes principaux de la France, de l'Allemagne et du Royaume-Uni (ce dernier jusqu'en 2019) | Eurostat `bop_c6_a` |
| `data/D_parts_marche_exportations.csv` | Parts mondiales des exportations de services et de marchandises, 2000–2025 | Banque mondiale BX.GSR.NFSV.CD, BX.GSR.MRCH.CD |
| `data/D_automobile_france.csv` | Production des groupes français en France et dans le monde (1997, 2007, 2019, 2023, 2024) | CCFA, édition 2025 |
| `data/D_iphone_decomposition_valeur.csv` | Décomposition de la valeur d'un iPhone 4 et d'un iPad (2010) | Kraemer, Linden et Dedrick (2011), table 1 |

---

## 1. Faits stylisés

### Productivité et effet Baumol

**F1. La productivité horaire progresse beaucoup plus vite dans l'industrie que dans les services.** Le tableau donne la croissance annuelle moyenne de la VA en volume par heure travaillée, en %, calculée à partir de `D_productivite_secteurs.csv` :

| Branche (NACE) | FR 1975–95 | FR 1995–2007 | FR 2007–19 | FR 2019–24 | FR 1995–2024 | DE 1995–2024 |
|---|---|---|---|---|---|---|
| Ensemble | 2,76 | 1,59 | 0,63 | −0,27 | 0,87 | 1,09 |
| Industrie manufacturière (C) | 3,90 | 4,18 | 1,63 | 0,62 | **2,50** | 1,92 |
| Information-communication (J) | 2,02 | 4,03 | 1,51 | 0,98 | 2,46 | 3,21 |
| Finance-assurance (K) | 2,29 | 2,00 | 1,72 | 0,31 | 1,59 | 0,05 |
| Commerce, transport, hébergement (G-I) | 3,37 | 1,69 | 0,40 | −0,74 | 0,73 | 1,70 |
| Services aux entreprises (M_N) | −0,67 | −0,32 | −0,32 | −0,72 | −0,39 | −0,71 |
| Admin., enseignement, santé, social (O-Q) | 1,02 | 0,14 | 0,80 | 0,09 | **0,40** | 0,34 |
| Construction (F) | 2,15 | 0,04 | −0,98 | −2,42 | −0,81 | −0,89 |

Lecture : de 1995 à 2024, la productivité horaire du manufacturier français croît d'environ 2,5 % par an, celle de O-Q d'environ 0,4 % par an. Le ralentissement après 2007, puis après 2019, touche toutes les branches. La croissance négative de M_N tient sans doute en partie à des effets de composition (intérim, sous-traitance) et à la mesure des prix ; c'est une hypothèse, **NON VÉRIFIÉ**.

**F2. Les prix relatifs reflètent ces écarts de productivité, comme le prédit Baumol (1967).** Le tableau donne le déflateur de la VA de chaque branche rapporté au déflateur de la VA totale, 2015 = 1 (`D_prix_relatifs.csv`) :

| France | 1975 | 1995 | 2007 | 2019 | 2025 |
|---|---|---|---|---|---|
| Manufacturier (C) | 1,58 | 1,35 | 1,03 | 0,97 | 0,97 |
| Information-communication (J) | 1,90 | 1,75 | 1,23 | 0,94 | 0,79 |
| O-Q (non marchand surtout) | 0,66 | 0,83 | 0,97 | 1,00 | 1,02 |
| Construction (F) | 0,65 | 0,68 | 0,86 | 1,06 | 1,14 |
| **Ratio O-Q / C** | **0,42** | 0,61 | 0,94 | 1,04 | **1,05** |

En 50 ans, le prix d'une unité de VA des services administrés, éducatifs et de santé a été multiplié par environ **2,5** par rapport à celui d'une unité de VA manufacturière. C'est la « maladie des coûts ». En Allemagne (1995–2024), le ratio O-Q/C passe d'environ 0,85 à 1,09 (calcul sur le même fichier).

**F3. L'effet se voit aussi dans les prix à la consommation (IPCH).** De 1996 à 2025, en France (`D_prix_conso_services_biens.csv`) :

- services : +72 % (70,2 → 121,2) ;
- biens industriels hors énergie : +14 % (96,1 → 109,5) ;
- enseignement : +109 % ;
- santé : +44 % ;
- communications : −52 % (159,6 → 76,7).

En Allemagne sur la même période : services +69 %, biens industriels hors énergie +34 %. Attention, l'IPCH mesure des prix nets des remboursements : pour la santé, le prix payé par le ménage n'est pas le coût du soin.

**F4. Vérification américaine.** [nordhaus2008baumol] trouve, sur les branches des États-Unis entre 1948 et 2001, que :

- les secteurs technologiquement stagnants voient leurs prix relatifs monter ;
- leur part de la production réelle baisse ;
- la réallocation vers ces secteurs a réduit la croissance de la productivité agrégée.

Données américaines par branche non téléchargées ici, faute d'accès à l'API OCDE/BEA pendant la session. À compléter avec EUKLEMS & INTANProd [bontadini2023euklems] (US 1995–2020) : **NON FAIT**.

### Mesure du non marchand et poids public

**F5. La valeur du non marchand se mesure par ses coûts.** Selon le SEC 2010 (§ 3.49 et 3.51) [esa2010], la production non marchande (P.13) est évaluée à la somme de quatre postes :

- la consommation intermédiaire ;
- les rémunérations ;
- la consommation de capital fixe ;
- les autres impôts nets sur la production.

Aucun rendement net du capital n'est imputé. Les conséquences sont directes :

- la VA des administrations n'a pas de marge ;
- une hausse de salaire des enseignants augmente « la valeur » produite ;
- en valeur, sa « productivité » apparente ne peut refléter un gain d'efficacité que par les volumes.

En France en 2025, les rémunérations (D1) représentent **74,6 %** de la VA des APU (`D_depense_publique.csv`).

**F6. Le poids des administrations publiques dans la VA est élevé en France, mais bien inférieur à la dépense publique.** Part de la VA du secteur S13 (APU) dans la VA totale, en 2025 :

- France : 18,6 % (18,8 % en 2000) ;
- Allemagne : 12,2 % ;
- Italie : 13,7 % ;
- Espagne : 14,5 %.

La production non marchande des APU représente 20,4 % de la VA en France, contre 18,0 % en Allemagne. La branche O-Q, qui inclut la santé et l'enseignement privés, pèse 21,8 % de la VA et **29,2 % de l'emploi** en France, contre 20,3 % et 27,0 % en Allemagne (Eurostat `nama_10_a64` et `nama_10_a64_e`, branche O-Q, calcul propre non stocké en CSV ; O-Q en valeur et en emploi figure aussi dans `D_productivite_secteurs.csv`).

Emploi public : 5,8 millions d'agents de la fonction publique fin 2023 (Insee Première n° 2052, mai 2025), soit 19,9 % de l'emploi total selon la DGAFP (rapport annuel 2025). Références non incluses dans le .bib, sources vues via recherche, à compléter : **NON VÉRIFIÉ dans le document**.

**F7. La dépense publique atteint 57,3 % du PIB en France en 2025**, contre :

- zone euro (EA20) : 49,8 % ;
- Allemagne : 50,1 % ;
- Italie : 51,1 % ;
- Espagne : 45,3 % ;
- Suède : 49,3 % ;
- Danemark : 47,2 % ;
- Finlande : 57,5 % ;
- Belgique : 54,4 % ;
- Autriche : 54,6 %.

Pic de 61,7 % en 2020 (Eurostat `gov_10a_main`). Composition COFOG, en % du PIB en 2024, France puis zone euro :

- protection sociale : **23,7** contre 20,0 (Allemagne 20,4) ;
- santé : **8,9** contre 7,4 ;
- enseignement : 5,1 contre 4,6 ;
- services généraux, intérêts compris : 6,2 contre 6,1 ;
- affaires économiques : 5,7 contre 5,2 ;
- défense : 1,9 contre 1,4.

L'écart d'environ 8 points de PIB avec la zone euro vient donc surtout de la protection sociale (+3,7) et de la santé (+1,5). Point de méthode : la dépense publique inclut des transferts (pensions, prestations) qui ne sont pas de la production publique. « 57 % » ne veut pas dire que l'État produit 57 % du PIB : sa VA en représente environ 17 % (18,6 % de la VA).

### Désindustrialisation

**F8. La France est parmi les pays les moins industrialisés d'Europe.** Part du manufacturier dans la VA (Eurostat, `D_manuf_va_pays.csv`) :

| Pays | 2000 | 2025 |
|---|---|---|
| France | 16,1 % | **11,2 %** |
| Allemagne | 22,6 % | 19,4 % |
| Italie | 19,7 % | 16,7 % |
| Espagne | 17,9 % | 11,7 % |
| Zone euro | 19,3 % | 15,6 % (2024) |

En % du PIB (Banque mondiale), la France est passée de 14,4 % en 2000 à 9,5 % en 2025. Pour comparaison, en 2025 :

- Royaume-Uni : 7,7 % ;
- États-Unis : 10,5 % (dernière année disponible, 2021) ;
- Suisse : 18,9 % ;
- Allemagne : 17,6 % ;
- Japon : 18,8 % (2024) ;
- Corée : 27,4 % ;
- Chine : 24,7 %.

Attention au dénominateur : la part dans le PIB est inférieure d'environ 1,5 à 2 points à la part dans la VA. Le « 10 % » souvent cité correspond à la part dans le PIB ou dans l'emploi ; le « 11 % » de la Cour des comptes, à la part dans la VA.

**F9. L'emploi manufacturier en France** passe de 3,63 millions en 1995 à 3,56 millions en 2000, puis 2,71 millions en 2019 et 2,80 millions en 2025. Sa part dans l'emploi total tombe de 15,3 % (1995) à 9,1 % (2025). En 2025, l'Allemagne en compte 7,26 millions (15,8 %) et l'Italie 3,93 millions (14,7 %). Source : Eurostat, emploi intérieur, salariés et non-salariés. Légère remontée depuis 2017, cohérente avec la Cour des comptes [courdescomptes2024industrie], pour qui la baisse s'inverse « à partir de fin 2017 ».

**F10. Les groupes automobiles français produisent de moins en moins en France.** Renault et Stellantis (hors FCA) [ccfa2025analyse], en véhicules légers produits en France :

- 2007 : 2,52 millions, soit 41 % de leur production mondiale (6,13 millions) ;
- 2019 : 1,89 million ;
- 2024 : **1,06 million**, soit 21 % de leur production mondiale (5,03 millions).

Côté voitures particulières, la production en France est passée de 2,17 millions (2007) à 0,62 million (2024). Production totale en France, toutes marques (OICA) : 1,36 million en 2024. Le solde automobile est de −25,2 Md€ en 2024. Le chiffre de production en France en 2005 (environ 3,5 millions selon la mémoire courante) est **NON VÉRIFIÉ**. La Banque de France (Bulletin 2025, n° 259, article 3, vu via RePEc) note que depuis 2018 les groupes automobiles français importent davantage de véhicules fabriqués à l'étranger qu'ils n'exportent de véhicules fabriqués en France (**NON VÉRIFIÉ** dans le texte).

**F11. Une grande partie de l'activité des multinationales françaises se fait à l'étranger** [insee2024firmes]. En 2022, leurs filiales à l'étranger emploient **7,0 millions** de salariés, soit 57 % de leurs effectifs, et réalisent 51 % de leur chiffre d'affaires consolidé (1 761 Md€). Un tiers de ces emplois, environ 2,3 millions, relève de l'industrie, soit l'équivalent d'environ 80 % de l'emploi manufacturier intérieur. C'est un ordre de grandeur calculé ici, avec des champs différents.

France Stratégie (2020) [francestrategie2020politiques] chiffre l'emploi des filiales industrielles à l'étranger à 62 % de l'emploi industriel en France, contre 38 % pour l'Allemagne et 26 % pour l'Italie. Chiffre relayé par la presse, **NON VÉRIFIÉ** dans le rapport.

**F12. La réindustrialisation est réelle mais modeste, et elle ralentit.** Solde net des ouvertures moins fermetures de sites industriels de plus de 20 salariés, extensions comprises, selon le baromètre de l'État [dge2026barometre] :

| 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|
| +176 | +201 | +88 | **+19** |

Les chiffres 2022 et 2023 viennent de la première édition (mars 2024), qui en a révisé certains. Chaque usine compte pour une unité, sans pondération par la VA ou l'emploi. Ce baromètre n'existe pas avant 2022. Pour 2017–2021, la source alternative est Trendeo (privée, fondée sur la presse), **NON CONSULTÉE**.

Côté coût public, d'après la Cour des comptes (nov. 2024) [courdescomptes2024industrie] :

- 17 Md€ par an de soutien public à l'industrie en 2012–2019 ;
- 26,8 Md€ par an depuis 2020, et 34,8 Md€ avec l'APE et Bpifrance ;
- des résultats jugés « peu concluants », la part de l'industrie dans la VA restant stabilisée vers 11 % ;
- France 2030 : 54 Md€.

### Recherche et développement

**F13. L'industrie fait l'essentiel de la R&D privée.** En 2023, les branches manufacturières exécutent **66 %** de la DIRDE (26,7 sur 40,6 Md€) [sies2025dird], alors qu'elles représentent environ 11 % de la VA. Principales branches :

- automobile : 4,3 Md€ (11 %) ;
- aéronautique et spatial : 4,0 Md€ (10 %) ;
- pharmacie : 2,8 Md€ (7 %).

Les services exécutent 30 % de la DIRDE, dont activités scientifiques et techniques 12 % et informatique 9 %. La DIRD totale atteint 61,5 Md€, soit 2,18 % du PIB. Cette concentration est un des arguments « kaldoriens » en faveur de l'industrie (voir D2). Biais de mesure possible : une partie de la R&D « industrielle » est faite dans des sièges ou des filiales de services, et la classification se fait par branche de recherche déclarée.

### Échanges extérieurs

**F14. La France a un déficit de biens et un excédent de services.** Balance des paiements, en Md€ (`D_france_balance_biens_services.csv`, base BdF transmise à Eurostat) :

| Année | Biens | Services | Compte courant | Compte courant (% PIB) |
|---|---|---|---|---|
| 2000 | +0,7 | +13,1 | +16,3 | +1,1 |
| 2007 | −33,4 | +24,7 | −2,0 | −0,1 |
| 2019 | −36,5 | +22,8 | +14,5 | +0,6 |
| 2022 | **−134,9** | **+68,1** | −37,7 | −1,4 |
| 2024 | −61,4 | +50,8 | −9,3 | −0,3 |
| 2025 | −58,0 | +45,4 | −11,6 | −0,4 |

Le solde des biens au sens des douanes (FAB/FAB) est plus dégradé [douanes2026annuel] : −161,7 Md€ en 2022, −98,4 Md€ en 2023 et −79,3 Md€ en 2024 (chiffres du Trésor), puis **−69,2 Md€** en 2025. L'écart avec la balance des paiements tient au négoce international, aux transferts de propriété sans passage de frontière et à des conventions différentes.

**F15. L'excédent de services repose sur quelques postes.** Détail du solde des services en 2025, en Md€ (2024 entre parenthèses) :

- voyages (tourisme) : **+20,0** (+15,9) ;
- services financiers : +13,7 (+18,2) ;
- autres services aux entreprises (conseil, ingénierie, R&D...) : +12,6 (+12,9) ;
- redevances de propriété intellectuelle : +3,9 ;
- transport : −0,7 ;
- assurance : −5,7 ;
- télécommunications, informatique et information : **−7,2**.

Le transport a atteint +32,5 Md€ en 2022 lors du boom du fret maritime, ce qui renvoie au poids de CMA CGM (lien **NON VÉRIFIÉ** dans une source officielle). Le solde informatique se dégrade (−2,0 en 2019, −7,2 en 2025), signe d'une dépendance aux services numériques importés.

**F16. Comparaisons.** En 2025, l'Allemagne affiche +186 Md€ sur les biens, **−76,2** sur les services (dont voyages −80,7) et +200 sur le compte courant. Le Royaume-Uni (2019, dernière année Eurostat) affiche −148,8 sur les biens, **+118,1** sur les services (dont services financiers +47,9, autres services aux entreprises +40,4 et assurance +18,9) et −77,7 sur le compte courant (`D_balance_comparaison_FR_DE_UK.csv`). La France se situe entre les deux modèles.

**F17. La France pèse plus dans les services que dans les biens.** Selon la Banque mondiale (calcul propre, `D_parts_marche_exportations.csv`), sa part des exportations mondiales :

- de services : 5,67 % en 2000, **4,58 % en 2024** ;
- de marchandises : 4,70 % en 2000, **2,80 % en 2024**.

En 2024, côté services, le Royaume-Uni est à 7,28 %, l'Allemagne à 5,46 % et les États-Unis à 13,0 %. Le Trésor (2020) classait la France 4ᵉ exportateur mondial de services en 2018, avec 5 % ; la position récente selon l'OMC est **NON VÉRIFIÉ** (vers le 5ᵉ ou 6ᵉ rang ; la part OMC 2023 est proche de 4 % d'après Le Moci).

### Du PIB au RNB : la valeur créée à l'étranger

**F18. Le RNB de la France dépasse son PIB de 1,5 à 3 %.** Il en représente 101,7 % en 2025 et 103,1 % en 2021-2022 (`D_france_balance_biens_services.csv`). Composition des revenus primaires nets, +51,0 Md€ en 2025 :

- revenus d'investissements directs : **+75,7** (recettes 136,7, versements 60,9) ;
- revenus de portefeuille : **−49,4**, qui se dégradent (−20,5 en 2019) avec la dette, notamment publique, détenue par des non-résidents ;
- rémunérations des salariés : **+36,9**, celles des travailleurs frontaliers en Suisse, au Luxembourg et ailleurs.

Les revenus d'IDE nets atteignaient +82,2 Md€ en 2023, contre +7,8 en 2000 : la « valeur » créée par les multinationales françaises à l'étranger revient pour partie sous forme de dividendes et de bénéfices réinvestis. Comparaison : en Allemagne, le RNB représente 103,6 % du PIB ; en Irlande, 71 % (profits de multinationales étrangères).

### Courbe du sourire

**F19. Le fabricant capte peu de la valeur d'un iPhone 4 (2010).** Sur 549 USD [kraemer2011capturing] :

- Apple capte **58,5 %** (conception, marketing, profits) ;
- les fournisseurs coréens 4,7 % ;
- les fournisseurs américains 2,4 % ;
- les fournisseurs européens 1,1 % ;
- le Japon et Taïwan 0,5 % chacun ;
- les matières premières 21,9 % ;
- le travail direct chinois (assemblage et composants) **1,8 %**.

Pour l'iPad, Apple capte 30,1 % et la distribution 15 %. Les données datent de 2010 et ne portent que sur deux produits ; elles ne sont pas généralisables telles quelles.

**F20. Les services sont partout dans l'industrie.** Selon l'OCDE [miroudot2017services], dans l'échantillon de pays étudié (2011), les services représentent environ 37 % de la valeur des exportations manufacturières, et 53 % si l'on ajoute les fonctions de services internes aux firmes. Le chiffre TiVA propre à la France (édition 2025) est **NON VÉRIFIÉ** : l'API OCDE renvoyait des erreurs pendant la session. Une présentation Insee (2014) indique que la France est parmi les pays où le contenu en services des exportations de matériel de transport est le plus élevé (données 2009). Indicateur à extraire : TiVA 2025, `DSD_TIVA_MAINSH@DF_MAINSH`, contenu en services des exportations brutes, activité C, FRA.

---

## 2. Débats : positions et preuves

### D1. L'effet Baumol est-il une « maladie » ?

- **Position Baumol / Nordhaus** : les services à faible productivité absorbent une part croissante de la dépense nominale et ralentissent la croissance agrégée. Preuves : F1, F2 et Nordhaus (2008) pour les États-Unis. Implication : la hausse de la dépense publique de santé et d'éducation (F7) est en partie mécanique (prix relatifs), pas forcément un signe d'inefficacité.
- **Objection 1, la mesure** : la productivité du non marchand est conventionnelle (F5) ; une amélioration de la qualité des soins est mal captée. Le « stagnant » est en partie un artefact.
- **Objection 2, la thèse inverse** : Baumol lui-même (*The Cost Disease*, 2012, **NON VÉRIFIÉ** ici) soutient que la société peut se payer ces services, précisément grâce aux gains du secteur progressif.
- **Objection 3, les services ne sont pas homogènes** : l'information-communication (J) et la finance (K) ont des gains comparables à l'industrie (F1). Le clivage pertinent est « services personnels ou relationnels » contre « services codifiables », plutôt que biens contre services.

### D2. Faut-il réindustrialiser ? Pourquoi la France s'est-elle plus désindustrialisée ?

Explications avancées, avec leur appui empirique :

1. **Coût du travail et marges (rapport Gallois 2012)** [gallois2012pacte]. Diagnostic : la compétitivité prix et hors prix se dégrade depuis 2000. Réponse : CICE et Pacte de responsabilité. Le bilan de ces mesures est discuté : l'emploi industriel se stabilise après 2017 (F9). Les évaluations du CICE par France Stratégie (effets modestes sur l'emploi) n'ont pas été consultées : **NON VÉRIFIÉ**.
2. **Impôts de production** [martin2019impots]. 3,6 % de la VA des entreprises en France contre 0,5 % en Allemagne (CAE, 2019). Ils pèsent davantage sur l'industrie, intensive en capital et en foncier. Contre-argument : la comparaison est fragile, car les périmètres diffèrent (ESSEC, relayé par Localtis). La CVAE est en cours de suppression depuis 2023.
3. **Positionnement « milieu de gamme »** : prix élevés sans la différenciation allemande. Souvent avancé (Fabrique de l'industrie, Trésor) ; aucun chiffre vérifié ici, **NON VÉRIFIÉ**.
4. **Stratégie des multinationales** : produire à l'étranger pour servir les marchés, y compris le marché français. Preuves : F10 et F11. Lecture « optimiste » : la valeur revient par le RNB (F18) et les sièges, la R&D et les services aux entreprises restent en France. Lecture « pessimiste » : perte de savoir-faire productif, d'écosystèmes de sous-traitants et de la base de la R&D (F13).
5. **Faiblesse des ETI** : environ 5 400 à 6 800 ETI en France selon la source et la définition (Insee, France Stratégie 2025) contre environ 12 500 entreprises comparables en Allemagne. Les définitions ne sont pas harmonisées, le chiffre allemand est **NON VÉRIFIÉ** dans une source statistique officielle, et la comparaison est un ordre de grandeur.
6. **Arguments pro-industrie** :
   - Kaldor [kaldor1966causes] : l'industrie, à rendements croissants (Verdoorn), tire la croissance ;
   - la R&D est concentrée dans l'industrie (F13) ;
   - l'industrie exporte et finance les importations (F14) ;
   - la résilience et la souveraineté (Covid, énergie) ;
   - Rodrik [rodrik2016premature] montre que la désindustrialisation « prématurée » réduit le potentiel de croissance des pays en développement ; pour les pays riches, l'argument est plus faible.
7. **Arguments sceptiques** :
   - une partie de la baisse est comptable : externalisation de services vers M_N et baisse des prix relatifs industriels (F2) ;
   - en volume, la part du manufacturier baisse beaucoup moins qu'en valeur. À calculer avec `va_clv15_meur` : non fait ici ;
   - l'excédent de services (F15, F17) montre un avantage comparatif réel ;
   - le coût public des plans est élevé pour des résultats « fragiles » (Cour des comptes 2024, F12).

### D3. Création ou captation de valeur ?

- **Finance** : Philippon (2015) [philippon2015finance] trouve que le coût unitaire de l'intermédiation financière aux États-Unis, entre 1,5 et 2 % des actifs intermédiés par an, n'a pas baissé malgré l'informatique. La finance « vaut » ce qu'elle coûte en comptabilité nationale (SIFIM), mais son efficacité ne progresse pas. Résultat américain ; pour la France, voir les travaux de Bazot (2018, *Journal of the European Economic Association*), qui étend la méthode à l'Europe : **NON VÉRIFIÉ**, référence à confirmer.
- **Emplois « inutiles »** : Graeber (2018) [graeber2018bullshit] estime à 20–50 % la part d'emplois perçus comme inutiles. Soffia, Wood et Burchell (2022) [soffia2022alienation], sur l'EWCS, mesurent 4,8 % de salariés européens faisant « rarement ou jamais » un travail utile en 2015 (7,8 % en 2005). Cette part est en baisse et ne se concentre pas dans la finance ou l'administration. Les éboueurs (9,7 %) et les agents de nettoyage (8,1 %) sont au-dessus de la moyenne ; les auteurs y voient de l'aliénation (management) plutôt que de l'inutilité. Conclusion : la thèse forte de Graeber est réfutée empiriquement, la question des fonctions de contrôle et de « tâches inutiles » au sein d'emplois utiles reste ouverte.
- **Mazzucato (2018)** [mazzucato2018value], une *position* : la comptabilité nationale traite comme productive toute activité rémunérée par le marché. La rente (finance, brevets, plateformes) est donc comptée comme création de valeur, alors que l'apport de l'État est sous-évalué (F5). À présenter comme une grille de lecture normative.
- **Courbe du sourire** (F19, F20) : la valeur se concentre en amont (conception, R&D, marques) et en aval (distribution, services). Pour la France, c'est un argument pour une économie de sièges et de services, mais la part captée dépend du pouvoir de marché (Apple). Le taux de profit apparent n'est pas la contribution productive.

---

## 3. Limites et précautions

1. **Valeur comptable et utilité.** Le PIB mesure des transactions marchandes et des coûts non marchands, pas l'utilité sociale. La VA du non marchand est égale à ses coûts (F5) ; celle des services financiers repose en partie sur la convention SIFIM.
2. **Les volumes dépendent des déflateurs.** La « productivité » des services (M_N, O-Q, K) est fragile : les prix de services sont difficiles à mesurer, et la qualité aussi. Les comparaisons France–Allemagne de niveaux de productivité par branche ne sont pas faites ici (taux de croissance seulement).
3. **Le dénominateur compte.** Part dans le PIB (Banque mondiale) ou dans la VA (Eurostat) : 9,5 % contre 11,2 % pour la France en 2025.
4. **Balance des paiements et douanes.** Les deux soldes des biens diffèrent (F14) ; ne pas mélanger les séries.
5. **Révisions.** 2024–2025 sont provisoires, et le baromètre industriel est révisé à chaque édition.
6. **Royaume-Uni après 2019** absent d'Eurostat : il faudrait l'ONS Pink Book, non fait.
7. **États-Unis** : pas de série par branche téléchargée (API OCDE en erreur). Nordhaus (2008) sert de référence qualitative.
8. **Non vérifiés à compléter** :
   - chiffre TiVA France ;
   - 62 % de France Stratégie ;
   - production automobile 2005 ;
   - Trendeo 2017–2021 ;
   - Bazot (2018) ;
   - rang OMC dans les services ;
   - Insee Première 2052 (emploi public) ;
   - URL exactes du rapport Gallois, de la note CAE n° 53 et du rapport de la Cour des comptes 2024.

---

## 4. Sources consultées (URL)

- Eurostat API (JSON-stat) : `https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/{nama_10_a10, nama_10_a10_e, nama_10_a64, nama_10_a64_e, gov_10a_main, gov_10a_exp, nasa_10_nf_tr, nama_10_gdp, prc_hicp_aind, bop_c6_a}`, consultée le 2026-11-08
- Banque mondiale API : `https://api.worldbank.org/v2/.../indicator/{NV.IND.MANF.ZS, BX.GSR.NFSV.CD, BX.GSR.MRCH.CD}`
- Douanes : https://www.douane.gouv.fr/actualites/resultats-du-commerce-exterieur-de-la-france-pour-le-mois-de-decembre-et-pour-lannee
- DGE, baromètre industriel : https://www.entreprises.gouv.fr/files/files/presse/2026/496%20-%20DP%20-%20Barom%C3%A8tre%20industriel%202025.pdf ; https://www.entreprises.gouv.fr/espace-presse/201-ouvertures-nettes-de-sites-industriels-en-2023-selon-le-premier-barometre
- Insee Focus 341 : https://www.insee.fr/fr/statistiques/8281864
- SIES NI 25.12 : https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2025-11/ni-sies-2025-12-38272.pdf
- CCFA : https://ccfa.fr/wp-content/uploads/2026/04/CCFA-2025-FR-4-5.pdf ; https://ccfa.fr/wp-content/uploads/2026/05/CCFA-2025-FR-6-7.pdf
- Kraemer et al. : https://monthlyreview.org/wp-content/uploads/2015/07/10.1.1.466.3897.pdf
- Cambridge (Soffia et al.) : https://www.cam.ac.uk/research/news/one-in-twenty-workers-are-in-useless-jobs-far-fewer-than-previously-thought
- Cour des comptes 2024 via Localtis : https://www.banquedesterritoires.fr/en-dix-ans-les-politiques-industrielles-nont-eu-quun-effet-stabilisateur
- SEC 2010, chap. 3 : https://comptanat.fr/sec2010/chap3.pdf
- Philippon, résumé : https://ideas.repec.org/a/aea/aecrev/v105y2015i4p1408-38.html
- Nordhaus, résumé : https://www.nber.org/papers/w12218

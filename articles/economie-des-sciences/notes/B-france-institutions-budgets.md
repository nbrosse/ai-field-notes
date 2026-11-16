# B — France : institutions et budgets de la recherche, de 1666 à aujourd'hui

Consulté le 2026-11-11. Les clés renvoient à `notes/B.bib`. Les données sont dans `data/B_*.csv`.
Deux niveaux sont toujours distingués :
- la **science académique** : organismes publics, universités, ISBL ;
- la **R&D totale** au sens de Frascati : DIRD = R&D exécutée sur le territoire, tous secteurs.

Tout chiffre non confirmé dans une source consultée porte la mention **NON VÉRIFIÉ**.

## Fichiers

| Fichier | Contenu |
|---|---|
| `data/B_chronologie_institutions.csv` | 44 jalons de 1530 à 2020 (année, institution, type, rôle). La colonne `verifie` dit si la date a été confirmée dans une source consultée ici, ce qui vaut pour 16 jalons ; les autres sont des dates usuelles marquées NON VÉRIFIÉ. |
| `data/B_dird_france_avant1981.csv` | Effort de recherche de 1958 à 1978, en format long avec trois concepts : DNBRD/PNB 1959–1974 (`senat1975recherche`), DNRD/PIB 1958–1978 avec la ventilation du financement (`dgrst1979structures`), DIRD/PIB OCDE 1964–1978. S'y ajoutent des points isolés de l'OCDE pour 1962, 1964 et 1967. |
| `data/B_dird_france_msti.csv` | Série annuelle 1981–2024 (`oecd2026msti`) : DIRD en % du PIB et en M€ ; parts d'exécution (entreprises, administrations, enseignement supérieur, ISBL) et de financement ; crédits budgétaires de R&D et leur part défense ; chercheurs en ETP par secteur. Une colonne `ruptures` donne les agrégats touchés par une rupture chaque année. |
| `data/B_cir.csv` | CIR : créance et nombre de déclarants 2003–2020 ; moyennes 1991–2003 ; dépense fiscale 2021 et 2024–2026. Les colonnes créance et dépense fiscale sont séparées. |
| `data/B_organismes_budgets_effectifs.csv` | CNRS : points de 1959, 1969–70, 1980, 2010, 2013, 2022, 2023 et 2024 (budget, chercheurs, ITA, contractuels). Subventions du programme 172 par opérateur (LFI 2024, PLF 2025). Part des non-permanents en ETPT pour 16 organismes, 2014–2020. |
| `data/B_emploi_scientifique.csv` | Recrutements de CR (CNRS, INSERM, INRA/INRAE, INRIA, 2014–2020) ; postes et recrutements de MCF ; doctorats délivrés ; âges au premier poste ; part des contractuels ; salaires d'entrée comparés à l'OCDE et au SMIC. |

## Faits stylisés

**F1. Avant 1800, une science d'État par pensions et corps d'ingénieurs (qualitatif).**
- L'Académie royale des sciences est créée par Colbert en 1666 ; sa première séance a lieu le 22 décembre. Le règlement du 26 janvier 1699 fixe 70 membres (`hahn1971anatomy` ; vérifié sur Wikipédia).
- Ces savants sont pensionnés par le roi : c'est l'une des premières formes européennes de chercheurs **payés pour chercher**. Le détail des classes (pensionnaires, associés, élèves) et le montant des pensions sont **NON VÉRIFIÉS**.
- Autour de l'Académie : le Jardin du roi (1635), l'Observatoire (1667) et les écoles d'ingénieurs d'État (Ponts 1747, Mines 1783). Ces dates sont **NON VÉRIFIÉES** ici.
- La Révolution supprime les académies (8 août 1793) et fonde l'Institut (22 août 1795). Le Muséum (1793) et Polytechnique (1794) donnent au XIXe siècle son armature : grandes écoles, Paris et corps de l'État (`shinn1980savoir`, `fox1980organization`).

**F2. Au XIXe siècle et jusqu'en 1939, le système est fragmenté et pauvre.**
- La recherche se fait en marge de l'enseignement : facultés de 1808, EPHE (1868), universités de 1896.
- Le financement privé ou mixte compte beaucoup, avec l'Institut Pasteur en 1887 (`paul1985knowledge`). Toutes ces dates sont usuelles et **NON VÉRIFIÉES** ici.
- L'État finance des chercheurs à plein temps à partir des caisses nées de la campagne de Jean Perrin. La Caisse nationale de la recherche scientifique date du décret-loi du 30 octobre 1935 (vérifié) ; la Caisse nationale des sciences de 1930 est **NON VÉRIFIÉE**.
- Le CNRS naît du décret-loi du 19 octobre 1939 (`cnrs2021histoire`).
- **Aucune estimation chiffrée de la dépense de recherche avant 1958 n'a été trouvée dans une source consultée.** Gilpin, Picard et Guthleben n'ont pas été lus en texte intégral.

**F3. Le décollage gaullien : de ~1 % à ~2,2 % du PIB en dix ans (1958–1967), puis une décrue jusqu'en 1980.**
- Pour la DNRD/PIB, d'après la DGRST (`dgrst1979structures`) :
  - 1958 : 1,03 % (dont 0,71 financé par les administrations) ;
  - 1962 : 1,51 % ; 1967 : **2,18 %** (pic) ; 1970 : 1,94 % ; 1978 : 1,76 %.
- La part financée par les administrations passe de 0,71 à **1,55** point de PIB (1967), puis retombe à 1,01 (1978). La part des entreprises double, de 0,32 à 0,75.
- Le Sénat donne la DNBRD/PNB (`senat1975recherche`) : 1,15 % (1959), **2,15 %** (1967), 1,73 % (1973–74). En francs courants, elle passe de 3 123 MF à 22 950 MF.
- L'OCDE donne la DIRD/PIB : 1,84 % (1964), 2,16 % (1967), 1,91 % (1970), 1,76 % (1978). Elle donne aussi 1,5 % du PNB en 1962 (`oecd1966observer`) et 2,30 % du PNB en 1967 (`oecd1973netherlands`).
- En 1967, la R&D civile ne pèse que 1,6 % du PNB. L'écart avec le total (environ 0,7 point) vient du nucléaire militaire et de l'espace.
- Le pic de 1967–68 suit le Ve Plan, qui visait 2,7 % en 1970 (chiffre **NON VÉRIFIÉ**, extrait Cairn). Le recul après 1968 est un fait robuste dans toutes les sources.

**F4. Les organismes de recherche se multiplient, le CNRS grossit.**
- Après le CNRS (1939) viennent le CEA (1945), l'INRA (1946), la DGRST (1958), le CNES (1961), l'INSERM (1964), l'IRIA (1967) puis l'INRIA (1979). Ces dates sont usuelles et **NON VÉRIFIÉES** ici, sauf la fusion INRA/INRAE de 2020.
- Le CNRS passe de « quelque 6 000 personnels en 1959 à près de 17 000 dix ans plus tard » (`cnrs2021histoire`). En 1970, il compte 6 397 chercheurs et 9 705 ITA (`marnot2004cnrs`).
- Son budget est de 866 MF en 1970. En francs de 1999, il culmine en 1969 à 4,9 Md (`marnot2004cnrs`).
- En 1980, les documents budgétaires prévoient 22 802 emplois au CNRS, dont 8 657 chercheurs (`anqe7355`). En 2010, on compte 28 087 ETPT sous plafond, dont 11 316 chercheurs et 13 619 ITA.
- Entre 1980 et 2010, le nombre de chercheurs du CNRS augmente donc de 30 %, tandis que les ITA baissent. Les unités de décompte diffèrent (emplois budgétaires contre ETPT).

**F5. De 1981 à 2024, l'effort total stagne autour de 2,2 % du PIB, mais il change de nature (`oecd2026msti`).**
- DIRD : 1,89 % en 1981, **2,33 %** en 1993 (maximum), 2,03 % en 2007, 2,27 % en 2014, 2,18 % en 2023–2024.
- En euros courants, elle passe de 9,5 Md€ en 1981 à 64,1 Md€ en 2024 (`sies2026dird`).
- La part exécutée par les **entreprises** passe de 58,9 % à 66,0 %.
- La part des **administrations** hors enseignement supérieur (organismes et défense) est divisée par deux, de 23,6 % à 12,0 %. Celle de l'**enseignement supérieur** monte de 16,4 % à 20,4 %.
- L'effort public exécuté (administrations + enseignement supérieur + ISBL) vaut 0,78 % du PIB en 1981, culmine à 0,91 % en 1990, puis tombe à **0,74 %** en 2023 : c'est le plus bas de la série 1981–2024. Le SIES donne 0,74 % pour 2023 et 0,75 % pour 2024.
- **Financement** : l'État finance 53,4 % de la DIRD en 1981 et 33,1 % en 2023 ; les entreprises 40,9 % puis 54,1 % ; l'étranger 5,0 % puis 8,6 %.
- La part défense des crédits budgétaires de R&D passe de 38–40 % (1981–1990) à moins de 10 % après 2012. Une partie de cette baisse vient probablement de changements de classement : **NON VÉRIFIÉ**.

**F6. Chercheurs : la croissance vient des entreprises (`oecd2026msti`).**
- Total en ETP : 85 500 en 1981, 362 023 en 2024, soit 4,2 fois plus.
- Entreprises : 35 095 puis 225 300, soit 6,4 fois plus. Elles emploient 41 % des chercheurs en 1981 et 62 % en 2024.
- Public (administrations + enseignement supérieur) : 48 400 puis 130 861, soit 2,7 fois plus. Les chercheurs des administrations seules passent de 15 700 à 32 934.
- Au CNRS, les chercheurs titulaires baissent de 11 150 ETPT en 2013 à 10 999 en 2022 ; 10 869 chercheurs permanents restent au 31/12/2024 (`ccomptes2025cnrs`, `cnrs2025rsu`).

**F7. Le CIR devient le premier instrument de soutien à la R&D, devant le CNRS.**
- Créé en 1983, il vaut alors 25 % de l'accroissement des dépenses, plafonné à 3 MF (`ccomptes2013cir`).
- Il reste mineur jusqu'en 2003 : environ 500 M€ par an en moyenne sur 1991–2003, pour 7 200 déclarants.
- Les réformes de 2004 et 2006 le portent à 1,8 Md€ en 2007. Celle de 2008 (30 % du volume jusqu'à 100 M€, 5 % au-delà) le porte à 4,45 Md€ dès 2008, 6,0 Md€ en 2014 et 7,1 Md€ en 2019 (`mesr2022cir`).
- La dépense fiscale réalisée atteint **7,8 Md€ en 2024** ; elle est prévue à 8,07 Md€ en 2025 et 8,04 Md€ en 2026 (`plf2026voies`).
- **Comparaison** : la subvention pour charges de service public du CNRS est de 3 032,5 M€ (AE, LFI 2024). Le budget total du CNRS est de 4,1 Md€ en 2023 (`an2024plf2025recherche`, `ccomptes2025cnrs`).
- Le CIR 2024 vaut donc **2,6 fois la subvention du CNRS**. Il est presque égal à tout le programme 172 (8,2 Md€ en CP).
- Le CIR représentait 8 % du budget de la MIRES en 2007 et 20 % en 2010 (`ccomptes2013cir`).
- Le CIR n'apparaît **pas** dans le « financement par l'État » au sens de Frascati, qui ne compte que les aides directes. Dans les tableaux MSTI, la DIRDE financée par l'État tombe de 24,6 % en 1981 à 10,3 % en 2023, mais cette baisse est en partie compensée par le CIR, aide fiscale non comptée.

**F8. Les évaluations du CIR montrent un effet modeste et concentré sur les PME (`cnepi2021cir`).**
- En moyenne, un euro de CIR ajoute environ un euro de R&D. L'effet se limite aux PME ; aucun effet significatif n'est trouvé pour les ETI et les grandes entreprises, ni sur les brevets ou la valeur ajoutée.
- Selon l'OCDE, un euro d'aide fiscale produit 1,4 € de R&D dans les petites entreprises, 1 € dans les moyennes et 0,4 € dans les grandes.
- En aides fiscales à la R&D (0,29 % du PIB), la France est au premier rang de l'OCDE.
- La Cour des comptes jugeait en 2013 que la réforme de 2008 avait été votée sur des chiffrages sous-estimés : 2,7 Md€ annoncés en régime de croisière, contre 4,5 Md€ de créance dès 2008 (`ccomptes2013cir`).

**F9. Le CNRS aujourd'hui : un budget de 4 Md€, un quart de ressources propres et un tiers de contractuels.**
- En 2023 : 4,10 Md€ de ressources, dont 2,96 Md€ de subvention et 1,13 Md€ de ressources propres. La masse salariale (2,865 Md€) absorbe 72 % des crédits engagés, et la trésorerie atteint 1,4 Md€ (`ccomptes2025cnrs`).
- Les effectifs sont stables autour de 34 000 ETPT (33 993 en 2013, 34 289 en 2023), mais les titulaires sont remplacés par des contractuels : 24 548 titulaires en 2013, 23 255 en 2023 ; 9 445 contractuels en 2013, 11 034 en 2023.
- Au 31/12/2024, le CNRS compte 34 701 agents, dont 68,2 % de permanents (`cnrs2025rsu`).
- Part des non-permanents en ETPT en 2020 (`mesr2026dataesr`) : CNRS 26,6 %, INSERM 36,5 %, INRIA 52,9 %, CEA 16,6 %.

**F10. Les postes sont plus rares et arrivent plus tard ; les salaires d'entrée sont bas.**
- Recrutements de CR par concours au CNRS : 279 (2014), 294 (2018), 238 (2020) (`mesr2026dataesr`) ; 254 chercheurs recrutés en 2024 (`cnrs2025rapport`).
- Les postes autorisés d'enseignants-chercheurs baissent de 32 % entre 2014 et 2021. On publie 2 358 postes en 2014 et 2 280 en 2023 ; en 2023, 1 273 MCF sont recrutés par concours (`dgrh2025recrutement`).
- Âge moyen à l'entrée : 31,0 ans pour les CR en 2007, 34,4 en 2023 ; 32,7 ans pour les MCF en 2007, 35,3 en 2023. Pendant ce temps, l'âge à la thèse reste vers 30,5 ans (`sies2025emploiphares`).
- Doctorats délivrés : environ 13 500 à 15 200 par an (13 472 en 2009, 15 187 en 2023). Les premières inscriptions baissent de 17 % entre 2009 et 2023, surtout en SHS.
- Salaire d'entrée des chercheurs en 2013 : **63 % de la moyenne OCDE** en PPA ; le maximum de carrière vaut 84 %. Un MCF débutant gagnait 2,25 SMIC en 1985 et 1,53 en 2018 (`lpr2020etudeimpact`).
- La LPR (loi n° 2020-1674 du 24 décembre 2020) prévoit +5 200 ETPT sous plafond et +15 000 contractuels hors plafond d'ici 2030.

## Ruptures de séries à signaler dans l'article

- **Concepts avant 1981.** DNBRD/PNB, DNRD/PIB et DIRD/PIB coexistent. Écarts en 1967 : 2,15 (DNBRD, Sénat), 2,18 (DNRD, DGRST), 2,16 (DIRD, OCDE), 2,30 (OCDE 1973, PNB aux prix du marché).
- **1979–1980** : aucune donnée dans les sources consultées.
- **MSTI.** Ruptures en 1992 (entreprises, administrations, financement), 1997 (toutes séries), 2000 (enseignement supérieur, administrations, chercheurs), 2001, 2004 et 2006 (DIRDE ; DIRD aussi en 2004), 2010 (DIRD, administrations, chercheurs) et 2014 (DIRD, enseignement supérieur, chercheurs). Les causes méthodologiques précises ne sont pas documentées dans le fichier : **NON VÉRIFIÉ**.
- **2023–2024.** Le millésime MSTI (61,5 puis 63,6 Md€) correspond à la NI SIES 25.12 de novembre 2025. La Note Flash de juillet 2026 révise à 61,7 et 64,1 Md€ ; le ratio reste à 2,18 %.
- **CNRS.** Les effectifs sont comptés en emplois budgétaires (1980), en ETPT sous plafond (2010), en ETPT totaux (2013–2023) et en personnes physiques (2024). Depuis la LOLF de 2006, la masse salariale inclut les pensions.
- **CIR.** La créance de l'année n n'est définitive qu'en n+3 ; d'où des écarts entre éditions (2018 : 6 812 contre 6 887 M€). La créance diffère de la dépense fiscale. Le régime change en 1983, 1989–91, 2004, 2006, 2008 et 2020.

## Désaccords entre sources

- **Effort de recherche en 1958.** La DGRST donne 1,03 % (DNRD/PIB). Un extrait Cairn sur la DGRST (texte non consulté) donne 0,97 % : **NON VÉRIFIÉ**. Les concepts diffèrent sans doute.
- **Effort de recherche en 1962.** L'OCDE (1966) donne 1,5 % du PNB ; la DGRST donne 1,51 % (DNRD/PIB) ; le Sénat donne 1,49 % (DNBRD/PNB). Les trois concordent.
- **Effort de recherche en 1964.** L'OCDE (1973) donne 1,9 % du PNB ; le tableau OCDE repris par la DGRST donne 1,84 % ; la DNRD de la DGRST vaut 1,71 %. L'écart DNRD/DIRD tient au solde des flux avec l'étranger.
- **CIR en 2005–2006.** Le MESR (bilan 2006) donne 982 M€ et environ 1 495 M€ ; la CNEPI (extraction 2020) donne 992 et 1 533 M€, après déclarations rétroactives.
- **CIR en 2011.** La Cour des comptes (2013) donne 5,2 Md€ ; le MESR (2022) donne 5,381 Md€.
- **Doctorats 2021–2022.** EES 2023 donne 13 590 doctorats en 2021 ; EES 2025 donne 13 852 en 2022 et 15 187 en 2023. Ces chiffres ne se contredisent pas, mais la série publiée est révisée à chaque édition.
- **CNRS 2023–2024.** La Cour des comptes donne 34 289 ETPT en 2023 ; le RSU donne 33 855 personnes payées au 31/12/2023. L'écart vient de l'unité de décompte.

## Points non vérifiés et lacunes

- Plusieurs dates de la chronologie sont **NON VÉRIFIÉES** (colonne `verifie`) : Jardin du roi, Observatoire, écoles d'ingénieurs, Polytechnique, ENS, Muséum, facultés de 1808, EPHE, Pasteur, loi de 1896, Caisse nationale des sciences de 1930, CEA, INRA 1946, DGRST, CNES, INSERM, IRIA/INRIA, ANR, AERES/HCERES, LRU, PIA. Elles sont à contrôler sur Légifrance ou sur les sites des institutions avant publication.
- **Estimation de la dépense de recherche avant 1958** : rien de chiffré n'a été trouvé. Les estimations de Gilpin (1968) et des rapports Longchambon et Laugier n'ont pas été consultées ; elles restent **à rechercher**.
- **Doctorats délivrés depuis le XIXe siècle** : aucune série longue n'a été trouvée. Seuls les points 2009–2023 du SIES sont disponibles.
- **Budget et effectifs annuels du CNRS de 1939 à 2012** : seuls des points isolés ont été trouvés (1959, 1969–70, 1980, 2010). La série complète est probablement dans `guthleben2009histoire` et dans les rapports d'activité du CNRS (non consultés).
- **Budget total du CEA** (civil et défense) : seule la subvention du programme 172 (539,6 M€) a été relevée.
- **Recrutements de CR avant 2014** et **de MCF avant 2014** : aucune série vérifiée.
- **Créance du CIR année par année de 1983 à 2002** : seules des moyennes sont disponibles. Le graphique du bilan MESR 2006 n'a pas pu être lu de façon fiable.
- **Causes méthodologiques des ruptures MSTI** de 1992, 1997, 2000, 2004, 2010 et 2014 : **NON VÉRIFIÉES**.
- La note SIES de 2024 annonçait une édition 2024 de *L'état de l'emploi scientifique* ; elle n'a pas été trouvée. Le rapport complet 2025 n'a pas été consulté ; seuls ses indicateurs phares l'ont été.
- Plusieurs copies consultées sont des **copies non officielles** : la Cour des comptes 2025 sur campusmatin.com, le RSU CNRS 2024 sur un site de laboratoire et le document DGRST sur veron.com. Les originaux sur les sites officiels n'ont pas été consultés.

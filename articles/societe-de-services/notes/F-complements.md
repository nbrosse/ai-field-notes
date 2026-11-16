# F — Compléments documentaires (consultés le 2026-11-08)

Statut : **vérifié** = lu dans la source primaire citée (fichier téléchargé ou texte de l'article). **NON VÉRIFIÉ** = non confirmé dans une source consultée (repris d'une source secondaire, ou source inaccessible). Références : `notes/F.bib`.

## 1. Valeur produite : comparaison internationale (2024)

Fichier : `data/E_valeur_pays.csv` (OCDE, Productivity database `DSD_PDB@DF_PDB` 2.0 et Employment rate `DSD_LFS@DF_IALFS_EMP_WAP_Q`, API SDMX). Vérifié.

| Pays | PIB/hab PPA ($ courants) | PIB/heure PPA ($ courants) | Heures/travailleur | Taux d'emploi 15–64 (%) |
|---|---|---|---|---|
| France | 62 648 | 93,1 | 1 513 | 68,8 |
| Allemagne | 73 957 | 99,9 | 1 345 | 77,2 |
| Royaume-Uni | 62 814 | 84,2 | 1 538 | 74,8 |
| États-Unis | 86 146 | 100,1 | 1 702 | 71,9 |
| Italie | 62 288 | 80,7 | 1 715 | 62,2 |
| Japon | 54 232 | 59,9 | 1 617 | 79,4 |
| Corée du Sud | 61 051 | 59,4 | 1 860 | 69,5 |
| Espagne | 58 054 | 78,4 | 1 644 | 66,1 |

Lecture : la France a une productivité horaire proche de celle des États-Unis et de l'Allemagne (93 contre 100 $). Son PIB par habitant est pourtant plus bas, parce qu'elle a moins d'heures par travailleur que les États-Unis et un taux d'emploi plus faible que l'Allemagne. Le fichier donne aussi les valeurs à prix et PPA constants de 2020 : France 81,9 $/h, États-Unis 84,1, Allemagne 82,4. L'OCDE avertit que les niveaux d'heures se comparent mal entre pays. Des valeurs 2025 existent dans la base, mais elles sont provisoires.

Heures longues (`data/E_heures_longue.csv`, OWID = Huberman & Minns 2007 jusqu'en 1938, puis PWT 11.0 à partir de 1950). Vérifié. Pour la France : 3 168 h en 1870, 3 115 h en 1900, 2 933 h en 1913, 2 351 h en 1950, 1 920 h en 1973, 1 487 h en 2023. Rupture de source entre 1938 et 1950. Aucune valeur vers 1850 dans cette source ; Marchand & Thélot n'ont pas été consultés (**NON VÉRIFIÉ** pour 1850).

## 2. Productivité horaire de long terme

Fichier : `data/E_productivite_longue.csv` (Bergeaud, Cette & Lecat, base LTP v2.7, février 2026, téléchargée). Les taux de croissance annuels moyens ont été calculés par nous entre les années bornes. Vérifié.

- France : **5,6 %/an en 1950–1973**, 2,9 % en 1973–1995, 1,6 % en 1995–2005, 0,7 % en 2005–2019, −0,5 % en 2019–2024.
- 1950–1973 : Allemagne 5,9 %, Royaume-Uni 3,7 %, États-Unis 2,7 % (Italie 6,0 %, Japon 7,2 %).
- 1973–1995 : Allemagne 3,3 %, Royaume-Uni 2,1 %, États-Unis 1,3 %.

## 3. Désindustrialisation, choc chinois, intérim

**Demmou (2010)**, Cahiers de la DG Trésor n° 2010-01. Lu dans le PDF de juin 2010 (tableau de synthèse p. 5) ; fichier `data/E_desindustrialisation_demmou.csv`. Vérifié.
- Sur 1980–2007, l'industrie perd 1 913 500 emplois (−36 %), soit 71 000 par an. Externalisation vers les services : 25 % des pertes (le texte dit « entre un cinquième et un quart », 20 % ou 25 % selon le périmètre de services réintégré). Gains de productivité et déformation de la demande : 29 %. Commerce extérieur : 13 % en approche comptable, entre 9 % et 70 % en approche économétrique (IC à 95 %).
- Sur 2000–2007 : externalisation 5 %, productivité et demande 65 %, commerce 28 % (comptable) ou entre 9 % et 80 % (économétrique).
- Les effets ne somment pas à 100 % : selon l'auteure, ils ne sont ni exhaustifs ni indépendants.
- Trésor-Éco n° 77 (septembre 2010, « Le recul de l'emploi industriel en France de 1980 à 2007 : quelle est la réalité ? ») : la page de résumé reprend 25 %, « près de 30 % », et au moins 13 % (28 % sur 2000–2007). Vérifié sur la page web ; le PDF n'a pas été lu.

**Malgouyres (2017)**, JRS 57(3). Lu dans la version de travail (Banque de France WP 603, 2016). Vérifié pour cette version ; la version publiée n'a pas été lue.
- Chaque emploi manufacturier détruit par la concurrence chinoise entraîne la perte d'environ 1,5 emploi local hors du manufacturier. Cet effet multiplicateur est bien plus faible en heures ou en revenus.
- Effet national : la concurrence chinoise explique environ **13 % du recul de l'emploi manufacturier en 2001–2007**, soit environ 16 000 emplois sur la première période et 88 000 sur la seconde.
- Dans le manufacturier, elle polarise l'emploi et fait baisser les salaires de façon uniforme. Hors manufacturier, elle polarise les salaires.

**Intérim**
- L'industrie recourait à environ 275 000 intérimaires en 2006 (DARES, cité par Demmou 2010, p. 9). Vérifié dans Demmou.
- Chiffres récents, **NON VÉRIFIÉS** : ils viennent d'extraits de recherche qui citent la DARES, et les pages DARES et du ministère étaient bloquées par un captcha. L'intérim aurait perdu environ 120 000 ETP entre le 1er trimestre 2022 et le 4e trimestre 2024, dont environ −44 500 dans l'industrie. Les intérimaires feraient 6,9 % des effectifs industriels au 4e trimestre 2024, contre 2,6 % pour l'ensemble des salariés. Aucun niveau national récent en ETP dans l'industrie n'a été trouvé.

## 4. Femmes

- 1962 : environ 19 millions de personnes en emploi, « dont les deux tiers étaient des hommes ». Les femmes font donc environ un tiers de l'emploi, et 47 % en 2007 (recensements). Source : Marchand, Insee Première n° 1312 (2010). Vérifié ; le chiffre exact de 1962 n'est donné que par un graphique.
- 2024 (Insee Références 2025, enquête Emploi 2024) : **87,0 % des femmes en emploi travaillent dans le tertiaire, contre 66,7 % des hommes** (76,6 % pour l'ensemble). Vérifié. La part des femmes dans l'emploi, déduite par nous de ce tableau, est d'environ 48,8 % ; elle n'est pas publiée telle quelle sur la page (calcul, à confirmer).
- **Ngai & Petrongolo (2017)**. Vérifié pour la version de travail CEP DP 1204 (2013) ; les chiffres de la version publiée n'ont pas été lus.
  - Aux États-Unis (1968–2009), le modèle explique environ un tiers de la hausse du ratio de salaire femmes/hommes (0,64 → 0,77) et un tiers de celle du ratio d'heures marchandes.
  - Il explique aussi 44 % de la hausse des heures marchandes des femmes et 11 % de la baisse de celles des hommes.
  - La part des heures marchandes des femmes passées dans les services passe de 75 % à 88 % (de 51 % à 65 % pour les hommes).

## 5. Logement

Fichier : `data/E_logement.csv` (Insee, CNA base 2020, téléchargés). Vérifié.
- En 2024, la VA de la branche L (activités immobilières) atteint 380,3 Md€, soit **14,5 % de la VA totale** (14,1 % en 2025, provisoire).
- Loyers imputés en 2024 : 220,5 Md€ au total (7,5 % du PIB), dont 193,8 Md€ pour les propriétaires occupants de leur résidence principale (6,6 % du PIB). À comparer aux loyers effectivement payés : 76,8 Md€.
- La branche L emploie 405 800 personnes, soit **1,3 % de l'emploi** (2024).

## 6. Énergie

- (a) **Giraud & Kahraman (2014)**, document de travail du CES 2014.97, halshs-01151590, lu.
  - Résultat (vérifié) : estimé par un modèle à correction d'erreur sur 33 pays (1970–2011), le « dependency ratio » de long terme du PIB à l'énergie primaire est compris entre 0,6 et 0,7. Une hausse de 10 % de l'énergie par habitant s'accompagne d'environ 6 à 7 % de PIB par habitant.
  - Sous-échantillon OCDE : environ 0,6. Capital : moins de 0,2. Part de l'énergie dans les coûts : environ 0,08.
  - Une version dite « 50 pays » circule (présentations, BibBase), **NON VÉRIFIÉE** ; l'identifiant hal-01061209 n'a pas été consulté.
  - **Aucune publication en revue trouvée** (RePEc la recense comme « Post-Print » sans revue ; absence NON VÉRIFIÉE de façon exhaustive).
- (b) **Bruns, Gross & Stern (2014)**, Energy J. 35(4), résumé lu. Vérifié. Une fois corrigés le biais de publication et le surajustement des VAR, la littérature prise dans son ensemble ne montre pas d'effet causal (au sens de Granger) réel. En revanche, un effet robuste va du PIB vers l'énergie quand on contrôle les prix de l'énergie.
- (c) **Brockway et al. (2019)**, manuscrit accepté lu. Vérifié. En 2011, l'EROI mondial des fossiles est d'environ 30:1 au stade primaire mais d'environ **6:1 au stade final**, et il baisse (1995–2011). Au stade final, il est donc proche de celui des renouvelables (électricité renouvelable : typiquement 5:1 à 20:1).
- (d) **Brockway et al. (2021)**, résumé lu. Vérifié. Les effets rebond macroéconomiques pourraient effacer **plus de la moitié** des économies d'énergie attendues de l'efficacité énergétique. Les modèles intégrés les prennent mal en compte.
- (e) **Hamilton**, vérifié sur les résumés (RePEc / Crossref).
  - 1983 (JPE) : toutes les récessions américaines d'après-guerre sauf une (1960–61) ont été précédées, avec environ trois trimestres de décalage, d'une forte hausse du prix du pétrole brut. L'auteur précise que cela ne prouve pas la causalité.
  - 2009 (BPEA) : le choc de 2007–08 vient de la demande et non de ruptures d'offre, mais ses effets ont été semblables à ceux des chocs précédents. Sans lui, 2007T4–2008T3 n'aurait sans doute pas été une récession.
- (f) **Comin, Lashkari & Mestieri (2021)**, Econometrica 89(1). Vérifié.
  - Résumé publié : les effets revenu expliquent « the bulk » de la réallocation sectorielle à l'intérieur des pays.
  - La révision NBER d'octobre 2019 (lue) précise : **plus de 75 %** de la réallocation sectorielle de l'emploi prédite par le modèle.
  - La formulation exacte de la version publiée n'a pas été lue au-delà du résumé.

## 7. Métiers du soin (France Stratégie–DARES, *Les métiers en 2030*, mars 2022)

- Créations nettes d'emplois cumulées 2019–2030 (France métropolitaine) : **aides-soignants +110 000, aides à domicile +98 000**. Vérifié sur la diapositive de France Stratégie (REC, 16 mars 2023), qui reproduit les projections.
- Déséquilibre potentiel cumulé pour les aides à domicile : 224 000. Vérifié (même document).
- Postes à pourvoir (départs + créations) : aides à domicile environ 305 000 (dont 207 000 départs), aides-soignants environ 290 000 (dont 180 000 départs). **NON VÉRIFIÉ** : chiffres de sites secondaires, le rapport n'a pas pu être téléchargé.

## 8. IA générative

- **Brynjolfsson, Li & Raymond (2025)**, QJE 140(2), résumé lu. Vérifié.
  - Sur 5 172 agents de support client, l'assistant d'IA augmente la productivité (problèmes résolus par heure) de **15 % en moyenne** dans la version publiée ; le chiffre de 14 % est celui du document de travail NBER de 2023.
  - Les gains sont forts pour les agents peu expérimentés ou peu qualifiés, et faibles pour les plus qualifiés, dont la qualité baisse légèrement.
- **Humlum & Vestergaard**, NBER WP 33777.
  - Version de mai 2025 (lue) : effets nuls et précisément estimés sur les revenus et les heures enregistrées, avec des intervalles qui excluent des effets moyens de plus de 1 %. Les utilisateurs déclarent gagner en moyenne environ 3 % de leur temps de travail (2,8 %).
  - Révision de mars 2026 (titre changé, cf. SSRN « Still Waters, Rapid Currents… ») : effets nuls excluant plus de 2 % deux ans après ChatGPT, mais réorganisation des tâches. Vérifié sur la page NBER.
  - Non publié en revue à ce jour, d'après la page NBER.

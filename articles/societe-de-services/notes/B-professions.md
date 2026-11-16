# B. Métiers « manuels » et métiers « devant un écran » : notes de recherche

Consultation des sources : 2026-11-08. Données Eurostat mises à jour le 2026-10-30.
Fichiers : `data/B_isco_pays.csv`, `data/B_secteur_profession.csv`, `data/B_isco_2chiffres.csv`,
`data/B_insee_pcs_france.csv`, `data/B_teletravail.csv`, `data/B_polarisation_gms2014.csv`,
`data/B_exposition_ia.csv`, `data/B_oit2025_scores_isco4.csv`. Références : `notes/B.bib`.

Sauf mention contraire, les chiffres viennent de mes calculs sur les tables brutes Eurostat ou ILOSTAT (téléchargées par l'API). Le dénominateur est l'emploi total, forces armées et non-réponses comprises. Personnes de 15 ans ou plus (16 ans ou plus aux États-Unis).

---

## 1. Proposition de classification « écran / manuel »

**Règle de base (défendable, simple, comparable entre pays)** : on part des grands groupes ISCO-08.

| Groupe ISCO-08 | Libellé | Classement proposé |
|---|---|---|
| 1 | Directeurs, cadres de direction et gérants | écran / bureau |
| 2 | Professions intellectuelles et scientifiques | écran / bureau (**ambigu**) |
| 3 | Professions intermédiaires | écran / bureau (**ambigu**) |
| 4 | Employés de type administratif | écran / bureau |
| 5 | Personnel des services directs aux particuliers, commerçants et vendeurs | manuel / contact (« services manuels ») |
| 6 | Agriculteurs et ouvriers qualifiés de l'agriculture | manuel |
| 7 | Métiers qualifiés de l'industrie et de l'artisanat | manuel |
| 8 | Conducteurs d'installations et de machines, ouvriers de l'assemblage | manuel |
| 9 | Professions élémentaires (nettoyage, manœuvres, aides de cuisine…) | manuel |

Les colonnes `ecran_1a4`, `manuel_5a9` et `manuel_hors5_6a9` de `B_isco_pays.csv` appliquent cette règle.

**Pourquoi c'est défendable**
- Le même découpage est utilisé dans la littérature : la coupure entre cols blancs « qualifiés » (1 à 3) ou « de bureau » (4) et cols bleus ou services (5 à 9) est classique. Les indicateurs indépendants vont tous dans le même sens :
  - le télétravail possible selon Dingel et Neiman : 65 à 100 % pour les groupes de bureau, 0 à 28 % pour les groupes manuels et de vente (fait 9) ;
  - l'exposition à l'IA selon l'OIT (2025) : score moyen de 0,35 à 0,54 pour les groupes 1 à 4, contre 0,15 à 0,26 pour les groupes 5 à 9 (fait 12).

**Limites et cas ambigus (à dire explicitement dans l'article)**
1. **Le groupe 2 contient des métiers de contact, pas d'écran.** Il comprend les professionnels de santé (ISCO 22 : médecins et, selon les pays, infirmiers) et les enseignants (ISCO 23). En France en 2025 : ISCO 22 = 3,2 % de l'emploi, ISCO 23 = 4,7 % (`B_isco_2chiffres.csv`). Il faut y ajouter le groupe 3 santé (ISCO 32 = 3,4 %).
   - Version « écran strict » : 1 à 4 moins (22 + 23 + 32), soit environ **47 %** de l'emploi français en 2025, au lieu de 58,3 %. C'est mon calcul, avec des données à 2 chiffres fragiles (ruptures).
   - Dingel et Neiman classent pourtant les enseignants comme télétravaillables (98 %). Ils notent que les reclasser retirerait environ 6 points à leur estimation américaine.
2. **Le groupe 3 mélange techniciens d'atelier, agents de maîtrise, infirmiers (en Allemagne, ISCO 32 = 6,3 % de l'emploi) et commerciaux.** La frontière entre les groupes 2 et 3 dépend des conventions nationales.
   - Exemple : dans les services non marchands, le groupe 3 pèse 42,7 % de l'emploi en Allemagne (2019) contre 22,0 % en France. Les soignants allemands sont surtout codés en 3.
   - La somme 2 + 3 est plus robuste que chaque groupe pris seul.
3. **Le groupe 5 n'est pas homogène.** Les caissiers et les vendeurs (ISCO 52) utilisent un terminal, mais leur travail se fait debout et au contact du client. On les classe « manuel / contact ». Les téléconseillers sont en 42 (groupe 4) ou en 52 (« Contact Centre Salespersons », 5244, gradient 4 de l'OIT). Ce sont des cas limites : ils sont devant un écran, mais classés dans les services.
4. **Le groupe 4 contient des guichetiers et des réceptionnistes (ISCO 42)**, qui travaillent au contact du public mais sur écran.
5. **Le groupe 1 contient des gérants de commerce, d'hôtel et de restaurant (ISCO 14)**, souvent présents sur le terrain.
6. **« Devant un écran » est un attribut des tâches, pas des métiers.** Un ouvrier de maintenance utilise une tablette et un médecin un logiciel de dossiers. L'idéal serait une enquête sur l'usage de l'ordinateur (en France, par exemple, l'enquête Conditions de travail de la Dares, avec la question « utilisez-vous un ordinateur ? »). Je ne l'ai pas consultée : **NON VÉRIFIÉ**, piste pour aller plus loin.
7. **Alternative « routinier / non routinier »** (Autor, Levy et Murnane, 2003 ; Goos, Manning et Salomons, 2014). Elle croise cognitif/manuel et routinier/non routinier, et fait apparaître la polarisation (fait 10). La partition écran/manuel décrit le *lieu* du travail. La partition routinier ne l'est pas : elle décrit l'automatisabilité.

---

## 2. Faits stylisés numérotés

### Fait 1. En France, environ 58 % des emplois relèvent des groupes « bureau » (ISCO 1 à 4) et 40 % des groupes « manuels » (5 à 9) en 2025

Source : Eurostat, table lfsa_egais.

| Pays | Année | ISCO 1-4 | ISCO 5 | ISCO 6-9 | ISCO 5-9 |
|---|---|---|---|---|---|
| France | 2025 | 58,3 | 14,0 | 26,0 | 40,0 |
| Allemagne | 2025 | 60,2 | 14,0 | 24,8 | 38,8 |
| Italie | 2025 | 49,2 | 17,6 | 32,2 | 49,8 |
| Espagne | 2025 | 46,6 | 20,6 | 32,4 | 53,0 |
| Suède | 2025 | 63,3 | 16,3 | 19,8 | 36,1 |
| Danemark | 2025 | 56,1 | 18,9 | 22,2 | 41,1 |
| Royaume-Uni | 2019 | 59,9 | 17,4 | 22,2 | 39,6 |
| UE27 | 2025 | 54,1 | 16,0 | 28,9 | 44,9 |
| États-Unis (ILOSTAT, à partir du CPS) | 2025 | 60,8 | 14,7 | 24,5 | 39,2 |

Le détail par groupe est dans `B_isco_pays.csv`. France 2025 : groupe 1 7,4 %, 2 25,5 %, 3 17,6 %, 4 7,8 %, 5 14,0 %, 6 2,4 %, 7 9,2 %, 8 6,1 %, 9 8,3 %.

Sur la même source Eurostat, la France est **à peu près à la moyenne des pays du Nord-Ouest**. Elle est au-dessus de l'Italie et de l'Espagne, qui ont plus de services et vente et plus d'artisans et ouvriers qualifiés, et en dessous de la Suède.

### Fait 2. Les services manuels (soin, vente, restauration, nettoyage) pèsent plus que les ouvriers

- France 2025 : groupe 5 (services et vente) = **14,0 %**, groupe 9 (élémentaires) = 8,3 %, soit 22,3 % pour 5 + 9. Les ouvriers de l'industrie et de l'artisanat (7 + 8) pèsent 15,3 %.
- Détail à 2 chiffres pour la France en 2025 (`B_isco_2chiffres.csv`) :
  - aides-soignants et aides à domicile (ISCO 53) : 4,7 % ;
  - vendeurs (52) : 4,3 % ;
  - services directs aux particuliers, dont la restauration et la coiffure (51) : 3,5 % ;
  - aides de ménage et agents de nettoyage (91) : 4,0 % ;
  - conducteurs de véhicules (83) : 3,7 %.
- La Suède a le poids le plus élevé de soins personnels (ISCO 53 : 8,3 % en 2025). L'Espagne a le poids le plus élevé de vendeurs (52 : 9,9 %).
- **Les deux tiers des emplois manuels français sont dans les services** (`B_secteur_profession.csv`, colonne `part_secteur_dans_emploi_manuel`, France 2025) : 44,7 % dans les services marchands et 21,9 % dans les services non marchands. Seuls 14,9 % sont dans l'industrie manufacturière. Allemagne et Italie : 22 % et 21 % dans l'industrie manufacturière.

### Fait 3. L'industrie manufacturière contient beaucoup d'emplois de bureau, environ la moitié en France

Source : Eurostat, lfsa_eisn2, NACE C × ISCO-08.

| Pays (NACE C) | Année | ISCO 1 | ISCO 2 | ISCO 3 | ISCO 4 | Total 1-4 | Total 7-9 |
|---|---|---|---|---|---|---|---|
| France | 2019 | 8,5 | 11,0 | 24,6 | 4,0 | **48,1** | 48,4 |
| France | 2025 | 5,6 | 21,0 | 14,0 | 4,8 | **45,2** | 50,1 |
| Allemagne | 2019 | 5,6 | 12,9 | 16,9 | 11,1 | 46,5 | 47,7 |
| Italie | 2019 | 3,1 | 5,3 | 21,1 | 10,1 | 39,6 | 58,8 |
| Espagne | 2019 | 4,8 | 8,6 | 13,9 | 8,7 | 36,0 | 62,7 |
| Suède | 2019 | 7,1 | 12,1 | 24,8 | 7,4 | 51,5 | 46,7 |
| Royaume-Uni | 2019 | 13,5 | 20,4 | 12,2 | 6,9 | 53,0 | 44,0 |
| UE27 | 2019 | 5,3 | 9,8 | 16,2 | 7,8 | 39,0 | 57,7 |

- **Lecture** : en France, près d'un emploi manufacturier sur deux est un emploi de cadre, d'ingénieur, de technicien ou d'employé administratif.
- Les emplois manufacturiers ne représentent pourtant que 8,5 % des emplois « écran » français (2025). Les services marchands en regroupent 50 % et les services non marchands 34 %.
- **Rupture France 2021** : entre 2019 et 2025, ISCO 2 passe de 11 à 21 % et ISCO 3 de 25 à 14 % dans l'industrie manufacturière. C'est un artefact du passage à la PCS 2020 et de son transcodage en ISCO, pas un changement réel. La somme 2 + 3 est stable (35,6 % puis 35,0 %).
- Le CSV ne contient pas de ligne Danemark pour ce croisement. Suède : certaines cellules sont confidentielles.

### Fait 4. Industrie et services ont presque la même part d'emplois « écran »

France 2025 : 47,9 % d'emplois ISCO 1-4 dans l'industrie hors construction, 61,3 % dans les services marchands et 67,3 % dans les services non marchands. La construction est à 36,0 % et l'agriculture à 13,6 %.

La tertiarisation ne se confond donc pas avec la « bureaucratisation » de l'emploi :
- un tiers à un peu moins de 40 % des emplois des services marchands sont manuels ou de contact (5-9) ;
- environ la moitié des emplois de l'industrie sont des emplois de bureau.

### Fait 5. En France, la part des cadres a presque triplé depuis 1982 et dépasse celle des ouvriers depuis 2019

Source : Insee, enquête Emploi, nomenclature PCS (`B_insee_pcs_france.csv`).

| Catégorie | 1982 | 2024 |
|---|---|---|
| Cadres | 8,0 % | 23,0 % |
| Professions intermédiaires | 18,8 % | 25,2 % |
| Employés | 26,4 % | 24,8 % (13,9 qualifiés, 11,0 peu qualifiés) |
| Ouvriers | 29,9 % | 18,0 % (12,4 qualifiés, 5,6 peu qualifiés) |
| Agriculteurs | 7,5 % | 1,3 % |

- Au début des années 1980, il y avait presque quatre fois plus d'ouvriers que de cadres.
- La PCS française n'est pas l'ISCO : les « employés » de la PCS regroupent les groupes ISCO 4 et 5, c'est-à-dire du bureau *et* des services manuels. Pour la partition écran/manuel, l'ISCO est donc plus adaptée que la PCS à 6 postes.
- Les séries Insee 1982-2020 sont rétropolées par l'Insee ; je n'ai pas vérifié la méthode (rupture PCS 2020).

### Fait 6. Sur longue période, le groupe « bureau » progresse régulièrement (+3 à +6 points par période de 15 ans) et les métiers d'ouvriers reculent

Sources : Eurostat, lfsa_egais ; ISCO-88 jusqu'en 2010.

- France 1995 → 2010 (ISCO-88) : groupes 1 à 4 de 49,5 % à 53,2 % ; groupes 7 + 8 de 24,7 % à 19,3 %.
- France 2011 → 2019 (ISCO-08, sans rupture majeure) : groupes 1 à 4 de 53,7 % à 54,5 % ; groupe 2 de 16,6 % à 19,0 % ; groupe 4 de 9,6 % à 8,0 % ; groupe 5 de 17,0 % à 15,9 %.
- Allemagne 1995 → 2010 : groupe 7 de 18,8 % à 14,3 %.
- UE27 2011 → 2025 : groupes 1 à 4 de 47,9 % à 54,1 % ; groupe 6 de 4,6 % à 2,5 %.
- États-Unis 2011 → 2019 (ILOSTAT) : groupes 1 à 4 de 56,1 % à 58,0 %.
- **Ne jamais comparer directement 2010 et 2011** (rupture ISCO-88 → ISCO-08). Pour la France, le groupe 5 passe de 13,1 % à 17,0 % et le groupe 4 de 11,4 % à 9,6 % d'une année sur l'autre, par simple changement de nomenclature.

### Fait 7. Le groupe 4 (employés de bureau) recule presque partout : le bureau qui s'automatise

- France : 14,2 % en 2000 (ISCO-88), puis 9,6 % en 2011 et 7,8 % en 2025 (ISCO-08).
- Suède : 6,0 % en 2011, 5,5 % en 2025.
- États-Unis : 10,8 % en 2011, 9,9 % en 2019 (8,3 % en 2025, après la rupture de 2020).
- L'Allemagne fait exception : 12,1 % en 2011 et 12,3 % en 2025. L'Italie aussi : 12,5 % puis 11,8 %.

C'est le groupe au cœur du « milieu routinier » de Goos, Manning et Salomons : ISCO-88 41 a perdu 2,06 points entre 1993 et 2010 en Europe. C'est aussi le plus exposé à l'IA générative (fait 12).

### Fait 8. Télétravail possible : environ 38 % des emplois en France, selon Dingel et Neiman

Source : `B_teletravail.csv`.
- Dingel et Neiman (2020) appliquent leur classification O*NET aux structures ISCO de l'OIT (données 2018). France 37,7 % ; Allemagne 36,7 % ; Italie 35,0 % ; Espagne 31,7 % ; Danemark 41,4 % ; Suède 44,2 % ; Royaume-Uni 43,5 % ; Pays-Bas 41,5 % ; Suisse 44,9 % ; Luxembourg 53,4 % ; États-Unis 41,6 % (pondération ISCO, 2019).
  - Pour les États-Unis, le chiffre de l'article, pondéré par l'OES, est de 37 % des emplois et 46 % des salaires. L'écart entre 41,6 % et 37 % vient de la pondération : profession ISCO à 2 chiffres d'un côté, SOC à 6 chiffres de l'autre.
- Le JRC (Sostero et al.) trouve 37 % de l'emploi salarié de l'UE techniquement télétravaillable (version 2020), 36 % dans la version 2023. Les États membres sont entre 33 et 44 %, sauf cinq. Je n'ai pas vérifié le chiffre par pays pour la France : **NON VÉRIFIÉ**.

### Fait 9. Le télétravail se concentre là où le travail se fait sur écran

Dingel et Neiman, tableau 1, part des emplois américains faisables à domicile, par groupe SOC :
- informatique et mathématiques : 100 % ;
- enseignement : 98 % ;
- gestion : 87 % ;
- soutien administratif : 65 % ;
- vente : 28 % ;
- soins personnels : 26 % ;
- praticiens de santé : 5 % ;
- transport : 3 % ;
- production : 1 % ;
- construction, restauration, nettoyage : 0 %.

### Fait 10. Télétravail effectif en France : environ un salarié sur cinq chaque semaine, la moitié des cadres

- **Insee Première n° 2044** : en 2024, **18,2 %** des salariés ont télétravaillé au moins un jour par semaine (-0,6 point sur un an), dont **48,4 % des cadres** (-2,3 points). Parmi les télétravailleurs, 36,4 % le font un jour par semaine, 39,0 % deux jours et 24,6 % trois jours ou plus.
- **Eurostat (lfsa_ehomp, 20-64 ans)** :
  - France : 7,1 % de travail à domicile « habituel » et 16,0 % « parfois » en 2019 ; 17,3 % et 17,5 % en 2021 ; 11,3 % et 24,9 % en 2025.
  - UE27 2025 : 8,9 % et 14,4 %.
  - Pays-Bas 2025 : 12,0 % et 44,1 %.
  - Italie 2025 : 2,7 % et 5,5 %.
  - En France, le télétravail combiné (habituel et occasionnel) dépasse donc 36 % des personnes en emploi en 2025, soit près de son potentiel technique d'environ 38 %.
  - Rupture de série en 2021, et définitions différentes de celle de l'Insee.
- Insee Analyses n° 105 (mars 2025, avec la Dares) : 22 % des salariés du privé ont télétravaillé au moins une fois en quatre semaines au premier semestre 2024. **NON VÉRIFIÉ** sur le PDF (chiffre issu d'un résumé de recherche).

### Fait 11. Polarisation : en Europe, le milieu routinier recule de 9 points en 1993-2010, la France suit la tendance

Source : Goos, Manning et Salomons (2014), tableau 2 (`B_polarisation_gms2014.csv`). Part des heures travaillées, professions classées par salaire moyen européen de 1993.

| | Bas (4 professions) | Milieu (9 professions) | Haut (8 professions) |
|---|---|---|---|
| Europe, 16 pays (1993 ; variation 1993-2010) | 21,56 % ; +3,65 | 46,75 % ; -9,27 | 31,67 % ; +5,62 |
| France (1993 ; variation 1993-2010) | 19,92 % ; +4,19 | 46,69 % ; -8,60 | 33,39 % ; +4,41 |

- Polarisation dans les 16 pays.
- Le milieu est constitué des employés de bureau (41), des métiers de l'artisanat et de l'industrie (71-74) et des opérateurs et conducteurs (81-83).
- Le bas, en croissance, comprend surtout les services aux personnes (51 : +2,36 points) et les services élémentaires (91 : +1,95 point).
- Autor, Levy et Murnane (2003) : l'informatisation explique 60 % du déplacement de la demande en faveur des diplômés aux États-Unis entre 1970 et 1998.
- Autor et Dorn (2013) : la croissance des services peu qualifiés est le bas de la polarisation américaine.
- Autor (2015) : la polarisation ne devrait pas se prolonger très loin (résumé).
- France sur 1994-2007, données d'entreprises : polarisation confirmée par Harrigan, Reshef et Toubal (2021). Chiffres **NON VÉRIFIÉS**.

**Prolongement sur les données Eurostat récentes (mon calcul, regroupement approximatif à un chiffre)**
- Regroupement : haut = ISCO 1-3, milieu routinier = 4 + 7 + 8, bas = services 5 + 9.
- France 2011 → 2019 : haut de 44,1 % à 46,5 % ; milieu de 24,9 % à 24,0 % ; bas de 27,0 % à 25,2 %.
- Après 2011, on voit donc un **upgrading** plutôt qu'une polarisation : le bas ne croît plus. Ce constat rejoint le débat polarisation contre upgrading (Peugny, 2018 ; contenu **NON VÉRIFIÉ**).
- Ce regroupement à un chiffre n'est pas celui de Goos, Manning et Salomons (2 chiffres, classement par salaires) : ce n'est qu'un indice.

### Fait 12. Exposition à l'IA générative : le bureau est exposé, le manuel presque pas

**OIT 2023 (WP 96)**
- 24 % des tâches des employés administratifs (ISCO 4) sont à haute exposition, et 58 % à exposition moyenne.
- Dans les autres groupes : 1 à 4 % des tâches à haute exposition, au plus 25 % à exposition moyenne.
- Potentiel d'automatisation : 5,5 % de l'emploi dans les pays à haut revenu (8,5 % des femmes, 3,9 % des hommes), 0,4 % dans les pays à faible revenu.

**OIT 2025 (WP 140)**
- 25 % de l'emploi mondial est exposé, 34 % dans les pays à haut revenu (41 % des femmes, 28 % des hommes), 11 % dans les pays à faible revenu.
- Gradient le plus élevé : 3,3 % de l'emploi mondial, 9,6 % de l'emploi féminin dans les pays à haut revenu.
- Mon calcul sur le tableau A1, en moyenne simple des 427 professions :

| Groupe ISCO | Score moyen | Professions exposées (gradients 1-4) |
|---|---|---|
| 4 | 0,54 | 28 sur 29 |
| 2 | 0,39 | 39 sur 92 |
| 1 | 0,36 | 6 sur 30 |
| 3 | 0,35 | 28 sur 82 |
| 5 | 0,26 | 7 sur 39 |
| 8 | 0,20 | 1 sur 39 |
| 7 | 0,17 | 1 sur 65 |
| 6 | 0,16 | 0 sur 18 |
| 9 | 0,15 | 2 sur 33 |

**FMI (Cazzaniga et al., 2024)**
- Près de 40 % de l'emploi mondial est très exposé, environ 60 % dans les économies avancées : 27 % à haute complémentarité et 33 % à faible complémentarité.
- Royaume-Uni : près de 70 % ; États-Unis : environ 60 %.
- **Pas de chiffre pour la France** dans le texte.

**Eloundou et al. (preprint 2023, publié dans *Science* en 2024)**
- Environ 80 % des travailleurs américains ont au moins 10 % de leurs tâches exposées, et 19 % au moins 50 %.
- L'exposition croît avec le salaire.
- Chiffres de la version *Science* **NON VÉRIFIÉS**.

**Pour la France**, aucune des sources consultées ne publie de chiffre national. Une estimation par la structure ISCO est possible : la France a 7,8 % d'ISCO 4, contre 12,3 % en Allemagne et 11,8 % en Italie. Elle serait donc *moins* exposée que l'Allemagne par le canal « employés de bureau », mais plus par le canal des professions intellectuelles (25,5 % d'ISCO 2). C'est une inférence de ma part, à ne pas présenter comme un résultat publié.

---

## 3. Désaccords, ruptures et précautions

1. **ISCO-88 → ISCO-08 en 2011 (Eurostat)** : rupture majeure sur tous les pays.
   - UE27 : groupe 1 de 7,3 % à 5,4 % ; groupe 5 de 13,5 % à 16,7 %. Les gérants de petites entreprises et une partie des services ont été reclassés.
   - Les séries longues doivent être présentées en deux segments.
2. **France 2021** : nouveau questionnaire de l'enquête Emploi (règlement européen IESS) et passage de la PCS 2003 à la PCS 2020, transcodée en ISCO-08 (flags `b` et `d`). ISCO 2 gagne 2,8 points en un an (de 20,2 à 23,0 %), et ISCO 3 et 5 reculent d'autant. Pour 2019-2025, préférer les agrégats 1-4 et 5-9, voire 2 + 3, aux groupes pris un par un.
3. **Allemagne 2020** : rupture (intégration de l'EFT au Mikrozensus). ISCO 2 passe de 18,2 % à 20,3 % et ISCO 3 de 23,0 % à 19,9 %.
4. **États-Unis 2020** : passage du CPS aux codes de profession de 2018. Dans la série ILOSTAT, ISCO 3 passe de 14,5 % à 17,4 % et ISCO 5 de 17,4 % à 14,5 %. La série 2003-2010 en ISCO-08 est un recodage de l'OIT dont je n'ai pas vérifié le détail. Le chiffre de 2025 est une moyenne sur 11 mois (shutdown d'octobre 2025).
5. **Royaume-Uni** : plus de données Eurostat après 2019.
6. **Données à 2 chiffres** (`B_isco_2chiffres.csv`) : instables pour la France (ISCO 41 : 1,4 % en 2011, 3,3 % en 2019) et l'Allemagne (ISCO 41). À utiliser pour des ordres de grandeur d'une seule année.
7. **Dingel et Neiman pour les pays hors États-Unis** : on applique les scores O*NET américains aux structures ISCO nationales. On suppose donc qu'un métier a le même contenu partout. Les auteurs donnent 37 % pour les États-Unis (pondération OES) mais 41,6 % dans leur fichier pays (pondération ISCO) : il faut comparer les pays entre eux avec le même fichier.
8. **Mesures d'exposition à l'IA** : elles ne sont pas comparables entre elles. L'OIT note les tâches avec GPT-4, puis avec un panel et des experts ; le FMI utilise l'indice de Felten, Raj et Seamans ; Eloundou et al. combinent des annotateurs et GPT-4 sur O*NET. Toutes mesurent une exposition *potentielle*, pas des pertes d'emploi. L'OIT a *révisé à la baisse* l'exposition des employés de bureau entre 2023 et 2025.
9. **PCS et ISCO** : les « employés » de la PCS mélangent bureau (ISCO 4) et services manuels (ISCO 5). Les « professions intermédiaires » de la PCS ne coïncident pas avec ISCO 3 (infirmiers et instituteurs).

## 4. Non vérifié ou non trouvé

- **Dares, Métiers 2030** (France Stratégie et Dares, mars 2022) : d'après la presse, environ 800 000 postes à pourvoir par an jusqu'en 2030. Ingénieurs informatiques et métiers du soin seraient en tête des créations. Le PDF national était inaccessible (captcha) : **NON VÉRIFIÉ**, à ne pas citer sans contrôle.
- **Dares, Portraits statistiques des métiers** : non consultés.
- **BLS OES et CPS par grand groupe SOC** : non téléchargés. Les chiffres américains passent par ILOSTAT (ISCO-08).
- **Sostero et al.** : chiffre pour la France non trouvé.
- **Chiffres France de l'OIT et du FMI sur l'IA** : absents des textes consultés. L'OIT a un outil interactif par pays que je n'ai pas consulté.
- Étude citée dans les résultats de recherche selon laquelle la part des emplois télétravaillables en France serait passée de 14 % (1991) à 35 % (2019) et 45 % (2021) : le PDF n'a pas pu être lu, auteurs et méthode **NON VÉRIFIÉS**.

# H — Japon, science non européenne (1850–1950), Allemagne actuelle

Consulté le 2026-11-11. Les clés renvoient à `notes/H.bib`. Les pages ont été lues en ligne (WebFetch) ; seul le rapport Helmholtz a une copie locale dans le scratchpad de session (`G3/web/helmholtz2025.pdf`). L'API Nobel et nobelprize.org refusent l'accès automatique (403) ce jour : les Nobel viennent de `data/A_nobel_pays_decennie.csv` (`nobel2026api`).
Tout chiffre non confirmé dans une source consultée porte la mention **NON VÉRIFIÉ**. « CALCUL » désigne un ratio calculé ici.

## 1. Science non européenne, 1850–1950

- **Japon, ère Meiji** (`utokyo2026chronology`) : Tokyo Daigaku est créée en 1877, avec quatre départements (droit, sciences, lettres, médecine). Elle devient l'Université impériale en 1886, puis l'Université impériale de Tokyo en 1897, quand Kyoto reçoit la sienne.
- **RIKEN** (`riken2026history`) : fondé le 20 mars 1917, à l'initiative de l'industriel Eiichi Shibusawa, sur le modèle de la Kaiser-Wilhelm-Gesellschaft.
  - Sa réorganisation en laboratoires autonomes dirigés par des « chefs scientifiques » (1921–1922) n'est donnée que par des sources secondaires : **NON VÉRIFIÉ** sur la page officielle.
- **Nobel** (`data/A_nobel_pays_decennie.csv`, comptage par affiliation) :
  - Inde : 1 prix de physique dans la décennie 1921–1930 (Raman, 1930).
  - Japon : 0,5 prix de physique en 1941–1950 (Yukawa, 1949, affiliation partagée avec un établissement hors du Japon).
  - Aucun prix pour la Chine (par affiliation) avant 1951.
  - Sur 1901–1950, l'Inde et le Japon réunis pèsent 1,5 prix sur 163 lauréats-prix ayant une affiliation (CALCUL sur `A_nobel_pays_decennie.csv`, catégorie total, comptage fractionnaire, lauréats sans affiliation exclus). Corrigé à la relecture : une version antérieure donnait « sur 200 » (double compte de 1941–1950).

## 2. Japon : les laboratoires centraux d'entreprise

- Hitachi crée son laboratoire central de recherche (Central Research Laboratory) en 1942 (`hitachi2026crl`).
  - Vocation de recherche fondamentale à 10–20 ans : extrait de *Hitachi Review* (1962), **NON VÉRIFIÉ**.
- Toyota Central R&D Labs : 1960 (`toyota2026history`).
- Toshiba : Central Research Laboratory en 1961, après des laboratoires d'usine depuis 1899 et 1906 (`toshiba2026history`).
- Sharp aurait achevé ses Central Research Laboratories en novembre 1961 : extrait de recherche seulement, **NON VÉRIFIÉ**.
- L'idée d'un « boom des laboratoires centraux » dans les années 1960 (Odagiri et Goto, 1996) n'a pas pu être vérifiée : les dépôts de l'université Hitotsubashi n'étaient pas accessibles. **NON VÉRIFIÉ** ; ne pas l'écrire comme un fait établi.
- OCDE, MSTI (`oecd2026msti`, `data/C_ocde_msti_long.csv`), Japon en 2024 :
  - DIRD de 3,62 % du PIB (estimation) ;
  - entreprises : 78,9 % de l'exécution et 77,5 % du financement ;
  - État : 16,7 % du financement (estimation) ;
  - recherche fondamentale : 11,6 % de la DIRD (CALCUL ; entre 11,4 et 15,3 % depuis 1981).

## 3. Allemagne : les quatre grandes sociétés de recherche

| Société | Profil | Budget | Effectifs | Établissements | Clé |
|---|---|---|---|---|---|
| Max-Planck (MPG) | recherche fondamentale | un peu plus de 2,2 Md€ de fonds publics (2025) | ≈ 26 700 (fin 2025) | 85 (1er janv. 2026) | `mpg2026facts` |
| Fraunhofer | recherche appliquée sous contrat | 3,6 Md€ de volume d'activité (2025) ; recettes industrielles de 966 M€, soit 31 % du budget de fonctionnement | 30 898 (fin 2025) | non donné sur la page | `fraunhofer2026finances`, `fraunhofer2026employees` |
| Helmholtz | grands centres et infrastructures | 6,19 Md€ (2024), dont 36 % de ressources sur contrats | 47 650 (déc. 2024) | 18 centres | `helmholtz2025facts` |
| Leibniz | instituts thématiques et services | 2 237,6 M€ (2025) | 21 704 (2025), dont 56,5 % de scientifiques | 96 | `leibniz2026figures` |

- Les budgets ne sont pas comparables entre eux : fonds publics seuls pour la MPG, volume d'activité pour Fraunhofer, budget total pour Helmholtz et Leibniz.
- CALCUL : somme des effectifs ≈ 127 000 personnes (années 2024–2025 mélangées) ; ordre de grandeur seulement.
- Fraunhofer et Helmholtz : dotation de base de l'État fédéral et des Länder à 90:10.
- OCDE, MSTI, Allemagne : DIRD de 3,13 % du PIB en 2024 (provisoire) ; exécution 68,2 % entreprises, 17,6 % enseignement supérieur, 11,8 % État (2024, P ; rupture de série en 2022 pour l'État).

## 4. Modèle de Price

- `dorogovtsev2000structure` (DOI vérifié sur Crossref) : avec une probabilité proportionnelle à (citations reçues + A) et m références par nouvel article, γ = 2 + A/m. Price (A = 1) donne 2 + 1/m ; Barabási-Albert, qui compte le degré total, revient à A = m, d'où γ = 3.

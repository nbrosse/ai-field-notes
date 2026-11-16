# C — Comparaisons internationales : DIRD, financement, chercheurs (1913–2025)

Consulté le 2026-11-11. Les clés renvoient à `notes/C.bib` et les données sont dans `data/C_*.csv`.
Sauf mention contraire, « DIRD » désigne la **R&D totale au sens de Frascati** (GERD), toutes disciplines confondues, SHS comprises. La **science académique** s'en approche par la **DIRDES/HERD** (exécution par l'enseignement supérieur) et par la **recherche fondamentale**.
Tout chiffre non confirmé dans une source consultée porte la mention **NON VÉRIFIÉ**. Les mentions « CALCUL » désignent des ratios calculés ici à partir des sources.

## Fichiers

| Fichier | Contenu |
|---|---|
| `data/C_ocde_msti_long.csv` | OCDE MSTI de 1981 à 2024 au format long `pays,annee,indicateur,valeur,statut`. Pays couverts : 10 pays et zones, plus Israël, l'UE27, l'OCDE et le Taipei chinois. Indicateurs : DIRD en % du PIB et en M USD PPA 2020 ; parts BERD, GOVERD et HERD ; financement par les entreprises, l'État et l'étranger ; chercheurs ETP, en nombre et pour 1 000 emplois ; recherche fondamentale en % du PIB et en % de la DIRD (CALCUL) ; DIRDES en % du PIB ; part de la défense dans le GBARD. La colonne `statut` reprend les drapeaux OCDE (B rupture, D définition, E estimation, P provisoire). (`oecd2026msti`) |
| `data/C_blocs_part_dird.csv` | DIRD en PPA 2020 et part dans l'ensemble « OCDE + Chine + Taipei » (CALCUL) pour 11 pays et zones, de 1995 à 2024. |
| `data/C_usa_rd_national_1953_2024.csv` | États-Unis de 1953 à 2024 (NCSES *National Patterns*) : PIB, R&D courante et constante, R&D/PIB, financement fédéral et des entreprises (en % du PIB et en % de la R&D), recherche fondamentale et sa part fédérale. (`ncses2026patterns`) |
| `data/C_usa_rd_federal_fonction_1949_2025.csv` | Dépenses fédérales de R&D par fonction de 1949 à 2025 (OMB, table 9.8) : DoD, défense totale, NASA, NSF, science atomique, énergie, NIH, santé, agriculture, avec les parts en % (CALCUL). (`omb2024hist98`) |
| `data/C_usa_federal_recherche_agences_2016_2025.csv` | Engagements fédéraux pour la recherche, la recherche fondamentale et la R&D totale par agence (HHS/NIH, DOE/Office of Science, DoD, NASA, NSF), de FY2016 à FY2025. (`ncses2026fedfunds`) |
| `data/C_usa_federal_recherche_disciplines_2024.csv` | Recherche fédérale par discipline, FY2024 et FY2025. (`ncses2026fedfunds`, tableau 23) |
| `data/C_usa_rd_avant1945.csv` | Repères d'avant 1945 : dépenses de recherche de 1930 et 1940 par secteur (`bush1945endless`) et emploi des laboratoires industriels de 1921 à 1946 (`mowery1995boundaries`). |
| `data/C_urss_russie.csv` | URSS : « travailleurs scientifiques » de 1913 à 1986 et dépense de science de 1940 à 1975. Russie : chercheurs, personnel et DIRD de 1989 à 2005 (CSRS, HSE). (`narkhoz1987scientists`, `bse1977sssr`, `gokhberg1997russian`, `hse2007indikatory`) |
| `data/C_coree_1965_2005.csv` | Corée de 1965 à 2005 : R&D en USD, financement public et privé, R&D/PIB, chercheurs, centres de R&D d'entreprise. (`chung2007excelsior`) |
| `data/C_inde_monde.csv` | Inde, monde et groupes de revenu de 1996 à 2023 (Banque mondiale/ISU), plus les régions et pays de l'UNESCO Science Report 2021 pour 2014 et 2018. (`worldbank2026wdi`, `unesco2021science`) |

D'autres sous-agents ont produit des fichiers voisins : `B_dird_france_msti.csv`, `D_us_budgets_agences.csv` et `D_us_recherche_fondamentale_champs.csv`. Il faudra vérifier leur cohérence au moment de l'assemblage.

## Faits stylisés

**F1. La R&D comme activité de masse est née après 1940 aux États-Unis. Avant-guerre, c'était une activité industrielle de quelques dizaines de milliers de personnes.**
- Le comité Bowman (`bush1945endless`) estime la recherche scientifique américaine à environ **165 M USD en 1930** et **345 M USD en 1940** : 116 puis 240 pour l'industrie, 24 puis 69 pour l'État, 20 puis 31 pour les universités, 5,2 puis 4,5 pour les instituts dotés. Cela représente environ **0,18 % puis 0,33 % du PIB** (CALCUL, avec le PIB BEA).
- La recherche « pure » d'avant-guerre ne pèse qu'environ 40 M USD, contre 227 M USD pour l'appliquée (rapport 1 à 6).
- Les laboratoires industriels emploient **2 775 scientifiques et ingénieurs en 1921, 27 777 en 1940 et 45 941 en 1946** (`mowery1995boundaries`). La chimie en représente environ 30 à 40 %.
- Le budget de recherche fédéral passe de 69 M USD en 1940 à **720 M USD en 1944**, soit un facteur 10 en quatre ans.
- Ces chiffres ne relèvent pas du concept de Frascati (le développement militaire n'est pas compté) : ils ne se raccordent pas directement à la série de 1953.

**F2. États-Unis de 1953 à 2024 : l'intensité double, mais la source de financement s'inverse.** (`ncses2026patterns`)

| | 1953 | 1964 | 1978–79 | 1980 | 2000 | 2022 | 2024 (prév.) |
|---|---|---|---|---|---|---|---|
| R&D/PIB (%) | 1,33 | **2,79** | 2,07 (1978) | 2,21 | 2,61 | **3,42** | 3,39 |
| Financement fédéral (% PIB) | 0,71 | **1,86** | 1,04 (1979) | 1,05 | 0,66 | 0,63 | 0,63 |
| Financement des entreprises (% PIB) | 0,58 | 0,86 | 0,99 (1979) | **1,08** | 1,81 | 2,58 | 2,54 |
| Part fédérale de la R&D (%) | 53,9 | **66,8** | 49,2 (1979) | 47,4 | 25,1 | 18,4 | 18,7 |
| Recherche fondamentale (% de la R&D) | 8,9 | 12,5 | 14,1 (1979) | 13,8 | 15,7 | 14,6 | 14,6 |
| Part fédérale de la recherche fondamentale (%) | 57,6 | 70,7 | 70,9 (1979) | 70,3 | 57,8 | 40,6 | 39,9 |

- Le **croisement a lieu en 1980** : à partir de cette année, les entreprises financent davantage de R&D que l'État fédéral.
- Le pic fédéral de 1964 correspond à Apollo et à la course aux missiles. L'État fédéral finance aujourd'hui **moins de 1 dollar de R&D sur 5** et seulement **40 % de la recherche fondamentale**, contre 71 % vers 1965–1980 (CALCUL, tableau 7). Les entreprises et les universités financent désormais elles-mêmes une part croissante de la recherche fondamentale.

**F3. La bascule fédérale : de la défense et de l'espace vers le biomédical.** Il s'agit de dépenses effectives, en % de la R&D fédérale (`omb2024hist98`, CALCUL).

| | 1953 | 1959 | 1966 | 1979 | 1987 | 2000 | 2016 | 2018 | 2025 (est.) |
|---|---|---|---|---|---|---|---|---|---|
| Défense (DoD + nucléaire militaire) | **84,0** | 84,0 | 47,6 | 46,1 | **69,7** | 55,5 | 53,8 | 43,0* | 50,6 |
| NASA | 2,7 | — | **35,9** | — | — | 8,6 | — | — | 6,3 |
| Santé (NIH + autres) | 2,4 | 3,4 | 4,9 | 12,3 | 10,9 | 21,5 | 23,0 | **30,1** | 25,6 |
| NSF | ~0 | — | 1,2 | — | — | 3,3 | — | — | 4,2 |

\* Rupture de 2017 : une partie de la R&D de défense est reclassée en acquisition d'équipement (24,5 Md USD de dépenses).

- La défense reste la première fonction **en R&D totale**, car elle finance le développement des systèmes d'armes. En FY2024, le DoD engage 97,9 des 194,2 Md USD de la R&D fédérale.
- En **recherche** (fondamentale et appliquée, hors développement), le biomédical domine (`ncses2026fedfunds`, FY2024). HHS/NIH engage **49 % de la recherche fédérale** (48,7 sur 99,6 Md USD) et **48 % de la recherche fondamentale** (22,8 sur 47,5). Le DOE Office of Science, héritier de l'AEC et principal financeur de la physique, n'en engage que 6,5 Md USD, soit 14 %. La NSF en engage 5,8 Md USD, soit 12 %.
- **Par discipline**, la recherche fédérale de FY2024 se répartit ainsi : sciences de la vie **38,8 %** (biomédical 19,5 %, santé 13,6 %), ingénierie 17,6 %, sciences physiques **12,8 %** (physique 4,0 %, chimie 2,6 %), informatique 6,7 %, mathématiques **0,9 %**.
- **Lacune** : je n'ai pas de série par discipline avant 2016. La série AAAS « Federal Research by Discipline, 1970–2022 » existe, mais le site a bloqué le téléchargement automatique. Le chiffre souvent cité, selon lequel les sciences physiques dépassaient les sciences de la vie vers 1970, est donc **NON VÉRIFIÉ** ici.

**F4. 1981–2024 : l'OCDE se « privatise », et la France reste au milieu, avec une recherche publique encore lourde.** (`oecd2026msti`)
- DIRD/PIB en 2024 : Israël 6,76 · **Corée 5,13** · Taipei 4,10 · Japon 3,62 · États-Unis 3,44 · Allemagne 3,13 · Royaume-Uni 2,75 (2023) · OCDE 2,72 · **Chine 2,69** · **France 2,18** · UE27 2,13 · Italie 1,38 · Russie 1,10 (2020) · Inde 0,65 (2020, Banque mondiale).
- France de 1981 à 2024 : la DIRD passe de 1,89 à 2,18 % du PIB, avec un **pic de 2,30 % en 1990**, et stagne depuis trente ans.
  - Part de l'État dans le financement : **53,4 → 33,1 %** (2023).
  - Part des entreprises dans le financement : 40,9 → 54,1 %.
  - Part de l'État dans l'exécution (GOVERD : CNRS, CEA, etc.) : **23,6 → 12,0 %**. Part de l'enseignement supérieur (HERD) : 16,4 → 20,4 %.
  - Chercheurs pour 1 000 emplois : 3,8 → 11,8, un niveau supérieur à celui des États-Unis (10,6) et du Japon (10,2), mais inférieur à celui de la Corée (17,6).
  - Défense dans le GBARD : **40 % (1990) → 7,8 % (2024)**.
- Part de l'État dans le financement en 2023–2024 : États-Unis 19,3 % · Japon 16,7 % · Chine 16,8 % · Corée 20,5 % · Allemagne 29,8 % · UE27 30,4 % · France 33,1 % · Italie 36,9 % · Russie **67,8 %** (2020).
- Israël et le Royaume-Uni sont les deux cas de financement par l'**étranger** : 44,8 % (Israël, 2023, filiales de multinationales) et 10,5 % (Royaume-Uni, 2023), contre 8,6 % pour la France et 0,3 % pour la Chine.

**F5. Part de la recherche fondamentale (CALCUL : G_BR/GERD) : la Chine fait de l'aval.** Dernière année disponible : Italie 25,8 % (2023) · **France 20,6 %** (2023 ; 25,1 % en 2010) · Russie 17,5 % (2020) · Corée 14,7 % · **États-Unis 14,4 %** · Japon 11,6 % · Taipei 7,7 % · **Chine 6,9 %** (2024) · Israël 6,4 % (hors défense).
- La Chine reste **entre 4,6 et 6 % de 1991 à 2019** et monte à 6,9 % en 2024. Le chiffre « ≈ 6 % » de la commande est donc confirmé pour les années 2010, avec une légère hausse depuis.
- La DIRDES chinoise ne représente que 8,4 % de la DIRD et 0,23 % du PIB, contre 0,44 % en France et 0,38 % aux États-Unis.
- Allemagne et Royaume-Uni : aucune série récente de recherche fondamentale dans le MSTI (l'Allemagne s'arrête en 1993, le Royaume-Uni en 2013).

**F6. Chine : de 0,7 % du PIB et 14 Md USD PPA en 1991 à la parité avec les États-Unis en volume.** (`oecd2026msti`, USD PPA 2020)
- DIRD/PIB : 0,72 % (1991) → **0,57 % (1995, creux)** → 0,88 % (2000, rupture B) → 1,68 % (2010) → 2,36 % (2020) → 2,69 % (2024).
- En volume : 14,3 Md (1991) → 43,2 Md (2000) → 224 Md (2010) → **859 Md (2024, E)**, contre **848 Md** pour les États-Unis (2024, D).
  - Ratio Chine/États-Unis : 0,06 en 1995, 0,47 en 2010, **1,01 en 2024**.
  - La Chine dépasse l'UE27 en 2016 (429 contre 415 Md).
- Dans l'ensemble « OCDE + Chine + Taipei » (CALCUL, `C_blocs_part_dird.csv`), la part de la Chine passe de **4,2 % (2000) à 29,5 % (2024)**. Sur la même période, les États-Unis passent de 38,0 à 29,1 %, l'UE27 de 27,9 à 17,4 %, le Japon de 13,6 à 7,0 % et **la France de 5,8 à 2,8 %**.
- Chercheurs ETP : la Chine en compte **3,18 M** (2024), contre 1,73 M aux États-Unis (2023). Mais elle n'en a que 4,3 pour 1 000 emplois.
- La structure est très « industrielle » : entreprises **77,7 %** de l'exécution et **79,5 % du financement**, État 16,8 % du financement, étranger 0,3 %.

**F7. URSS et Russie : une superpuissance en effectifs qui s'effondre de moitié en quatre ans.**
- « Travailleurs scientifiques » soviétiques (`narkhoz1987scientists`), en milliers : 11,6 (1913, `bse1977sssr`) · **98,3 (1940)** · 162,5 (1950) · 354,2 (1960) · **927,7 (1970)** · 1 373,3 (1980) · **1 500,5 (1986)**.
  - La croissance est de +160 % sur la seule décennie 1960–1970.
  - Ces chiffres suivent la **définition soviétique** : tous les titulaires de grades et tout l'enseignement supérieur, quel que soit l'emploi. Ils ne sont pas comparables aux chercheurs Frascati.
- Dépense de « science » (budget et autres sources), en Md de roubles : 0,3 (1940), 6,9 (1965), 11,2 (1970), 17,4 (1975) (`bse1977sssr`, source secondaire **NON VÉRIFIÉ**).
- **Effondrement en Russie** (`gokhberg1997russian`, `hse2007indikatory`) :
  - Chercheurs : **1 118 800 (1989)** → 992 600 (1990) → 804 000 (1992) → **525 300 (1994)** → 426 000 (2000) → 391 100 (2005). C'est **−47 % entre 1990 et 1994** et −57 % entre 1990 et 2000.
  - Personnel total de R&D : 1 943 400 (1990) → 1 106 200 (1994).
  - DIRD réelle : **−77 % entre 1990 et 1994** (de 10,9 à 2,5 Md roubles de 1989).
  - DIRD/PIB : 2,03 % (1990) → 0,74 % (1992).
  - L'Académie des sciences résiste mieux : −14 % de personnel.
- Après 2000, la Russie stagne à **1,0–1,1 % du PIB** (MSTI jusqu'en 2020), avec 400 000 chercheurs ETP (397 187 en 2020). L'État y finance **68 %** de la R&D, l'un des profils les plus étatiques de l'échantillon.

**F8. Corée : de 0,26 % du PIB en 1965 à plus de 5 % en 2024, avec un basculement public → privé dans les années 1980.**
- Chung (`chung2007excelsior`, d'après le MOST) :
  - DIRD/PIB : 0,26 % (1965) · 0,38 (1970) · 0,42 (1975) · 0,77 (1980) · 1,58 (1985) · 1,95 (1990) · 2,50 (1995).
  - Part de l'État dans le financement (CALCUL sur les montants) : **≈ 90 % (1965)** → 64 % (1980) → **19 % (1990)**.
  - Chercheurs : 2 135 (1965) → 70 503 (1990).
  - Centres de R&D d'entreprise : 0 (1965) → 966 (1990) → 11 810 (2005).
- OCDE : 1,66 % (1991, D) → 3,18 % (2010) → **5,13 % (2024, P)**. La Corée **dépasse le Japon en 2010** (3,18 contre 3,10 %). Elle compte 17,6 chercheurs pour 1 000 emplois en 2024.
- **Japon** : 2,00 % (1981, ajustement ETP OCDE ; 2,28 % en définition nationale) → 2,91 % (1990, déf. nationale) → 3,62 % (2024).
  - Chercheurs ETP : 311 000 (1981) → 648 000 (2000), puis **plateau autour de 650 000–700 000 depuis 2000**.
  - La part du Japon dans « OCDE + Chine + Taipei » est divisée par deux (13,6 → 7,0 %).

**F9. Le monde : une R&D d'environ 2 % du PIB, concentrée dans le G20 et en Asie de l'Est.**
- UNESCO (`unesco2021science`), de 2014 à 2018 : la DIRD mondiale progresse de **+19,2 %** et le PIB de +14,8 %. L'intensité passe de **1,73 à 1,79 %** du PIB et les chercheurs ETP de 1 245 à **1 368 par million** d'habitants (+13,7 %).
  - La Chine explique **44 %** de la hausse de la DIRD mondiale, les États-Unis 19,4 %, l'UE 11,0 %, la Corée 4,7 %, l'Inde 3,8 % et le Japon 0,3 %.
  - Le G20 représente 93 % de la DIRD mondiale.
- Intensité en 2018 : Amérique du Nord 2,73 % · Asie de l'Est et du Sud-Est 2,13 · UE 2,02 · Asie du Sud 0,60 · Amérique latine 0,66 · États arabes 0,59 · Afrique subsaharienne **0,51** (124 chercheurs par million, contre 4 432 en Amérique du Nord).
- **Inde** (Banque mondiale) : 0,64 % (1996) → **0,86 % (2008, pic)** → 0,65 % (2020). Elle compte 253 à 259 chercheurs par million (2018–2020), soit **un vingtième de la Corée**.

**F10. La défense dans les budgets publics de R&D (GBARD), en 1981 puis en 2024 ou à la dernière année disponible** (`oecd2026msti`) : États-Unis 54,6 → 51,5 % (2025 ; pic de 67,6 % en 1985) · Royaume-Uni 46,3 → 15,6 % (2023) · **France 38,4 → 7,8 %** · Allemagne 8,9 → 7,6 % · Corée 22,4 % (1999) → 17,1 % · Japon < 6 % · Italie < 1 %. Moyenne OCDE : 30,9 % (1991) → 21,7 %. UE27 : 16,1 → 4,8 %. Depuis la fin de la guerre froide, la R&D publique européenne s'est presque entièrement civilisée, ce qui n'est pas le cas aux États-Unis.

## Désaccords entre sources

- **Monde, 2018** : la Banque mondiale (WDI) donne 2,22 % du PIB et 1 524 chercheurs par million, l'UNESCO 1,79 % et 1 368. Les WDI publient des moyennes pondérées des pays déclarants, sans imputation des non-déclarants. **Je n'ai pas calculé de total mondial** : multiplier le ratio WDI par le PIB PPA mondial donnerait environ 3,3 billions USD PPA 2021 en 2018, une valeur incohérente avec la somme OCDE + Chine (≈ 2,2 billions en PPA 2020).
- **Russie, 1990** : 2,03 % du PIB selon le CSRS contre 1,89 % selon le MSTI. Chercheurs en 1994 : 525 300 en effectifs physiques (CSRS) contre 621 790 « ETP » au MSTI. L'introduction du rapport IIASA donne 1 227 000 → 540 000 pour 1990–1994, contre 992 600 → 525 300 dans son annexe A2.1. Les définitions diffèrent ; je retiens l'annexe.
- **Corée** : 1,95 % (1990, MOST via Chung) contre 1,66 % (1991, MSTI, drapeau D). Dans le tableau de Chung, les ratios « gouv:privé » de 1965 et 1970 (61:39 et 97:03) contredisent les montants (90 % et 88 %).
- **Japon** : 2,28 % (1981, définition nationale, chercheurs comptés par tête) contre 2,00 % (MSTI, ajusté en ETP).
- **États-Unis** : le NCSES donne une part fédérale de 18,7 % (2024) et l'OCDE une part « État » de 19,3 %, car l'OCDE ajoute les États fédérés. Pour la défense, l'OMB (dépenses effectives) et le NCSES (engagements) ne mesurent pas la même chose.
- **URSS** : pour 1913, la BSE donne 11,6 milliers (URSS), le Narkhoz RSFSR 1960 8,0 milliers (territoire de la RSFSR) ; le Narkhoz RSFSR donne aussi 61,9 milliers en 1940 pour la RSFSR, contre 98,3 pour l'URSS.

## Points non vérifiés et lacunes

- **URSS** : je n'ai pas de dépense scientifique soviétique en % du revenu national ni pour 1980–1990. L'ordre de grandeur souvent avancé (« 3 à 5 % du revenu national ») est **NON VÉRIFIÉ**. Les chiffres de dépense de la BSE ont été vus via un miroir wiki (**NON VÉRIFIÉ** sur l'original). Je n'ai trouvé aucun chiffre tiré de Graham (1993), qui n'est cité que comme cadre. La part de la Russie dans la science soviétique (« ≈ deux tiers ») est **NON VÉRIFIÉE**.
- **Chine avant 1991** : il n'existe pas de série Frascati. Les statistiques chinoises de « dépenses S&T » des années 1980 n'ont pas été collectées.
- **Japon avant 1981** et **Corée entre 1991 et 1995** en définition nationale : non collectés. Le MEXT et le Statistics Bureau publient des séries depuis 1953, mais je n'ai pas trouvé de fichier téléchargeable.
- **Inde avant 1996** : non collecté (le DST, *R&D Statistics at a Glance*, publie des séries plus anciennes).
- **AAAS** (séries par agence 1976–2025 et par discipline 1970–2022) : le téléchargement a été refusé (vérification anti-robot). Je l'ai remplacé par l'OMB (fonctions depuis 1949) et le NCSES (agences depuis FY2016). Une série NCSES par agence existe dans les éditions antérieures de *Federal Funds* (tables historiques 1951–), mais elle n'a pas été récupérée.
- **Total mondial en USD PPA et parts régionales en volume** : l'UNESCO les publie dans l'annexe B1 du *Science Report 2021*, que je n'ai pas extraite (figure 1.1 illisible en texte). Les parts du fichier `C_blocs_part_dird.csv` portent sur « OCDE + Chine + Taipei », pas sur le monde.
- **Royaume-Uni** : la forte hausse entre 2010 et 2015 (1,63 → 2,26 % du PIB) vient en grande partie de la révision de la BERD par l'ONS, et non d'une hausse réelle. Il faut la traiter comme une rupture.
- **Bush 1945** : l'année exacte de l'estimation « pure / appliquée » est « avant-guerre » (1938 pour la partie industrielle). Elle est codée 1938 dans le CSV.

# F — Vérification des faits (2026-11-11)

Les références sont dans `notes/F.bib` (35 entrées, aucune clé en doublon avec `references.bib`). Les fichiers téléchargés sont dans le scratchpad de session, sous `F/web1` et `F/web2`. Légifrance bloque curl (Cloudflare) : les textes officiels ont été lus en ligne, sans copie locale.

## 1. Traçabilité : erreurs et imprécisions

Les valeurs ont été recalculées avec `python3 -I` sur les CSV.

### Erreurs

| Lieu | Texte | Données / source | Correction |
|---|---|---|---|
| 07-marche-metriques:21 (et notes/B:60) | défense 38–40 % des crédits de R&D, 1981–1990 | B_dird_france_msti.csv, `cbrd_defense_pct` : 38,4 (1981), 32,5–32,9 (1983–86), 35,9 (1987), 40,1 (1990) | « 33 à 40 % » ; ou « 38 % en 1981, 40 % en 1990 » |
| 07:82, légende fig-cir | dépense fiscale « réalisée (2021, 2024) », \parencite{plf2026voies} | B_cir.csv, ligne 2021 : 6 300, « prevision PLF 2021 », source PLF2021_VM_via_CNEPI | 2021 = prévision ; citer cnepi2021cir |
| 09-geographie:76 (et notes/C:117) | Inde « un vingtième de la Corée » | Inde 250–259 chercheurs/M hab (WDI ; 253 selon USR2021) ; Corée environ 7 900–8 600 (MSTI 408 370–446 739 ETP pour 51,6 M hab) | environ 1/30 à 1/34 |
| 05-laboratoire-usine:15 | 1 200 à 1 500 physiciens universitaires vers 1900 (Forman 1975) | wroblewski2000physics : environ 1 040 par pays d'après Forman et al. ; 1 083 au total mondial | « environ 1 100 » |
| 05:37 (et notes/C:29) | chimie « 30 à 40 % du total » | C_usa_rd_avant1945.csv : 39,7 % (1921), 27,6 % (1940), 30,6 % (1946) | « 28 à 40 % » |
| 05:38 | « un peu plus de 100 laboratoires vers 1900 et plus de 2 300 en 1946 » (Hounshell) | absent des CSV et des notes | à sourcer ou retirer |
| 04:46–52, 61 | parts Wikidata (France 9,7 / 16,1 / 16,3 / 7,1 / 3,0 %, ×2,6, ×4,8) | non reproductibles depuis A_wikidata_scientifiques_naissance.csv : le dénominateur « lieu connu » (notes/A:127–133) n'est pas dans le CSV | ajouter ce total au CSV ; dire quel dénominateur est utilisé |
| 08-disciplines:27 | ITER : coût « à la charge de l'UE », 21,6 → 25,8 Md€ | eca2025jointundertakings, § 2.35 : estimation à achèvement des obligations de F4E (Euratom + France), 21,2 Md€ fin 2023 (21,6 en valeur 2024) → 25,8 Md€ fin 2024. Rapport annuel sur les entreprises communes, pas un rapport spécial | reformuler |
| 04-science-etat:12 | École normale « refondée en 1808 puis en 1845 » | ulm2026textes : rétablie en 1808, supprimée en 1822, recréée en 1826, nommée « École normale » en 1830 ; 1845 = ajout de « supérieure » | « rétablie en 1808, recréée en 1826 » |

### Imprécisions

**France**

- 01:14 : 2,28 % en 1994 est exact (2,282). Mais le pic est 2,334 en 1993, comme le dit 07:17, et la comparaison traverse les ruptures de 1997, 2000, 2004, 2010 et 2014. Harmoniser avec 07:17 : « entre 2,0 et 2,3 % depuis trente ans ».
- 06:74, légende fig-france-dird : la liste des ruptures omet 2000. 1992 ne concerne pas la DIRD totale.
- 02:39 : la même liste omet 2001 et 2006 (DIRDE).
- 07:17 : 9,5 Md€ vient de MSTI et 64,1 Md€ du SIES, mais seul sies2026dird est cité.
- 05:98 contredit 05:65 sur la date du premier financement de chercheurs à plein temps (1935 ou 1930).

**Nobel**

- 05:82 et 09:17 : France 1901–1940 = 16/127 = 12,6 %, donc « 13 % ».

**Comparaisons internationales**

- 02:101, 07:135, 09:64 : États-Unis 14,4 % de recherche fondamentale « en 2023 ». MSTI donne 14,57 en 2023 ; 14,4 correspond à 2022 ou 2024.
- 09:64 : Chine « 4,6 à 6 % » ; le minimum est 4,50 (1992).
- 09:23 : la Chine dépasse les États-Unis en articles en 2011, repasse derrière de 2012 à 2020, et ne les dépasse durablement qu'en 2021.
- 09:62 : Chine 3,18 M de chercheurs (2024) contre États-Unis 1,73 M (2023). Préciser les années.
- 09:72 : Russie depuis 2000, DIRD de 0,97 à 1,20 % du PIB ; financement public de 54,8 % en 2000, environ 68 % seulement dans les années 2010.
- 09:74 : Corée 1,95 % (1990, Chung) puis 5,13 % (MSTI). Rupture de série (MSTI donne 1,66 en 1991).

**Industrie, Big Science, disciplines**

- 05:19 : Murmann couvre 1850–1914 selon le titre du livre (1857 dans l'annotation). 05:22 : « (et françaises) » n'est pas dans la source.
- 06:8 : 69 → 720 M$ = fédéral plus estimation des États, pas « budget fédéral ». 06:8 et 06:10 : doublon bib, bush1945endless et bush1945science.
- 06:52 : la hausse vaut +162 %, pas +160 %.
- 08:26 : 2,63 Md$ = tout Basic Energy Sciences, pas seulement les sources.
- 08:91 : 13,5 % = tout le secteur santé, pas la seule pharmacie.

**OpenAlex et métriques**

- 02:61 : l'indice 2,38 vaut pour 2023, pas pour 2017–2022.
- 01:16, 09:24–26, 11:39 : l'année 2025 d'OpenAlex est incomplète ; le signaler.
- 11:39 : le 2,3 % vient d'OpenAlex mais est cité ost2024position.
- 11:30 : 29,5 % sans citation.
- 01:19 et suivantes : l'âge d'entrée des CR change de champ en 2015 (CR2 de 5 EPST, puis tous les CR).
- 10:53 et 07:109 : 2,25 SMIC (brut début de grille) contre 1,53 SMIC (primes comprises) ; les bases diffèrent.
- 11:20 : les coûts sont exprimés en USD 2023.

**Figures**

- 09:29, légende fig-parts-publications : mentionne la Russie, absente du graphique.
- 07:43, légende fig-dird-pays : l'Inde s'arrête aussi en 2020.
- 05:76, légende fig-nobel : le dernier point est tracé en 2025 pour la décennie 2021–2026.
- fig-croissance-publications.tex : le commentaire d'en-tête dit 1665–2025 ; le graphique va jusqu'en 2024.

### Vérifié sans problème

- CIR/CNRS : 7 800 / 3 032,5 = 2,57, donc « 2,6 fois ».
- Médailles Fields : 68, avec 29,5 / 14 / 9,5.
- Croissance des publications : 4,3 %/an et 16,4 ans de doublement (régression log-linéaire 1900–2018) ; temps de doublement de Bornmann et al.
- Bloom et al. : β ≈ 0,19.
- Russie : −47 %.
- CERN 2024 : 21,1 / 15,1 / 13,4 % d'un total de 1 222 MCHF.
- Toutes les clés citées existent dans references.bib.

## 2. Points `\nonverifie`

### Levés (source confirmée)

**Section 01**

- 01:62 (NACE) → `eurostat2008nace`, p. 81 et 268.
- 01:62 (SCN 2008) → `ec2009sna`, § 10.103–10.105, 6.207 et A3.45–A3.48.

**Section 03**

- 03:35 → `academie2021statuts`, p. 101–102 : 10 honoraires, 20 pensionnaires, 20 associés et 20 élèves.
  - Le règlement est daté du 26 janvier 1699 dans le texte (20 janvier dans les repères historiques).
- 03:49 → `mnhn2026dates` (édit de 1635), `obspm2026terrain` (1667), `enpc2026history` (14 février 1747), `minesparis2026history` (19 mars 1783).
- 03:51 → `beyler2006academies` : notice de référence qui cite McClellan. La page du livre reste à vérifier.

**Section 04**

- 04:8 → `academie2021statuts`, `mnhn2026dates` (10 juin 1793, douze chaires), `polytechnique2026history`, `ulm2026textes`, `cnam2026histoire`.
  - Corriger 1845 (voir ci-dessus).
  - « 22 août 1795 » est la date de la Constitution qui prévoit l'Institut ; la loi qui l'organise date du 25 octobre 1795.
- 04:15 → `fondationnapoleon2026universite` (décret du 17 mars 1808).
- 04:29 → `france1896universites` (loi du 10 juillet 1896).
- 04:42 (EPHE) → `ephe2026history` (décret du 31 juillet 1868).
- 04:42 (Pasteur) → `pasteur2017construction` (décret du 4 juin 1887, souscription internationale).

**Section 05**

- 05:32 (laboratoires industriels) → `hagley2026experimental` (1903) et `britannica2026bell` (1907/1925).
  - Le laboratoire GE (1900) n'est confirmé que par une source tertiaire.
- 05:32 (Du Pont, Carothers) → `acs2000carothers` : programme de 1927, arrivée de Carothers en 1928, néoprène 1930–1932, nylon 1935–1939. Le livre de Hounshell reste non consulté.
- 05:57 → `mpg2026kws` (11 janvier 1911).
- 05:63 (deux occurrences) → `france1896universites` et `ephe2026history`.
- 05:64 → `pasteur2017construction`.
- 05:65 (Caisse de 1930) → `guthleben2019savants`. C'est une source secondaire institutionnelle (historien du CNRS).
- 05:66 → `guthleben2019savants` : Irène Joliot-Curie, puis Jean Perrin dès septembre 1936.

**Section 06**

- 06:55 → clé existante `bse1977sssr` : Grande Encyclopédie soviétique, 3e éd., t. 24(II). Elle est déjà citée en 06:49 et donne 0,3 / 6,9 / 11,2 / 17,4 Md de roubles. Préciser « budget de l'État et autres sources ».
- 06:69 → `france1945cea`, `france1946inra`, `france1958dgrst`, `france1961cnes`, `france1964inserm`, `france1967iria` (loi du 3 janvier 1967).
- 06:95 → `cern2026history`. La Convention est signée en 1953 et entre en vigueur le 29 septembre 1954.

**Section 07**

- 07:59 → `france2006anr` (GIP en 2005, établissement public en 2007), `france2006aeres`, `france2007lru`, `france2010pia`, `france2013hceres` et `hceres2014creation` (17 novembre 2014).

**Section 08**

- 08:27 → `eca2025jointundertakings`. Les chiffres sont confirmés, mais pas leur périmètre : reformuler (voir ci-dessus).

**Section 11**

- 11:24 → clé existante `ahmed2023industry`. Le texte de l'article a été lu (Science 379, p. 884–886). C'est Alphabet, et non Google, qui dépense 1,5 Md$ pour DeepMind en 2019.

### Contredits

- 05:15 (Forman) : environ 1 100 physiciens (`wroblewski2000physics`).
- 07:21 : la fourchette est fausse (voir l'erreur ci-dessus).
  - Les ruptures de série sont réelles : drapeaux B en 1983, 1984, 1986, 1992, 1997, 2001, 2006 et 2016 ; drapeau D de 2006 à 2015.
  - La chute de 21,8 % (2009) à 6,8 % (2011) tombe dans la période D.
  - Garder `\nonverifie` sur la cause, que l'OCDE ne documente pas.

### À garder

- **Section 01**
  - 01:58 : phrase de méthode.
- **Section 02**
  - 02:18 : phrase de méthode.
- **Section 04**
  - 04:40 et 09:8 (Yuasa) : article original non trouvé ; les dates varient selon les sources secondaires.
  - 04:56 (Wikidata et GND) : seuls les imports d'identifiants GND par bot sont documentés (MsynBot 12, 2023), pas un biais par pays. Adoucir la phrase.
- **Section 05**
  - 05:13 (Humboldt, Privatdozent) : non recherché.
  - 05:26 (colorants) : Murmann donnerait « 85 % dès 1900 », 75 % selon Thissen et jusqu'à 90 % en comptant les usines à l'étranger. Ces chiffres ne viennent que d'extraits de recherche ; la page n'est pas vérifiée. Formulation suggérée : « environ 85 % (estimations de 75 à 90 %) ».
  - 05:65 (« décret-loi du 30 octobre 1935 », fusion avec la Caisse des recherches scientifiques) : seule l'année est confirmée.
  - 05:67 (fusion avec le CNRSA, créé en 1938) : non confirmée par le dépliant CNRS. Mission complète : « … les recherches en science pure ou appliquée ».
- **Section 07**
  - 07:21 : cause des ruptures (voir ci-dessus).
- **Section 10**
  - 10:101 (réponse de Park et al.) : seul le communiqué INSEAD a été lu. La référence Nature 656, E14–E21, est vérifiée sur Crossref.
- **Annexe A**
  - A:42 : phrase de méthode.

## 3. DOI

Les 96 DOI de references.bib ont été testés, dont 75 sur des références citées : Crossref d'abord, puis DataCite ou doi.org pour les autres.

- **Résolution :** tous résolvent, et aucun ne pointe vers un autre titre. Les écarts de titre viennent seulement des sous-titres.
- **Hors Crossref, mais valides :**
  - priem2022openalex (arXiv, DataCite) ;
  - sies2026dird (Zenodo, titre complet « … en 2024 et premières estimations 2025 ») ;
  - nindl2024scoreboard (Office des publications de l'UE).
- **DOI d'une réédition ou numérisation**, avec une année Crossref différente de l'édition citée :
  - hahn1971anatomy → 2023 (JSTOR) ;
  - bourdieu1975specificite → 2002 (Érudit) ;
  - gibbons1994new → 2010 (SAGE) ;
  - mokyr2002gifts → 2011 ;
  - godin2005measurement → 2004 ;
  - azoulay2019public → 2018 en ligne.

  À garder si l'on accepte un DOI de version électronique.
- **Titre :** forman1975physics s'intitule « … Academic Establishments » (pluriel) ; la bib est correcte.

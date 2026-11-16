# Thème E : économie de la science (théorie, faits empiriques) et historiographie

Notes de recherche pour l'article « De l'Académie au laboratoire mondial : économie et société des sciences, de la Renaissance à aujourd'hui ».
Consultation des sources : 2026-11-11. Références : `notes/E.bib`. Données : `data/E_reperes_chiffres.csv`.

Conventions :
- **[lu]** : chiffre ou phrase lu dans la source primaire (texte intégral, PDF, résumé de l'article sur Crossref, OpenAlex ou Europe PMC).
- **[résumé]** : tiré du résumé officiel de l'article.
- **[secondaire]** : rapporté par une source secondaire concordante (presse, encyclopédie, recension).
- **[calcul]** : calcul de notre part à partir de chiffres [lu].
- **[connu]** : contenu standard de la littérature, sans chiffre, non relu ici mot à mot.
- **NON VÉRIFIÉ** : à contrôler avant usage.

Tous les DOI de `E.bib` ont été vérifiés via l'API Crossref le 2026-11-11, sauf mention contraire dans le champ `annotation`.

**Rappel de méthode (science académique ≠ R&D totale).** Presque toute la théorie économique ci-dessous (Romer, Jones, Bloom et al.) porte sur la **R&D totale** ou même sur l'« effort de recherche effectif » de toute l'économie, qui est dominé par la R&D des entreprises (au sens du Manuel de Frascati). En revanche, la sociologie (Merton, Bourdieu), les tournois (Stephan) et les métriques (facteur d'impact, Shanghai) portent sur la **science académique**. Il ne faut pas transposer sans le dire, par exemple, le « facteur 18 » de Moore (R&D des entreprises de semi-conducteurs) à la recherche universitaire.

---

## 0. Fichiers produits

| Fichier | Contenu | Source principale |
|---|---|---|
| `notes/E-economie-historiographie.md` | Ce fichier : faits F1-F32, 4 encadrés formalisés, désaccords, points fragiles | — |
| `notes/E.bib` | 98 entrées biblatex, annotées en français | Crossref, OpenAlex, Europe PMC |
| `data/E_reperes_chiffres.csv` | Repères chiffrés en format long : idées de plus en plus difficiles à trouver, disruption, édition (Larivière, RELX, APC), IA et science, académies avant 1800, Shanghai | Bloom et al. 2020 ; Park et al. 2023 ; Larivière et al. 2015 ; RELX 2025 ; Butler et al. 2023 ; Hao et al. 2026 ; Lequeux 2015 |

Fichiers téléchargés (non versionnés) dans le dossier scratchpad `E/` : `bloom.pdf` (version auteur, site de C. Jones), `park.pdf` (arXiv 2106.11184), `relx-2025-annual-report.pdf`, `delacroix.pdf` (de la Croix et Zanardello 2023).

---

## 1. Théorie économique de la science

**F1. La connaissance est un bien public, donc le marché en produit trop peu (Nelson 1959, Arrow 1962).**
- Nelson (1959) : la recherche fondamentale a des retombées imprévisibles et larges ; une firme n'en capte qu'une partie, d'où un écart entre rendement social et rendement privé, et un sous-investissement. Les firmes très diversifiées (Bell Labs, DuPont) en captent davantage [connu].
- Arrow (1962) : trois raisons à l'« échec du marché » pour l'invention : indivisibilité, inappropriabilité (l'information est non rivale et difficile à exclure), incertitude. Il y a aussi un paradoxe de l'information : l'acheteur ne connaît la valeur de l'information qu'une fois qu'il l'a, et alors il n'a plus besoin de l'acheter [connu]. Conclusion d'Arrow : la recherche fondamentale doit être financée par l'État ou par des fondations [connu].
- C'est la justification économique standard du financement public de la science académique. Voir l'encadré A.

**F2. La « nouvelle économie de la science » : la règle de priorité transforme un bien public en bien privé de réputation (Dasgupta et David 1994 ; Merton 1957).**
- Merton (1957) avait montré l'importance des querelles de priorité : la récompense en science est la **reconnaissance** d'avoir été le premier [connu].
- Dasgupta et David (1994) opposent deux régimes : la « Science » (République de la science, divulgation rapide, récompense par la priorité et la réputation) et la « Technologie » (secret ou brevet, rente marchande). La règle de priorité (« le gagnant prend tout ») incite à publier vite, ce qui rend le savoir public ; le prix à payer est une course qui duplique les efforts et un risque de sous-diversification [connu ; résumé non disponible sur Crossref].
- Polanyi (1962), *The Republic of Science*, est le précurseur de l'idée d'un ordre spontané auto-coordonné par les pairs [connu].
- Voir l'encadré C (course à la priorité).

**F3. Science ouverte : une origine institutionnelle et non technique (David 2008).**
- David (2008) explique la naissance de la « science ouverte » à la fin du XVIe et au XVIIe siècle par l'économie du **mécénat**. Les princes rivaux de l'Europe fragmentée se disputaient les savants pour leur prestige. Comme ils ne pouvaient pas juger eux-mêmes la qualité des savants, la réputation auprès des pairs, acquise en publiant, est devenue le signal décisif. David parle de « common agency contracting in substitutes » : plusieurs principaux mal informés se disputent les services de plusieurs agents [résumé].
- David oppose cette rupture à une ancienne éthique du secret dans la recherche des « secrets de la Nature ». Selon lui, l'ouverture **n'est pas** dictée par les besoins matériels des nouvelles techniques expérimentales [résumé].
- Ce texte fait le lien entre le thème E et la section Renaissance de l'article : Biagioli (1993) sur Galilée en est l'étude de cas.

**F4. Croissance endogène : les idées sont non rivales, d'où des rendements croissants (Romer 1990).**
- Romer (1990) : les idées sont non rivales ; la production d'idées dépend du capital humain consacré à la recherche et du stock d'idées existant. Le taux de croissance est proportionnel au nombre de chercheurs (« effet d'échelle ») [connu]. Voir l'encadré B.

**F5. L'effet d'échelle est démenti par les séries temporelles (Jones 1995).**
- Jones (1995) : dans les pays industrialisés, le nombre de chercheurs a fortement augmenté sans que la croissance s'accélère, ce qui contredit la prédiction de Romer. Dans le modèle « semi-endogène » qui en découle, la croissance de long terme dépend du taux de croissance de la population, généralement considéré comme exogène [résumé].

**F6. Les idées deviennent plus difficiles à trouver (Bloom, Jones, Van Reenen et Webb 2020).** [lu, PDF auteur]
- Cadre : croissance = (nombre effectif de chercheurs) × (productivité de la recherche).
- **Loi de Moore** : la densité des puces double environ tous les deux ans, soit une croissance de 35 % par an. Le nombre de chercheurs nécessaire pour maintenir ce rythme est « plus de 18 fois » celui du début des années 1970. La productivité de la recherche a donc baissé d'un facteur 18, soit −6,8 % par an (l'introduction arrondit à 7 %).
- **Économie américaine dans son ensemble** : depuis les années 1930, l'effort de recherche a été multiplié par 23 (+4,3 % par an) et la productivité de la recherche divisée par 41 (−5,1 % par an).
- Rendements des semences agricoles : environ −5 % par an. Mortalité par cancer et maladies cardiaques : déclin du même ordre. Données de firmes : −10 % par an (Compustat), −8 % par an (Census).
- Paramètre β (difficulté croissante, β = 1 − φ dans nos notations) : environ 0,2 pour les semi-conducteurs (7/35) et « plus de 3 » pour la PTF de toute l'économie [lu, section VI].
- Le « nombre effectif de chercheurs » est la dépense de R&D divisée par le salaire des travailleurs très qualifiés. **Champ : R&D totale, surtout privée, et non la science académique.**

**F7. Le « fardeau de la connaissance » et la montée des équipes (Jones 2009 ; Wuchty, Jones et Uzzi 2007).**
- Jones (2009) : chaque génération doit apprendre davantage. L'âge de la première invention, la spécialisation et le travail en équipe augmentent. Cela expliquerait pourquoi la croissance de la productivité ne s'est pas accélérée au XXe siècle malgré une énorme expansion de l'effort de recherche [résumé].
- Wuchty, Jones et Uzzi (2007), sur 19,9 millions d'articles en 5 décennies et 2,1 millions de brevets : les équipes dominent de plus en plus et produisent les travaux les plus cités, y compris les travaux exceptionnels [résumé].

**F8. Les articles et les brevets deviennent moins « disruptifs » (Park, Leahey et Funk 2023).** [résumé + lu, préprint arXiv]
- 45 millions d'articles et 3,9 millions de brevets, indice CD (de −1 à +1).
- Baisse de l'indice CD5 moyen de 1945 à 2010 pour les articles : de 91,9 % (sciences sociales : de 0,52 à 0,04) à 100 % (sciences physiques : de 0,36 à 0). Pour les brevets de 1980 à 2010 : de 78,7 % (informatique et communications : de 0,30 à 0,06) à 91,5 % [lu, préprint ; les chiffres de la version publiée dans *Nature* peuvent légèrement différer : à recouper].
- Interprétation des auteurs : un rétrécissement de l'usage des connaissances antérieures, qui ne s'expliquerait ni par la qualité, ni par les pratiques de citation, ni par les champs [résumé].
- **Critiques** : voir la section 6, désaccord D2.

**F9. Mode de financement et créativité : HHMI contre NIH (Azoulay, Graff Zivin et Manso 2011).** [résumé]
- Le HHMI tolère l'échec précoce, récompense le succès à long terme et laisse une grande liberté ; les bourses R01 des NIH ont des cycles courts, des livrables prédéfinis et un renouvellement qui pardonne peu l'échec.
- Par pondération sur score de propension et doubles différences : les chercheurs HHMI produisent des articles à fort impact à un taux « beaucoup plus élevé » que des témoins comparables financés par les NIH, et ils explorent de nouvelles pistes.
- Les chiffres précis (par exemple la hausse en % des articles du top 1 %) ne figurent pas dans le résumé : **NON VÉRIFIÉ**.

**F10. La science publique alimente l'innovation privée (Azoulay, Graff Zivin, Li et Sampat 2019).** [résumé]
- 10 millions de dollars de financement NIH supplémentaires dans un domaine entraînent une hausse nette de **2,3 brevets** privés (pharmacie, biotechnologies). L'identification repose sur les rigidités des règles d'évaluation par les pairs des NIH.

**F11. L'élasticité de la science est faible : réorienter un chercheur coûte cher (Myers 2020).** [résumé]
- Données NIH sur les appels ciblés : faire changer un chercheur de sujet, même un peu, demande beaucoup de financement. Les « coûts de changement » sont élevés. Mais les chercheurs plus productifs qui répondent aux appels ciblés peuvent compenser ce surcoût.
- La valeur numérique de l'élasticité n'est pas dans le résumé : **NON VÉRIFIÉ**. Ne pas citer de chiffre sans relire le texte.

**F12. La science avance « un enterrement à la fois » (Azoulay, Fons-Rosen et Graff Zivin 2019).** [résumé]
- Après la mort prématurée d'un chercheur vedette des sciences de la vie, ses collaborateurs publient moins dans le domaine, mais les chercheurs extérieurs publient nettement plus. Ces nouveaux venus s'appuient sur d'autres corpus et leurs articles sont plus souvent très cités. C'est un test empirique de l'idée de Planck et de l'effet Matthieu.

**F13. Distribution très inégale de la productivité (Lotka 1926 ; Price 1963, 1976) et effet Matthieu (Merton 1968).**
- Loi de Lotka : le nombre d'auteurs qui publient $k$ articles est proportionnel à $1/k^2$. Si on normalise la distribution, la part des auteurs qui n'ont publié qu'un seul article vaut $6/\pi^2 \approx 61\%$ [calcul ; Lotka donne « environ 60 % » selon les sources secondaires, valeur **NON VÉRIFIÉE** dans le texte de 1926].
- Merton (1968) : les savants déjà reconnus reçoivent un crédit disproportionné, aussi bien dans les collaborations que dans les découvertes multiples. À l'échelle macrosociale, la même logique concentre les ressources et les talents [résumé].
- Price (1976) formalise l'« avantage cumulatif ». C'est l'ancêtre de l'attachement préférentiel de Barabási et Albert (1999), un lien direct pour un lecteur ML (graphes, lois de puissance). Voir l'encadré D.
- Price (1963), *Little Science, Big Science* : croissance exponentielle de la science (doublement tous les 10 à 15 ans selon l'indicateur) et formule « 80 à 90 % de tous les scientifiques qui ont jamais vécu sont vivants aujourd'hui » [connu ; page et formulation exactes **NON VÉRIFIÉES**].

**F14. Tournois et marché des postdocs (Stephan 1996, 2012 ; Freeman et al. 2001 ; Lazear et Rosen 1981).**
- Stephan (1996, *JEL* 34(3), p. 1199-1235) est la première grande synthèse de l'économie de la science : priorité, récompenses non pécuniaires, cycle de vie de la productivité, financement [secondaire, bibliographie confirmée sur RePEc].
- Stephan (2012) : la science coûte de plus en plus cher (équipement, souris, postdocs). Les universités américaines y réagissent par des « structures de financement » qui reposent sur une main-d'œuvre temporaire (doctorants, postdocs) payée sur des contrats de recherche. Le marché ressemble à un **tournoi** : peu de postes permanents, beaucoup de candidats [connu ; les chiffres de postdocs sont **NON VÉRIFIÉS** ici, à prendre dans NSF SED/SDR, voir le thème qui traite des carrières].
- Freeman et al. (2001, *Science*) décrivent explicitement les carrières en biosciences comme un tournoi : gros prix pour les gagnants, file d'attente de plus en plus longue, faible rémunération des perdants [connu].
- Voir l'encadré C.

**F15. Baumol appliqué à la recherche.** [connu, à formuler prudemment]
- La recherche est intensive en travail très qualifié. Si les salaires des chercheurs suivent la productivité générale de l'économie, le coût réel d'une heure de recherche augmente. C'est la « maladie des coûts » de Baumol (1967).
- On en trouve la trace chez Bloom et al. (2020), qui déflatent la R&D par le salaire des travailleurs très qualifiés et non par un indice des prix. Avec ce choix, une partie de la hausse des dépenses de R&D n'est pas une hausse de l'effort réel [lu, définition du nombre effectif de chercheurs].
- Il n'existe pas, à notre connaissance, de texte canonique « Baumol et la science » : présenter l'argument comme une analogie [**NON VÉRIFIÉ** ; ne pas attribuer de chiffre à Baumol sur la recherche].

**F16. La R&D publique de guerre a eu des effets durables (Gross et Sampat 2023).** [résumé]
- L'OSRD (Vannevar Bush) a financé pendant la Seconde Guerre mondiale l'un des plus gros investissements publics de R&D appliquée de l'histoire américaine. Il a créé des grappes technologiques (entrepreneuriat, emploi) qui persistent au moins jusqu'aux années 1970.
- Iaria, Schwarz et Waldinger (2018) : l'effondrement de la science internationale après 1914 (boycott des savants des puissances centrales) a réduit la production scientifique, par perte d'accès à la frontière [connu ; titre et DOI vérifiés]. Waldinger (2010) : l'expulsion des professeurs juifs par les nazis a dégradé les résultats des doctorants restés en Allemagne. Moser, Voena et Waldinger (2014) : les émigrés ont stimulé l'invention aux États-Unis.

---

## 2. Encadrés formalisés (« Ce que disent les modèles »)

### Encadré A — Bien public et sous-investissement (Nelson 1959, Arrow 1962)
Un projet coûte $c$ et rapporte à la société $V$. L'entreprise qui le finance n'en capte que la fraction $\alpha V$, avec $0<\alpha<1$ (fuites, imitation, non-rivalité). Elle investit si $\alpha V > c$, alors que la société voudrait investir dès que $V > c$. Les projets tels que
$$\alpha V < c < V$$
ne sont pas financés. Plus la recherche est fondamentale, plus $\alpha$ est faible (Nelson), donc plus la zone de sous-investissement est large. Solutions : l'État finance (science académique), la propriété intellectuelle augmente $\alpha$ (brevets, Bayh-Dole), ou la société remplace la rente par un autre paiement, la réputation (encadré C).
*Lecture ML* : $\alpha$ est la part « internalisée » d'une externalité positive, comme un modèle open source dont l'éditeur ne capte qu'une partie de la valeur.

### Encadré B — Fonction de production d'idées (Romer 1990, Jones 1995, Bloom et al. 2020)
$$\dot A_t = \delta\, S_t^{\lambda} A_t^{\phi}$$
avec $A$ le stock d'idées, $S$ le nombre de chercheurs, $\lambda\in(0,1]$ (duplication, les chercheurs se marchent sur les pieds) et $\phi$ (effet du stock : $\phi>0$, on se tient « sur les épaules de géants » ; $\phi<0$, la pêche aux idées s'épuise). Le taux de croissance vaut
$$g_A \equiv \frac{\dot A}{A} = \delta\, S^{\lambda} A^{\phi-1}.$$
- **Romer** : $\lambda=1,\ \phi=1 \Rightarrow g_A=\delta S$. Plus de chercheurs donne une croissance plus forte (effet d'échelle).
- **Jones** : $\phi<1$. Pour que $g_A$ soit constant, il faut que $S$ croisse au taux $n$, et alors $g_A^* = \lambda n/(1-\phi)$. Une croissance constante exige un effort de recherche **croissant**.
- **Bloom et al.** définissent la productivité de la recherche $\theta_t \equiv g_{A,t}/S_t$. Avec $\lambda=1$ : $\theta_t=\delta A_t^{-\beta}$, où $\beta=1-\phi$. Pour la loi de Moore, $g_A\approx 35\%$ par an est constant et $S$ a été multiplié par 18, donc $\theta$ a été divisé par 18, soit −6,8 % par an. Comme $\dot\theta/\theta = -\beta g_A$, on obtient $\beta \approx 0{,}07/0{,}35 = 0{,}2$ pour les puces.
*Lecture ML* : ressemble à une loi d'échelle (*scaling law*) inversée : pour garder le même gain par période, il faut une quantité exponentiellement croissante de calcul ou de chercheurs.

### Encadré C — Tournoi (Lazear et Rosen 1981) et règle de priorité (Loury 1979 ; Dasgupta et David 1994)
**Tournoi.** Deux candidats choisissent un effort $e_i$, de coût $C(e_i)$ convexe. La production observée vaut $q_i=e_i+\varepsilon_i$. Le meilleur obtient $W_1$ (poste permanent), l'autre $W_2$ (sortie de la recherche, ou postdoc suivant), avec $W_1>W_2$. Si $g$ est la densité de $\varepsilon_j-\varepsilon_i$, l'équilibre symétrique vérifie
$$(W_1-W_2)\, g(0) = C'(e^*).$$
L'effort dépend de l'**écart** des prix et non de leur niveau. Plus le résultat est bruité ($g(0)$ faible), plus il faut d'écart pour obtenir le même effort. Cela donne une lecture des carrières académiques (Freeman et al. 2001 ; Stephan 2012) : peu de postes très valorisés, beaucoup de postdocs mal payés. Le dispositif est efficace pour inciter à l'effort, mais coûteux pour les perdants et sensible au bruit des métriques.

**Course à la priorité (course de Poisson).** $N$ laboratoires ; le laboratoire $i$ dépense $x_i$ et découvre selon un processus de Poisson d'intensité $h(x_i)$. Seul le **premier** reçoit la récompense $R$ (reconnaissance, prix, citations). Avec un taux d'actualisation $r$ :
$$\Pi_i = \frac{h(x_i)\,R}{r+\sum_j h(x_j)} - x_i .$$
À l'équilibre, chacun ignore la perte qu'il inflige aux autres en avançant la date de découverte : il y a **surinvestissement et duplication** par rapport à l'optimum social (Loury 1979 ; Lee et Wilde 1980). En contrepartie, comme la priorité revient à qui publie le premier, chacun divulgue au plus vite (Dasgupta et David 1994). C'est un mécanisme décentralisé qui rend le savoir public sans que personne ne le paie au prix de marché.

### Encadré D — Avantage cumulatif et effet Matthieu (Price 1976 ; Barabási et Albert 1999)
Un nouvel article cite un article existant $i$ avec une probabilité proportionnelle au nombre de citations que $i$ a déjà reçues : $\Pr(i)\propto k_i+k_0$. La distribution des citations suit alors une loi de puissance $P(k)\propto k^{-\gamma}$ (avec $\gamma=3$ dans le modèle de Barabási et Albert). Lotka (1926) observait déjà, pour la productivité des auteurs, $n(k)\propto k^{-2}$, d'où une part de $6/\pi^2\approx 61\%$ d'auteurs à un seul article. Cela permet de distinguer l'inégalité qui reflète le talent de celle qu'engendre le processus lui-même (Merton 1968).

---

## 3. Sociologie et organisation de la science

**F17. Les normes de Merton (1942) et le « CUDOS ».** [connu]
- Merton (1942) définit l'« ethos » de la science par quatre normes : universalisme, communisme (au sens de propriété commune des résultats), désintéressement et scepticisme organisé.
- L'acronyme **CUDOS** (avec « Originalité » ajouté) n'est pas de Merton : on l'attribue généralement à Ziman, qui l'oppose dans *Real Science* (2000) au « PLACE » de la science « post-académique » (Proprietary, Local, Authoritarian, Commissioned, Expert). L'attribution précise de l'acronyme et sa date sont **NON VÉRIFIÉES**.
- Texte de 1942 : « A note on science and democracy », *Journal of Legal and Political Sociology* 1, p. 115-126 ; repris sous le titre « The normative structure of science » dans Merton (1973).

**F18. Merton (1938) sur l'Angleterre du XVIIe siècle : puritanisme et besoins économiques et militaires.** [connu]
- C'est sa thèse de doctorat, publiée dans *Osiris* 4, p. 360-632. Deux arguments : (1) l'éthique puritaine valorise l'étude de la nature comme glorification de Dieu et comme utilité ; (2) une part notable des problèmes étudiés par la Royal Society vient de la navigation, des mines et de l'artillerie. Pour le second point, Merton s'inspire en partie de Hessen (1931). Cette « thèse de Merton » est très débattue.

**F19. Le champ scientifique selon Bourdieu (1975, 2001).** [connu]
- La science est un champ de luttes pour le monopole de l'autorité scientifique. Le **capital scientifique** est un capital symbolique de reconnaissance par les pairs (concurrents). L'intérêt pour la vérité est lui-même un intérêt social. Bourdieu (2001), *Science de la science et réflexivité*, en est la reprise tardive et critique la sociologie des sciences de Latour.
- Bourdieu complète Merton en introduisant le conflit et la domination ; il rejoint l'économie (Dasgupta et David) par la notion de crédit.

**F20. Latour et Woolgar (1979), *Laboratory Life*.** [connu]
- Ethnographie du laboratoire de Roger Guillemin au Salk Institute. On y trouve la construction sociale des « faits » et le **cycle de crédibilité** : crédit, argent, équipement, données, articles, crédit. C'est une métaphore économique explicite (le chercheur comme investisseur), proche de la notion de capital chez Bourdieu.

**F21. Mode 2, triple hélice et quadrant de Pasteur : trois grilles des années 1990.**
- Gibbons et al. (1994) opposent le **Mode 1** (disciplinaire, académique, contrôlé par les pairs) au **Mode 2** (contexte d'application, transdisciplinaire, hétérogène, socialement responsable) [connu].
- Etzkowitz et Leydesdorff (1995, 2000) proposent la **triple hélice** université-industrie-État, avec des rôles qui se chevauchent (universités entrepreneuriales) [connu].
- Stokes (1997) croise deux axes, recherche de compréhension et considération d'usage : Bohr (fondamental pur), **Pasteur** (fondamental inspiré par l'usage), Edison (appliqué pur). Il rejette la dichotomie unidimensionnelle fondamental-appliqué [connu].
- Critique : Shinn (2002), « prepackaged thinking ». Ces grilles sont des slogans normatifs aux preuves empiriques minces, et la nouveauté du Mode 2 est exagérée : la science a toujours été liée à l'industrie, comme le montre la chimie allemande du XIXe siècle [connu].

**F22. Le « modèle linéaire » est une construction a posteriori (Godin 2006) ; les statistiques de la science aussi (Godin 2005).**
- Le rapport de Vannevar Bush (1945), *Science, the Endless Frontier*, plaide pour le financement fédéral de la recherche fondamentale, « capital scientifique » de la nation. Il aboutit à la création de la NSF (1950) [connu].
- Godin (2006) : le modèle linéaire (recherche fondamentale, puis recherche appliquée, puis développement et production) n'est pas formulé tel quel chez Bush. Il a été construit progressivement par des industriels, des consultants et des économistes, puis consolidé par les **statistiques** de R&D, qui classent les dépenses dans ces trois catégories [connu].
- Godin (2005) retrace l'histoire de la mesure : le premier **Manuel de Frascati** de l'OCDE date de 1963 (réunion de juin 1963 à Frascati) [connu ; date exacte de la réunion **NON VÉRIFIÉE** ici, la 7e édition de 2015 a été vérifiée, DOI 10.1787/9789264239012-en].
- C'est utile pour l'article : la distinction « science académique / R&D totale » est elle-même un produit de cette histoire statistique.

---

## 4. Marchandisation et métriques

**F23. Bayh-Dole (1980) : un facteur parmi d'autres (Mowery, Nelson, Sampat et Ziedonis 2001).** [secondaire, phrases du résumé reprises par la recherche web ; résumé non disponible via Crossref]
- « Bayh–Dole was only one of several important factors behind the rise of university patenting and licensing activity. »
- Étude de Stanford, de l'Université de Californie (actives en brevets avant 1980) et de Columbia (active seulement après) : la loi a eu peu d'effet sur le **contenu** de la recherche dans ces universités. La montée de la recherche biomédicale précède la loi.
- La biotechnologie et l'élargissement de la brevetabilité (*Diamond v. Chakrabarty*, 1980) comptent autant que la loi [connu].

**F24. Le capitalisme académique (Slaughter et Leslie 1997).** [connu]
- Étude de quatre pays (États-Unis, Royaume-Uni, Australie, Canada). Face à la baisse des financements de base, les universités et les enseignants-chercheurs adoptent des comportements de marché : contrats, brevets, *spin-offs*, frais d'inscription.

**F25. L'oligopole de l'édition scientifique (Larivière, Haustein et Mongeon 2015).** [lu, article PLOS ONE]
- 45 millions de documents du Web of Science, 1973-2013.
- En 2013, les cinq premiers éditeurs publient **53 %** des articles en sciences naturelles et médicales (Reed-Elsevier, Springer, Wiley-Blackwell, American Chemical Society, Taylor & Francis), contre un peu plus de 20 % en 1973. En sciences sociales et humaines, ils en publient plus de 51 % (Sage à la place de l'ACS), contre moins de 10 % entre 1973 et 1990.
- La concentration s'accélère au milieu des années 1990, avec le numérique et les « big deals ».
- **Marges** : la division STM de Reed-Elsevier n'est jamais descendue sous 30 % ; elle est passée de 30,6 % (2006) à 38,9 % (2013).

**F26. Elsevier aujourd'hui (RELX, rapport annuel 2025).** [lu, PDF du rapport annuel]
- Segment STM 2025 : chiffre d'affaires de **2 714 M£** (2 624 M£ en 2024 retraité), résultat opérationnel ajusté de **1 035 M£** (981 M£). Croissance sous-jacente de +5 % (CA) et +7 % (résultat).
- Marge opérationnelle ajustée du segment : **38,1 %** en 2025 et 37,4 % en 2024 [calcul ; RELX ne publie pas ce ratio par segment dans le passage lu]. Marge du groupe RELX : 34,8 % (33,9 % en 2024) [lu].
- Abonnements : 80 % du chiffre d'affaires, transactions : 20 %. 43 % du CA vient d'Amérique du Nord. Elsevier emploie 9 700 personnes. Recherche primaire académique et gouvernementale : environ 55 % du CA du segment [lu].
- Attention : la santé (« Healthcare solutions ») a été transférée du segment STM au segment Risk en 2025, et 2024 est retraité. Les séries de marges anciennes ne sont donc pas strictement comparables.

**F27. Les APC du libre accès profitent aussi à l'oligopole (Butler et al. 2023).** [résumé]
- De 2015 à 2018, les auteurs ont versé **1,06 milliard de dollars** de frais de publication (APC) aux cinq grands éditeurs (Elsevier, Sage, Springer Nature, Taylor & Francis, Wiley) : 612,5 M$ en *gold* et 448,3 M$ en hybride.
- Par éditeur : Springer Nature 589,7 M$, Elsevier 221,4 M$, Wiley 114,3 M$, Taylor & Francis 76,8 M$, Sage 31,6 M$. Elsevier et Wiley tirent l'essentiel de leurs APC de l'hybride.
- Les prix d'APC récents (par exemple pour *Nature*) sont **NON VÉRIFIÉS** ici.

**F28. Les métriques : facteur d'impact, indice h, classement de Shanghai.**
- Garfield (1955) propose l'index de citations. Le facteur d'impact des revues (JIF) vient de l'ISI : Garfield (2006) en retrace l'histoire [connu].
- Hirsch (2005) : un chercheur a un indice $h$ s'il a $h$ articles cités chacun au moins $h$ fois [connu ; définition du résumé].
- Wang, Veugelers et Stephan (2017) : les articles très nouveaux sont plus souvent dans la « queue » des citations à 3 ans, mais plus souvent très cités à 15 ans, et ils paraissent dans des revues de plus faible facteur d'impact. Les métriques de court terme pénalisent donc la nouveauté [connu ; chiffres **NON VÉRIFIÉS**].
- Classement de Shanghai (ARWU), créé en 2003 par l'université Jiao Tong de Shanghai (Liu et Cheng 2005). Il compte les prix Nobel et médailles Fields, les chercheurs très cités et les articles dans *Nature* et *Science*, ce qui avantage les grandes universités de recherche intensive.
- Effets en France : le classement a servi d'argument aux regroupements (PRES, IdEx à partir de 2010, Université Paris-Saclay). Musselin (2017), *La grande course des universités*, analyse cette mise en concurrence [connu]. L'Université Paris-Saclay est **13e** en 2025 et en 2026 (première université française) ; le ministère annonce 27 établissements français classés en 2026 [secondaire, MESR et presse].
- Hazelkorn (2015) analyse les effets mondiaux des classements sur les stratégies des universités [connu].

**F29. Réformer l'évaluation : DORA (2012-2013), le manifeste de Leiden (2015) et CoARA (2022).**
- DORA (*San Francisco Declaration on Research Assessment*) a été rédigée en décembre 2012 lors du congrès de l'ASCB et publiée en mai 2013. Recommandation centrale : ne pas utiliser les métriques de revue (JIF) pour évaluer les articles ou les chercheurs [connu]. Le nombre de signataires est incertain : une page parle d'un « cap des 25 000 signataires », non daté [**NON VÉRIFIÉ**].
- Manifeste de Leiden (Hicks et al. 2015) : dix principes pour l'usage des indicateurs [connu].
- CoARA (*Coalition for Advancing Research Assessment*) : accord européen finalisé en juillet 2022 ; 844 organisations signataires au 12 juin 2025 [secondaire, site coara.eu via la recherche web]. Les signataires français (CNRS, ANR, Hcéres…) sont **NON VÉRIFIÉS**.

---

## 5. Historiographie (avant 1800 et XIXe siècle)

**F30. Les académies : chiffres repères.**
- **Académie royale des sciences de Paris** : fondée en 1666 sous Colbert. Groupe informel de **35 membres au plus** entre 1666 et 1699 [lu, de la Croix et Zanardello 2023]. Le règlement de janvier 1699 (date au 20 ou au 26 janvier selon les sources) fixe **70 académiciens**, dont **20 pensionnaires** payés environ **2 400 livres** par an [lu, Lequeux 2015, qui l'estime à environ 13 000 € actuels]. Les autres catégories sont les honoraires, les associés et les élèves (plus tard adjoints), auxquelles s'ajoutent des associés étrangers [secondaire]. Le nombre exact de chaque catégorie (honoraires 10 ? associés 20 dont 8 étrangers ? élèves 20 ?) est **NON VÉRIFIÉ** : les sources consultées divergent ; voir Hahn (1971) ou le texte du règlement (statuts sur academie-sciences.fr).
- Pensions avant 1699 : Huygens recevait 6 000 livres par an, Cassini 9 000 livres ; Rømer, arrivé en 1672 avec 1 000 livres, est monté progressivement à 4 200 livres [lu, Lequeux 2015]. Les savants étrangers sont donc recrutés au prix fort, ce qui illustre le marché du mécénat décrit par David (2008).
- Réforme de 1785 : 8 classes au lieu de 6 (physique générale, histoire naturelle et minéralogie) [secondaire, Wikipédia] ; « nombre de pensionnaires porté à 26 » [secondaire, **NON VÉRIFIÉ**].
- Finances de l'Académie au XVIIIe siècle : Oki (2022) les reconstitue, mais les montants sont derrière un accès payant (**NON VÉRIFIÉ**). Oki présente l'Académie comme la « première institution ayant offert aux savants un statut rémunéré par une pension pour la recherche scientifique » [résumé].
- **Royal Society** (1660, chartes de 1662-1663) : aucune pension, financée par les cotisations des *Fellows*, avec des membres en majorité amateurs. Selon Hunter, sur **551 Fellows** élus jusqu'au 30 novembre 1700, plus de 350 étaient au mieux peu actifs [secondaire, note de bas de page citant Hunter 1994]. Effectif présent vers 1700 : « environ 100 » [secondaire peu fiable, **NON VÉRIFIÉ**]. Le contraste Paris (État payeur, petit nombre, professionnels) contre Londres (club de gentlemen) est classique (Ben-David 1971 ; McClellan 1985 ; Hahn 1971).
- **Nombre d'académies** : McClellan (1985) recense « plus de soixante » académies officielles existant en 1793, dont beaucoup d'académies provinciales françaises ou de petits États allemands et italiens [secondaire, Beyler, *Encyclopedia.com* ; à vérifier dans le livre, chap. 1 et appendice].

**F31. Les grandes thèses historiographiques.**
- **Ben-David (1971)** : le rôle de scientifique, comme métier reconnu, émerge en Angleterre au XVIIe siècle. Le centre de gravité de la science se déplace ensuite : Italie, Angleterre, France (vers 1800), Allemagne (XIXe siècle, grâce à la concurrence décentralisée entre universités), puis États-Unis (XXe siècle). La France décline au XIXe siècle à cause de la centralisation [connu].
- **Shapin (1996)** ouvre ainsi son livre : « There was no such thing as the Scientific Revolution, and this is a book about it. » [citation connue ; page **NON VÉRIFIÉE**]. Il remet en cause la notion de « révolution » unique ; la science moderne est faite de pratiques sociales (confiance, témoignage, gentlemen). Voir aussi Shapin et Schaffer (1985).
- **Biagioli (1993)** : Galilée est un courtisan. Les satellites de Jupiter, nommés « astres médicéens » en 1610, lui valent le poste de philosophe et mathématicien du grand-duc de Toscane. Le mécénat structure la légitimité de la philosophie naturelle [connu].
- **McClellan (1985)** : le XVIIIe siècle est l'« âge des académies ». C'est un système international hiérarchisé, avec la publication de mémoires, les prix et concours, la correspondance [connu].
- **Hahn (1971)** : anatomie institutionnelle de l'Académie de Paris, de 1666 à sa suppression en 1793 et jusqu'à l'Institut en 1803. On y voit le rôle d'expert de l'État (brevets d'invention, commissions) et le corporatisme qui la rend impopulaire pendant la Révolution [connu].
- **Mokyr (2002, 2005, 2016)** : les « Lumières industrielles » rapprochent la connaissance propositionnelle (épistémique) et la connaissance prescriptive (techniques). La **République des lettres** fonctionne comme un « marché des idées » transnational, avec réputation, ouverture et concurrence. La fragmentation politique de l'Europe permet aux savants dissidents de s'exiler, ce qui protège l'innovation [connu].
- Squicciarini et Voigtländer (2015) testent Mokyr sur la France : la densité de souscripteurs à l'*Encyclopédie* par ville prédit la croissance urbaine après le début de l'industrialisation, alors que l'alphabétisation moyenne ne la prédit pas [résumé]. C'est un résultat quantitatif rare pour le XVIIIe siècle français.

**F32. Après 1800 : professionnalisation, physique, Big Science.**
- Forman, Heilbron et Weart (1975), *Physics circa 1900* : recensement des physiciens universitaires (personnel, financement, publications) vers 1900. On en tire en général un ordre de grandeur de **1 200 à 1 500 physiciens universitaires** dans le monde, presque tous en Europe et en Amérique du Nord [secondaire, via Kragh 1999 cité dans un préprint arXiv ; à vérifier dans les tableaux du volume]. Les données par pays (Allemagne en tête des budgets) sont **NON VÉRIFIÉES**.
- Kevles (1978), *The Physicists* : histoire sociale de la physique américaine, du professionnalisme à la mobilisation de guerre et au complexe militaro-scientifique [connu].
- Galison et Hevly (dir., 1992), *Big Science* : les grands instruments et les laboratoires nationaux. Price (1963) avait popularisé l'opposition *Little Science / Big Science* [connu].
- Pestre (2003), *Science, argent et politique* : un « régime » de production des savoirs correspond à chaque période (État et guerre, puis néolibéralisme après les années 1980) ; c'est une lecture française critique du Mode 2. Pestre (1984) étudie les physiciens français de l'entre-deux-guerres [connu ; DOI du livre de 2003 vérifié].
- « Cassidy » : référence trop vague dans la consigne (David C. Cassidy, biographe de Heisenberg ?). Non traitée.

**F33. La question de Needham et le débat sur l'eurocentrisme.**
- Needham (1969, *The Grand Titration*) : pourquoi la science moderne est-elle née en Europe et non en Chine, pourtant en avance techniquement jusqu'au XVe siècle ? Il invoque la bureaucratie féodale et l'absence d'une classe marchande autonome [connu].
- Huff (1993 ; 2e éd. 2003) avance une explication **institutionnelle** : l'Europe médiévale a inventé des corporations autonomes (universités, droit canon) qui créent des espaces « neutres » d'enquête, ce que n'ont ni le monde islamique (droit des *waqf*, madrasas) ni la Chine [connu].
- Saliba (2007) répond : l'astronomie islamique est restée très productive après le XIIe siècle (école de Maragha, Ibn al-Shatir), et les modèles de Copernic en reprennent des outils mathématiques (couple de Tusi). Le récit du « déclin » est un artefact eurocentré [connu].
- Pour l'article, ce débat se présente comme un **désaccord** (D5) et non comme un fait établi.

---

## 6. Désaccords entre auteurs

**D1. Les idées deviennent-elles plus difficiles à trouver ?**
- *Oui* : Bloom et al. (2020), Jones (1995, 2009), avec le fardeau de la connaissance.
- *Nuances* : la mesure de la production (PTF, croissance mesurée) sous-estime peut-être les biens nouveaux, comme le numérique gratuit ; la déflation de la R&D par les salaires très qualifiés est discutable (lien avec Baumol, F15) ; la productivité des cas étudiés n'est pas forcément celle des nouvelles variétés. Bloom et al. répondent à ce dernier point avec l'agrégat (facteur 41). Les critiques nominatives sont à documenter (**NON VÉRIFIÉ** : nous n'avons pas relu de réponse publiée précise).

**D2. Le déclin de la disruption : réel ou artefact ?**
- *Park et al. (2023)* : déclin universel, robuste.
- *Petersen, Arroyave et Pammolli (2024, QSS)* : le déclin est un artefact de l'« inflation des citations » (listes de références plus longues, réseau plus dense), qui fait converger l'indice CD vers 0 [résumé].
- *Macher, Rutzer et Weder (2024, Research Policy)* : pour les brevets, **88 %** de la baisse de l'indice CD moyen entre 1980 et 2010 s'expliquent par la troncature des citations antérieures à 1976. Le nombre de brevets très disruptifs **augmente** depuis 1980, surtout depuis 2008 [résumé, Semantic Scholar].
- *Holst et al. (2026, Nature, Matters Arising)* : des artefacts de jeu de données, notamment les travaux sans aucune référence, expliquent **en partie** le déclin. Le titre est passé de « hidden drivers » (préprint de 2024) à « can partially drive ».
- *Réponse de Park, Leahey et Funk (2026, Nature)* : avec le jeu de données, la métrique et les exclusions des critiques, le déclin persiste et reste grand [secondaire, communiqué INSEAD].
- À présenter comme un débat ouvert et vivant. C'est aussi un bon exemple, pour un lecteur ML, de biais de mesure dans un indicateur calculé sur un graphe qui évolue dans le temps.

**D3. Bayh-Dole : succès ou mythe ?** Le récit politique (la loi a « libéré » l'innovation universitaire) s'oppose à Mowery et al. (2001), pour qui la loi n'est qu'un facteur parmi d'autres, au contenu de recherche peu affecté. Les tenants du « capitalisme académique » (Slaughter et Leslie) s'inquiètent, eux, de la marchandisation.

**D4. Modèle linéaire, Mode 2, triple hélice : description ou slogan ?** Godin (2006) et Shinn (2002) contre Gibbons et al. et Etzkowitz-Leydesdorff. Stokes (1997) se tient au milieu.

**D5. Pourquoi l'Europe ?** Needham, Huff (institutions européennes uniques) et Mokyr (fragmentation et marché des idées) contre Saliba (continuités islamiques). David (2008) et Mokyr (2016) convergent sur le rôle du mécénat concurrentiel.

**D6. Merton contre Bourdieu et Latour.** Pour Merton, des normes partagées régulent la science ; pour Bourdieu, un champ de luttes ; pour Latour et Woolgar, une construction des faits par un cycle de crédibilité. Les économistes (Dasgupta et David, Stephan) reprennent l'essentiel de Merton (priorité, réputation) avec un vocabulaire d'incitations.

**D7. L'IA et la productivité scientifique.**
- *Gains individuels* : Hao et al. (2026, *Nature*), sur 41,3 millions d'articles en sciences de la nature : les chercheurs qui utilisent l'IA publient **3,02 fois** plus d'articles, reçoivent **4,84 fois** plus de citations et deviennent chefs de projet **1,37 an** plus tôt [résumé].
- *Coût collectif* : la même étude montre que l'IA réduit le volume collectif de sujets étudiés de **4,63 %** et l'engagement des chercheurs entre eux de **22 %**. L'IA attire vers les domaines riches en données [résumé]. Ce sont des **corrélations** (identification de l'usage de l'IA par un modèle de langage, F1 = 0,875), pas un effet causal établi.
- *Étude retirée* : Toner-Rodgers (préprint arXiv, déc. 2024) annonçait, dans le laboratoire de R&D d'une grande entreprise américaine, 1 018 scientifiques, +44 % de matériaux découverts, +39 % de dépôts de brevets et +17 % d'innovations produits. Le 16 mai 2025, le MIT a déclaré n'avoir **aucune confiance** dans la provenance, la fiabilité ou la validité des données. Le préprint est marqué « Withdrawn by arXiv administrators due to concerns about the validity of the data and incomplete Institutional Review Board requirements » [lu, API arXiv]. **Ne pas utiliser ses chiffres comme résultats** : les citer seulement comme exemple d'emballement.
- *Repères symboliques* : prix Nobel de chimie 2024, une moitié à David Baker « for computational protein design », l'autre moitié à Demis Hassabis et John Jumper « for protein structure prediction » (AlphaFold2 a prédit la structure de « virtually all the 200 million proteins » connues et a été utilisé par « more than two million people from 190 countries ») [lu, communiqué Nobel]. Prix Nobel de physique 2024 à John Hopfield et Geoffrey Hinton « for foundational discoveries and inventions that enable machine learning with artificial neural networks » [lu]. Ces deux prix sont attribués pour des travaux de **R&D privée** (Google DeepMind) dans un cas et de recherche académique dans l'autre : bon exemple de la frontière floue entre les deux.

---

## 7. Points non vérifiés et fragiles

1. Composition exacte de l'Académie en 1699 (honoraires, associés, élèves, étrangers), montants des pensions au XVIIIe siècle, effectif de 1785 : relire Hahn (1971), Leridon (2004, *Population*) ou le règlement de 1699.
2. Effectifs de la Royal Society par année : le chiffre de 551 élus jusqu'en 1700 est de seconde main, celui d'« environ 100 vers 1700 » est peu fiable.
3. Le décompte de McClellan (« plus de 60 académies officielles en 1793 ») est de seconde main.
4. *Physics circa 1900* : 1 200 à 1 500 physiciens, de seconde main via Kragh.
5. Chiffres de Myers (2020) et d'Azoulay et al. (2011) au-delà du résumé : non relus.
6. Chiffres de Park et al. (2023) : tirés du préprint, à recouper avec la version publiée.
7. Marge STM de RELX 2025 : calculée (38,1 %), non publiée telle quelle dans le passage lu ; changement de périmètre en 2025.
8. DORA : nombre de signataires incertain. CoARA : 844 au 12 juin 2025, de seconde main.
9. Attribution de l'acronyme CUDOS (Ziman ? Storer ?) et date.
10. Citation de Price (1963) sur les « 80 à 90 % » des scientifiques vivants et citation d'ouverture de Shapin (1996) : formulation connue, page non relue.
11. Manuel de Frascati, 1re édition 1963 : la date de la réunion de Frascati (juin 1963) est à confirmer chez Godin (2005).
12. Baumol appliqué à la recherche : c'est notre analogie, ne pas la présenter comme une littérature établie.
13. Classement de Shanghai : rangs 2026 des autres établissements français (PSL 33e, Sorbonne 55e, Paris Cité 57e selon le CIDJ) à vérifier sur shanghairanking.com. Le rang de la France (10e ou 11e) diffère selon les sources.

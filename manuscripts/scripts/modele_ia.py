"""Un modèle simple du choc de l'IA, à deux secteurs (France).

Ce n'est pas une prévision : les paramètres sont des hypothèses, bornées
quand c'est possible par l'histoire (voir plan-modele-ia.md, « Un modèle simple »).

Secteurs
  écran : le travail devant un écran, exposé à l'IA (~47 % des emplois)
  main  : le reste (soin, bâtiment, commerce, production), non touché ici

Mécanismes, un par maillon de la grille
  production  : la productivité du secteur écran suit une courbe en S
  prix        : une part theta du gain baisse le prix, avec un retard ; le reste
                va aux marges (pendant le retard, tout va aux marges)
  emploi      : la demande se répartit entre secteurs avec l'élasticité eps
  revenu      : salaires, profits et allocations chômage
  dépense     : dépense = c_w x revenus des ménages + c_k x profits + dépense autonome
                (la dépense fixe l'emploi : c'est la boucle de la consommation)
  capital     : patrimoine / revenu = part des profits / r, avec r fixé à son
                niveau de 2025 (une hypothèse : la valeur suit les profits)
  fuite       : une part `fuite` des profits en plus (au-delà de la part de 2025)
                va à des propriétaires étrangers : elle n'est ni dépensée en
                France, ni redistribuable, ni comptée dans le patrimoine national
  énergie     : électricité de l'IA = kWh par heure de travail faite par l'IA
                (en baisse de `baisse` par an) x heures faites par l'IA ;
                capacité = électricité / (8 760 h x utilisation) ; capital
                physique = capacité x coût par GW ; coût annuel = capacité x coût
                total annuel par GW (amortissement des puces et du bâtiment, énergie)
  reconversion: chaque année, les emplois écran perdus sont absorbés par les
                départs à la retraite (non remplacés) et par au plus RECONV
                changements de secteur ; le reste attend au chômage

Unités : le salaire horaire nominal vaut 1 ; les prix de 2025 valent 1.

Lancer depuis manuscrit/ :  python3 -I scripts/modele_ia.py
"""
import csv
import math
import os

ICI = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ICI, "..", "data")

# ---- Point de départ : France, ordres de grandeur ---------------------------
ACTIFS = 31.8          # millions de personnes actives, 2025 (INSEE)
CHOMAGE0 = 0.077       # taux de chômage 2025 (INSEE)
PART_ECRAN0 = 0.47     # part des emplois exposés à l'IA : hypothèse haute (les études donnent de 5 à
                       # 60 %, Trésor-Éco n° 391, 2026 ; OIT 34 % pays riches ; FMI ~60 % économies avancées)
S_L0 = 0.65            # part des salaires dans la valeur ajoutée
BETA0 = 6.2            # patrimoine national / revenu national, 2025 (WID)
HEURES_AN = 1500       # heures travaillées par personne et par an (2025)
KWH_PAR_H = 0.1        # électricité par heure de travail faite par l'IA, en 2025, au compteur
                       # (refroidissement compris) ; fourchette 0,005-1 ; construction,
                       # voir modele-ia-sources-energie-capital.md
BAISSE_KWH = 0.10      # baisse annuelle de ces kWh, nette de l'alourdissement des tâches
                       # (hypothèse : l'AIE 2026 observe /10 par an par tâche, mais les tâches
                       # s'alourdissent ; on retient une baisse lente et durable)
UTILISATION = 0.5      # taux d'utilisation des centres de données (Epoch : 71 % pour un site IA ;
                       # RTE : ~20 % de la puissance raccordée en 2030)
PUE = 1.14             # électricité du site / électricité des serveurs (Epoch AI 2026)
USD_PAR_EUR = 1.13     # dollars pour un euro, BCE août-novembre 2026 (moyenne ~1,136)
# Epoch AI (2026) : 37,9 Md$ d'investissement et 8,5 Md$/an de coût total par GW de serveurs.
# Ramenés au GW de puissance du site (division par le PUE) et en euros.
EUR_PAR_GW = 37.9 / PUE / USD_PAR_EUR          # ~29 Md€ par GW de site, puces comprises
COUT_AN_PAR_GW = 8.5 / PUE / USD_PAR_EUR       # ~6,6 Md€ par GW de site et par an
SALAIRE_CHARGE = 44.0  # coût horaire du travail, France 2025, entreprises de 10 salariés ou plus (Eurostat lc_lci_lev : 44,3 €)
DEPARTS = 1 / 42       # part des travailleurs qui partent à la retraite chaque année (COR 2026 : 43 ans
                       # d'assurance pour le taux plein ; DREES : 718 000 départs en 2024, ~2,3 % des actifs)
RECONV = 0.25          # millions de personnes qui peuvent changer de secteur par an
                       # (record de l'exode rural, 0,8 point de l'emploi par an)


def scenario(nom, gain=3.0, milieu=2035, duree=20, eps=0.4, theta=0.5, retard=10,
             c_w=0.9, c_k=0.6, b=0.4, tau=0.0, eta=0.0, sans_ia=False,
             kwh=KWH_PAR_H, baisse=BAISSE_KWH, fuite=0.25, reconv=RECONV, kappa=0.0):
    """Simule 2025-2050 et renvoie une liste de lignes annuelles.

    Les valeurs par défaut sont celles du fil rouge du livre, le scénario « lent, captés ».

    gain   : gain de productivité maximal du secteur écran (x fois)
    milieu : année où la moitié de ce gain est atteinte
    duree  : années pour passer de 10 % à 90 % de la diffusion
    eps    : élasticité de substitution entre services écran et le reste
             (< 1 : la demande suit peu la baisse des prix)
    theta  : part du gain de productivité répercutée à terme sur les prix
             (1 : tout aux consommateurs ; 0 : tout aux marges)
    retard : années avant que le gain passe dans les prix (la pause d'Engels ;
             0 : immédiat)
    c_w    : part des revenus des ménages qui est dépensée
    c_k    : part des profits qui revient en dépense (consommation des
             propriétaires et investissement)
    b      : allocation chômage, en part du salaire
    tau    : part des profits supplémentaires (au-delà de la part de 2025)
             redistribuée aux ménages
    eta    : part des gains de productivité prise en baisse des heures
             (histoire de la France depuis 1950 : environ 0,2)
    fuite  : part des profits supplémentaires versée à des propriétaires étrangers
             (0 / 0,25 / 0,50 : jugement ; 83 % des dépenses de cloud et logiciels
             des entreprises vont à des fournisseurs américains, Asterès 2025)
    kwh    : électricité par heure de travail faite par l'IA en 2025
    baisse : baisse annuelle de ces kWh
    reconv : millions de personnes qui peuvent changer de secteur par an
    kappa  : réaction de la dépense autonome au chômage de l'année précédente :
             Z = Z0 (1 + kappa x (u - u0)) quand u > u0. Ce n'est pas une
             extension du modèle, mais un test de sa principale limite (un État
             qui laisse filer son déficit) ; 0 partout, sauf dans ce test.
    """
    v0 = 1 / S_L0                      # valeur ajoutée par heure en 2025 (salaire = 1)
    sig0 = PART_ECRAN0                 # part de la dépense pour le secteur écran en 2025

    # Dépense autonome Z (g_aut), calée pour retrouver le chômage de départ.
    emploi0 = ACTIFS * (1 - CHOMAGE0)
    d0 = emploi0 * v0
    g_aut = d0 * (1 - c_w * S_L0 - c_k * (1 - S_L0)) - c_w * b * (ACTIFS - emploi0)
    assert 0 <= theta <= 1 and 0 <= fuite <= 1 and c_w <= 1 and c_k <= 1, "paramètres hors bornes"
    assert g_aut > 0, "dépense autonome négative : c_w et c_k trop élevés"

    def prod_ecran(annee):
        """Productivité horaire du secteur écran (2025 = 1)."""
        if sans_ia or annee <= 2025:
            return 1.0
        s = lambda t: 1 / (1 + math.exp(-(t - milieu) * math.log(81) / duree))
        a = (s(annee) - s(2025)) / (1 - s(2025))   # rien n'est diffusé en 2025
        return 1 / ((1 - a) + a / gain)

    lignes = []
    prec = None
    attente = 0.0                               # postes du secteur main non pourvus (M)
    for annee in range(2025, 2051):
        q_e = prod_ecran(annee)
        q_m = 1.0                               # secteur main : inchangé

        # Prix : une part theta du gain passe dans les prix, avec un retard.
        p_e = prod_ecran(annee - retard) ** (-theta)
        p_m = 1.0
        v_e = v0 * p_e * q_e                    # valeur ajoutée par heure
        v_m = v0 * p_m * q_m

        # Répartition de la dépense entre secteurs (CES, élasticité eps).
        x_e = sig0 * p_e ** (1 - eps)
        x_m = (1 - sig0) * p_m ** (1 - eps)
        sig_e = x_e / (x_e + x_m)
        sig_m = 1 - sig_e
        indice_prix = (x_e + x_m) ** (1 / (1 - eps)) if eps != 1 else p_e ** sig0

        omega = sig_e / v_e + sig_m / v_m       # part des salaires (heures x 1 / dépense)

        # Heures par personne : une part eta des gains va au temps libre.
        prod_moy = (sig_e / v_e * q_e + sig_m / v_m * q_m) / omega
        h = prod_moy ** (-eta)

        # Dépense totale D (point fixe, résolu en une ligne).
        #   ménages = salaires + allocations + profits redistribués
        #   D = c_w x ménages + c_k x profits non redistribués + Z
        ext = max(0.0, (1 - omega) - (1 - S_L0))  # profits en plus de la part de 2025
        ext_fr = (1 - fuite) * ext                # ... dont la part restée en France
        denom = (1 - c_w * omega * (1 - b) - c_w * tau * ext_fr
                 - c_k * ((1 - omega) - fuite * ext - tau * ext_fr))

        def resoudre(attente):
            """Dépense et emplois quand `attente` personnes attendent une reconversion.

            Ces personnes touchent l'allocation au lieu du salaire : le revenu des
            ménages baisse de (1 - b) x h x attente, et la dépense avec lui.
            Reconversion : les nouveaux postes du secteur main ne se remplissent
            qu'au rythme des départs non remplacés du secteur écran (les jeunes vont
            ailleurs) et d'au plus `reconv` changements de secteur par an.
            Embauches de débutants dans les métiers écran : départs moins postes
            perdus, bornées par les départs (si l'emploi écran remonte, le surplus
            est réembauché parmi les chômeurs, sans limite).
            """
            u_prec = CHOMAGE0 if prec is None else prec["chomage"]
            z = g_aut * (1 + kappa * max(0.0, u_prec - CHOMAGE0))
            d = (c_w * b * h * ACTIFS - c_w * (1 - b) * h * attente + z) / denom
            emploi = omega * d / h
            tension = emploi > ACTIFS
            if tension:                         # plein emploi : la production plafonne
                emploi = ACTIFS
                d = emploi * h / omega
            e_ecran = sig_e * d / v_e / h
            e_main = sig_m * d / v_m / h
            if prec is None:
                return d, emploi, tension, e_ecran, e_main, DEPARTS * e_ecran, 0.0
            dep = DEPARTS * prec["emploi_ecran"]
            embauches = min(dep, max(0.0, dep + e_ecran - prec["emploi_ecran"]))
            # Capacité : les débutants qui n'entrent plus dans les métiers écran
            # (départs non remplacés), plus les changements de secteur.
            capacite = dep - embauches + reconv
            e_main_pourvu = min(e_main, prec["emploi_main"] + capacite)
            return d, emploi, tension, e_ecran, e_main_pourvu, embauches, e_main - e_main_pourvu

        # Point fixe sur l'attente : moins de salaires, moins de dépense, moins de
        # postes à pourvoir, donc moins d'attente. Converge : chaque tour multiplie
        # l'écart par -(sigma_m / v_m) c_w (1 - b) / denom, environ -0,5 au plus fort de l'attente (< 1 en valeur absolue).
        attente = 0.0
        for _ in range(200):
            d, emploi, tension, e_ecran, e_main, embauches, nouv = resoudre(attente)
            if abs(nouv - attente) < 1e-10:
                break
            attente = nouv
        attente = nouv
        emploi -= attente
        heures = emploi * h
        chomage = 1 - emploi / ACTIFS

        salaires = heures
        alloc = b * h * (ACTIFS - emploi)
        redistrib = tau * ext_fr * d
        conso_reelle = c_w * (salaires + alloc + redistrib) / indice_prix
        pib_reel = v0 * (q_e * e_ecran + q_m * e_main) * h

        # Capital : la valeur du patrimoine suit les profits (rendement fixe).
        r0 = (1 - S_L0) / BETA0
        beta = ((1 - omega) - fuite * ext) / r0   # seuls les profits restés en France
        # Travail fait par l'IA, en heures équivalentes de 2025 (milliards).
        h_ia = (q_e - 1) * e_ecran * h * HEURES_AN / 1000
        kwh_t = kwh * (1 - baisse) ** (annee - 2025)
        twh_ia = h_ia * kwh_t
        gw = twh_ia / (8.76 * UTILISATION)         # GW de puissance de site
        capital_ia = gw * EUR_PAR_GW               # milliards d'euros, valeur à neuf
        cout_ia = gw * COUT_AN_PAR_GW              # milliards d'euros par an
        # Coût par heure : ne dépend pas du volume (kWh x coût du kWh fourni).
        cout_h = kwh_t * COUT_AN_PAR_GW / (8.76 * UTILISATION)   # euros par heure

        ligne = dict(scenario=nom, annee=annee, prod_ecran=q_e,
                     prix_ecran=p_e, emploi_ecran=e_ecran, emploi_main=e_main,
                     part_emploi_ecran=e_ecran / emploi, chomage=chomage,
                     part_salaires=omega, heures=h, pib_reel=pib_reel,
                     conso_reelle=conso_reelle, tension=int(tension),
                     capital_revenu=beta, heures_ia_mds=h_ia, twh_ia=twh_ia,
                     capital_ia_mds=capital_ia, cout_ia_mds_an=cout_ia,
                     cout_par_heure=cout_h, embauches_jeunes=embauches,
                     part_fuite=fuite * ext, attente=attente,
                     part_ia=0.0 if q_e == 1 else (1 - 1 / q_e) / (1 - 1 / gain),
                     va_ecran=v_e, part_dep_ecran=sig_e, depense=d)
        # Rythme de réallocation : baisse de l'emploi écran, en points de l'emploi total.
        ligne["realloc_pts"] = 0.0 if prec is None else \
            100 * (prec["emploi_ecran"] - e_ecran) / emploi
        lignes.append(ligne)
        prec = ligne

    base = lignes[0]
    for l in lignes:                            # indices 2025 = 100
        l["pib_reel_i"] = 100 * l["pib_reel"] / base["pib_reel"]
        l["conso_reelle_i"] = 100 * l["conso_reelle"] / base["conso_reelle"]
        l["depense_i"] = 100 * l["depense"] / base["depense"]
    return lignes


# Paramètres et sources : voir modele/annexes.tex (« Les paramètres et leurs sources »).
#   eps 0,4 : Comin, Lashkari et Mestieri (2021), Herrendorf et al. (2013) : < 1
#   c_w - c_k = 0,3 : Onaran et Galanis (2014), France
#   b 0,4 : ordre de grandeur (Unédic : 72 % du salaire net ; une partie des chômeurs non indemnisés)

# Quatre scénarios possibles : deux axes croisés, chacun défini une seule fois, gain x3 partout.
#   vitesse : lent (moitié en 2035, 10 -> 90 % en 20 ans) ou rapide (2029, 5 ans)
#   partage : partagés (prix après 2 ans, en entier, pas de fuite)
#             ou captés (après 10 ans, la moitié seulement du gain, 25 % de fuite)
# Le fil rouge du livre est « lent, captés » (les valeurs par défaut de scenario()).
LENT = dict(gain=3, milieu=2035, duree=20)
RAPIDE = dict(gain=3, milieu=2029, duree=5)
PARTAGES = dict(retard=2, theta=1.0, fuite=0.0)
CAPTES = dict(retard=10, theta=0.5, fuite=0.25)
FIL_ROUGE = dict(LENT, **CAPTES)
FUTURS = [
    ("sans IA", dict(sans_ia=True)),
    ("lent, partagés", dict(LENT, **PARTAGES)),
    ("lent, captés", FIL_ROUGE),
    ("rapide, partagés", dict(RAPIDE, **PARTAGES)),
    ("rapide, captés", dict(RAPIDE, **CAPTES)),
]
CLES = ("sansia", "lentpart", "lentcapt", "rappart", "rapcapt")   # noms courts (figures)
# Que peut faire l'État ? Trois leviers appliqués à « lent, captés », un par un puis ensemble.
#   concurrence : les prix suivent plus vite (R 10 -> 5) et en entier (theta 0,5 -> 1) ;
#                 la ligne « pause raccourcie seule » isole l'effet de R
#   partage du travail : un cinquième des gains en temps libre (eta = 0,2)
#   redistribution : 30 % des profits en plus rendus aux ménages (tau = 0,3)
CONCURRENCE = dict(retard=5, theta=1.0)
LEVIERS = [
    ("lent, captés", FIL_ROUGE),
    ("lent, captés + partage du travail", dict(FIL_ROUGE, eta=0.2)),
    ("lent, captés + redistribution", dict(FIL_ROUGE, tau=0.3)),
    ("lent, captés + pause raccourcie seule", dict(FIL_ROUGE, retard=5)),
    ("lent, captés + concurrence (pause raccourcie, prix entiers)", dict(FIL_ROUGE, **CONCURRENCE)),
    ("lent, captés + les trois leviers", dict(FIL_ROUGE, **CONCURRENCE, eta=0.2, tau=0.3)),
]
# Sensibilité du fil rouge : un paramètre à la fois, les autres inchangés.
SENSIBILITE = [
    ("Pause des prix $R$", [("0 an", dict(retard=0)), ("5 ans", dict(retard=5)),
                            ("20 ans", dict(retard=20))]),
    ("Part du gain dans les prix $\\theta$", [("0", dict(theta=0.0)), ("1", dict(theta=1.0))]),
    ("Fuite $f$", [("0", dict(fuite=0.0)), ("0,5", dict(fuite=0.5))]),
    ("Gain maximal $\\gamma$", [("$\\times$1,4", dict(gain=1.4)), ("$\\times$5", dict(gain=5))]),
    ("Dépense des profits $c_k$", [("0,5", dict(c_k=0.5)), ("0,8", dict(c_k=0.8))]),
    ("Élasticité $\\varepsilon$", [("1,2", dict(eps=1.2))]),
    ("Reconversion $\\rho$", [("0,5 M par an", dict(reconv=0.5))]),
]
KAPPA_AMORTI = 5   # test des amortisseurs : un point de PIB de dépense par point de chômage, moins qu'en 2009

SCENARIOS = FUTURS + LEVIERS[1:]


def rythme_historique():
    """Baisse la plus rapide, sur 10 ans, des parts agricole et industrielle (INSEE)."""
    serie = {}
    with open(os.path.join(DATA, "A_france_emploi_secteurs.csv")) as f:
        for r in csv.reader(l for l in f if not l.startswith("#")):
            if r and r[-1] == "INSEE_CNA2020_T6208":
                serie[int(r[0])] = (float(r[1]), float(r[2]))
    res = {}
    for k, nom in enumerate(("agriculture", "industrie")):
        meilleur = max(((serie[a][k] - serie[a + 10][k]) / 10, a)
                       for a in serie if a + 10 in serie)
        res[nom] = meilleur
    return res


def fr(x, dec=1):
    """Nombre au format français pour LaTeX (virgule décimale)."""
    return f"{x:.{dec}f}".replace(".", "{,}")


def lignes_de(toutes, nom):
    """Les lignes annuelles d'un scénario, dans l'ordre des années."""
    return [l for l in toutes if l["scenario"] == nom]


def resume(ls):
    """Indicateurs d'un scénario : pic de chômage et son année, part des salaires
    minimale, consommation réelle 2045, chômage 2050, années sans débutants."""
    pic = max(ls, key=lambda l: l["chomage"])
    return dict(pic=pic["chomage"], an_pic=pic["annee"],
                smin=min(l["part_salaires"] for l in ls),
                conso45=next(l for l in ls if l["annee"] == 2045)["conso_reelle_i"],
                u50=ls[-1]["chomage"],
                sans_debutants=sum(1 for l in ls if l["annee"] > 2025 and l["embauches_jeunes"] < 1e-9))


ENTETE = "% Généré par scripts/modele_ia.py : ne pas modifier à la main.\n"


def ecrire_futurs(toutes):
    """Tableaux du chapitre « Quatre scénarios possibles » : les scénarios, puis les leviers."""
    with open(os.path.join(DATA, "tab_modele_futurs.tex"), "w") as f:
        f.write(ENTETE)
        f.write("\\begin{tabular}{@{}lrrrrrr@{}}\n\\toprule\n")
        f.write("Scénario & \\makecell[r]{Pic de\\\\chômage} & \\makecell[r]{Part des sal.\\\\(minimum)} "
                "& \\makecell[r]{Conso. réelle\\\\2045} & \\makecell[r]{Chômage\\\\2050} "
                "& \\makecell[r]{Années sans\\\\débutants} "
                "& \\makecell[r]{Pic, avec\\\\amortisseur} \\\\\n\\midrule\n")
        for nom, p in FUTURS:
            r = resume(lignes_de(toutes, nom))
            amorti = max(l["chomage"] for l in scenario(nom, kappa=KAPPA_AMORTI, **p))
            # Sans IA, le chômage ne bouge pas : pas de pic à dater.
            pic = "--" if p.get("sans_ia") else f"{fr(100*r['pic'])}\\,\\% ({r['an_pic']})"
            amorti = "--" if p.get("sans_ia") else f"{fr(100*amorti)}\\,\\%"
            f.write(f"{nom} & {pic} & {fr(100*r['smin'], 0)}\\,\\% "
                    f"& {fr(r['conso45'], 0)} & {fr(100*r['u50'])}\\,\\% & {r['sans_debutants']} "
                    f"& {amorti} \\\\\n")
        f.write("\\bottomrule\n\\end{tabular}\n")

    with open(os.path.join(DATA, "tab_modele_politique.tex"), "w") as f:
        f.write(ENTETE)
        f.write("\\begin{tabular}{@{}lrrrr@{}}\n\\toprule\n")
        f.write("Leviers, sur « lent, captés » & \\makecell[r]{Pic de\\\\chômage} "
                "& \\makecell[r]{Conso. réelle\\\\2045} & \\makecell[r]{Chômage\\\\2050} "
                "& \\makecell[r]{Années sans\\\\débutants} \\\\\n\\midrule\n")
        for k, (nom, _) in enumerate(LEVIERS):
            r = resume(lignes_de(toutes, nom))
            lib = "aucun" if k == 0 else nom.split(" + ")[1]
            f.write(f"{lib} & {fr(100*r['pic'])}\\,\\% ({r['an_pic']}) & {fr(r['conso45'], 0)} "
                    f"& {fr(100*r['u50'])}\\,\\% & {r['sans_debutants']} \\\\\n")
        f.write("\\bottomrule\n\\end{tabular}\n")


def ecrire_sensibilite():
    """Sensibilité du fil rouge : un paramètre à la fois."""
    def ligne(lib, val, p):
        r = resume(scenario("s", **p))
        return (f"{lib} & {val} & {fr(100*r['pic'])}\\,\\% ({r['an_pic']}) & {fr(100*r['smin'], 0)}\\,\\% "
                f"& {fr(r['conso45'], 0)} & {fr(100*r['u50'])}\\,\\% \\\\\n")
    with open(os.path.join(DATA, "tab_modele_sensibilite.tex"), "w") as f:
        f.write(ENTETE)
        f.write("\\begin{tabular}{@{}llrrrr@{}}\n\\toprule\n")
        f.write("Paramètre & Valeur & \\makecell[r]{Pic de\\\\chômage} & \\makecell[r]{Part des sal.\\\\(minimum)} "
                "& \\makecell[r]{Conso. réelle\\\\2045} & \\makecell[r]{Chômage\\\\2050} \\\\\n\\midrule\n")
        f.write(ligne("\\emph{Lent, captés (référence)}", "", dict()))
        f.write("\\midrule\n")
        for lib, valeurs in SENSIBILITE:
            for k, (val, p) in enumerate(valeurs):
                f.write(ligne(lib if k == 0 else "", val, p))
        f.write("\\bottomrule\n\\end{tabular}\n")


def ecrire_pas_a_pas():
    """Une année suivie de bout en bout : les variables intermédiaires du fil rouge."""
    ls = {l["annee"]: l for l in scenario("fil rouge")}
    annees = (2025, 2035, 2045)
    lignes = [
        ("Part du travail écran faite par l'IA", "$a$", "part_ia", 100, 0, "\\,\\%"),
        ("Productivité horaire, secteur écran", "$q_e$", "prod_ecran", 1, 2, ""),
        ("Prix des services écran", "$p_e$", "prix_ecran", 1, 2, ""),
        ("Valeur ajoutée par heure, secteur écran", "$v_e$", "va_ecran", 1, 2, ""),
        ("Part de la dépense pour le secteur écran", "$\\sigma_e$", "part_dep_ecran", 100, 1, "\\,\\%"),
        ("Part des salaires", "$\\omega$", "part_salaires", 100, 1, "\\,\\%"),
        ("Profits partis à l'étranger (part de la dépense)", "$f x$", "part_fuite", 100, 1, "\\,\\%"),
        ("Dépense totale (indice 2025 = 100)", "$D$", "depense_i", 1, 0, ""),
        ("Emplois devant un écran (millions)", "$E_e$", "emploi_ecran", 1, 1, ""),
        ("Emplois à la main, pourvus (millions)", "$E_m$", "emploi_main", 1, 1, ""),
        ("En attente de reconversion (millions)", "$M$", "attente", 1, 2, ""),
        ("Chômage", "$u$", "chomage", 100, 1, "\\,\\%"),
    ]
    with open(os.path.join(DATA, "tab_modele_pas_a_pas.tex"), "w") as f:
        f.write(ENTETE)
        f.write("% Fil rouge « lent, captés » : gain x3, milieu 2035, diffusion en 20 ans,\n"
                "% prix après 10 ans pour la moitié du gain, 25 % de fuite.\n")
        f.write("\\begin{tabular}{@{}llrrr@{}}\n\\toprule\n")
        f.write("Variable & & " + " & ".join(map(str, annees)) + " \\\\\n\\midrule\n")
        for lib, sym, cle, m, dec, suf in lignes:
            f.write(f"{lib} & {sym} & " + " & ".join(f"{fr(m * ls[a][cle], dec)}{suf}" for a in annees)
                    + " \\\\\n")
        f.write("\\bottomrule\n\\end{tabular}\n")


def ecrire_figures(toutes):
    """Données des figures : scénarios (fig_modele_ia.csv), coût et électricité du fil rouge
    (fig_modele_ia_ext.csv), diffusion et prix (fig_modele_ia_prix.csv)."""
    par_nom = {nom: {l["annee"]: l for l in lignes_de(toutes, nom)} for nom, _ in FUTURS}
    variables = (("ecran", "emploi_ecran", 1), ("chom", "chomage", 100), ("conso", "conso_reelle_i", 1),
                 ("sal", "part_salaires", 100), ("ky", "capital_revenu", 1), ("twh", "twh_ia", 1),
                 ("jeunes", "embauches_jeunes", 1000))
    with open(os.path.join(DATA, "fig_modele_ia.csv"), "w", newline="") as f:
        f.write("# Les quatre scénarios et la référence sans IA (scripts/modele_ia.py).\n")
        f.write("# ecran : emplois devant un écran (M) ; chom : chômage (%) ; conso : consommation réelle\n")
        f.write("# (2025 = 100) ; sal : part des salaires (%) ; ky : patrimoine / revenu (années) ;\n")
        f.write("# twh : électricité de l'IA (TWh) ; jeunes : embauches de débutants écran (milliers/an).\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["annee"] + [f"{v}_{k}" for v, _, _ in variables for k in CLES])
        for an in range(2025, 2051):
            w.writerow([an] + [f"{m * par_nom[n][an][c]:.3f}" for _, c, m in variables for n, _ in FUTURS])

    cout = {"haut": dict(kwh=1.0, baisse=0.0), "central": dict(), "bas": dict(kwh=0.005)}
    twh = {"b0": dict(baisse=0.0), "b10": dict(baisse=0.10), "b30": dict(baisse=0.30)}
    series = {}
    for k, p in cout.items():
        series[f"cout_{k}"] = [l["cout_par_heure"] for l in scenario(k, **p)]
    for k, p in twh.items():
        series[f"twh_{k}"] = [l["twh_ia"] for l in scenario(k, **p)]
    with open(os.path.join(DATA, "fig_modele_ia_ext.csv"), "w", newline="") as f:
        f.write("# Coût et électricité de l'IA, fil rouge « lent, captés » (scripts/modele_ia.py).\n")
        f.write("# cout : euros par heure de travail faite par l'IA ; twh : électricité de l'IA (TWh/an).\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["annee"] + list(series))
        for i, an in enumerate(range(2025, 2051)):
            w.writerow([an] + [f"{series[k][i]:.5g}" for k in series])

    series = {}
    for k, p in (("lent", LENT), ("rapide", RAPIDE)):
        ls = scenario(k, **p)
        series[f"a_{k}"] = [l["part_ia"] for l in ls]
        series[f"q_{k}"] = [l["prod_ecran"] for l in ls]
    prix = {"inverse": dict(retard=0, theta=1.0), "partages": PARTAGES, "captes": CAPTES,
            "concurrence": dict(CAPTES, **CONCURRENCE)}
    for k, p in prix.items():
        series[f"p_{k}"] = [l["prix_ecran"] for l in scenario(k, **dict(LENT, **p))]
    with open(os.path.join(DATA, "fig_modele_ia_prix.csv"), "w", newline="") as f:
        f.write("# Diffusion et prix (scripts/modele_ia.py). a : part du travail écran faite par l'IA ;\n")
        f.write("# q : productivité écran (2025 = 1) ; p : prix des services écran (2025 = 1), diffusion lente.\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["annee"] + list(series))
        for i, an in enumerate(range(2025, 2051)):
            w.writerow([an] + [f"{series[k][i]:.5f}" for k in series])


def main():
    toutes = []
    for nom, p in SCENARIOS:
        toutes += scenario(nom, **p)
    # Test : sans IA, le chômage reste à son niveau de 2025 toutes les années.
    assert all(abs(l["chomage"] - CHOMAGE0) < 1e-9 for l in toutes if l["scenario"] == "sans IA")

    cols = ["scenario", "annee", "prod_ecran", "prix_ecran",
            "emploi_ecran", "emploi_main", "part_emploi_ecran", "chomage",
            "part_salaires", "heures", "pib_reel_i", "conso_reelle_i",
            "realloc_pts", "tension", "capital_revenu", "heures_ia_mds", "twh_ia",
            "capital_ia_mds", "attente", "cout_ia_mds_an", "cout_par_heure",
            "embauches_jeunes", "part_fuite"]
    with open(os.path.join(DATA, "modele_ia_scenarios.csv"), "w", newline="") as f:
        f.write("# Sorties du modèle scripts/modele_ia.py. Scénarios possibles, pas des prévisions.\n")
        f.write("# emplois et embauches en millions ; chomage, part_salaires, part_emploi_ecran, part_fuite\n")
        f.write("# en fraction ; indices 2025 = 100 ; cout_par_heure en euros ; capital et coûts en Md€.\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(cols)
        for l in toutes:
            w.writerow([l[c] if isinstance(l[c], (str, int)) else f"{l[c]:.4f}" for c in cols])

    ecrire_futurs(toutes)
    ecrire_sensibilite()
    ecrire_pas_a_pas()
    ecrire_figures(toutes)

    print(f"{'scénario':58s} {'pic':>6s} {'an':>5s} {'sal.min':>7s} {'conso45':>7s} {'u2050':>6s} {'réal.max':>8s}")
    for nom, _ in SCENARIOS:
        ls = lignes_de(toutes, nom)
        r = resume(ls)
        print(f"{nom:58s} {100*r['pic']:5.1f}% {r['an_pic']:5d} {100*r['smin']:6.0f}% "
              f"{r['conso45']:7.0f} {100*r['u50']:5.1f}% {max(l['realloc_pts'] for l in ls):8.2f}")
    print(f"\ncoût par GW de site : {EUR_PAR_GW:.1f} Md€ ; coût total annuel : {COUT_AN_PAR_GW:.2f} Md€/GW")
    l = scenario("c")
    print(f"coût par heure faite par l'IA : {l[0]['cout_par_heure']:.3f} € en 2025, "
          f"{l[20]['cout_par_heure']:.3f} € en 2045 (salaire chargé ≈ {SALAIRE_CHARGE:.0f} €)")
    for nom, (pts, an) in rythme_historique().items():
        print(f"histoire : baisse la plus rapide de la part {nom} : {pts:.2f} pt/an ({an}-{an+10})")


if __name__ == "__main__":
    main()

"""Un modèle simple du choc de l'IA, à deux secteurs (France).

Ce n'est pas une prévision : les paramètres sont des hypothèses, bornées
quand c'est possible par l'histoire (voir plan.md, « Un modèle simple »).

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
  énergie     : électricité de l'IA = kWh par heure de travail faite par l'IA
                x heures faites par l'IA ; capital physique = capacité x coût par GW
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
PART_ECRAN0 = 0.47     # part des emplois devant un écran (articles/societe-de-services)
S_L0 = 0.65            # part des salaires dans la valeur ajoutée
BETA0 = 6.2            # patrimoine national / revenu national, 2025 (WID)
HEURES_AN = 1500       # heures travaillées par personne et par an (2025)
KWH_PAR_H = 0.1        # électricité par heure de travail faite par l'IA (fourchette 0,005-1 ;
                       # construction, voir modele-ia-sources-energie-capital.md)
UTILISATION = 0.5      # taux d'utilisation des centres de données
EUR_PAR_GW = 35.0      # milliards d'euros par GW de capacité, puces comprises (Epoch AI 2026)
DEPARTS = 1 / 42       # part des travailleurs qui partent à la retraite chaque année
RECONV = 0.25          # millions de personnes qui peuvent changer de secteur par an
                       # (record de l'exode rural, 0,8 point de l'emploi par an)


def scenario(nom, gain=3.0, milieu=2032, duree=15, eps=0.4, theta=1.0, retard=10,
             c_w=0.9, c_k=0.6, b=0.4, tau=0.0, eta=0.0, sans_ia=False,
             kwh=KWH_PAR_H, reconv=RECONV):
    """Simule 2025-2050 et renvoie une liste de lignes annuelles.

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
    """
    v0 = 1 / S_L0                      # valeur ajoutée par heure en 2025 (salaire = 1)
    sig0 = PART_ECRAN0                 # part de la dépense pour le secteur écran en 2025

    # Dépense autonome G, calée pour retrouver le chômage de départ.
    emploi0 = ACTIFS * (1 - CHOMAGE0)
    d0 = emploi0 * v0
    g_aut = d0 * (1 - c_w * S_L0 - c_k * (1 - S_L0)) - c_w * b * (ACTIFS - emploi0)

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
        #   D = c_w x ménages + c_k x profits non redistribués + G
        ext = max(0.0, (1 - omega) - (1 - S_L0))  # profits en plus de la part de 2025
        denom = 1 - c_w * omega * (1 - b) - c_w * tau * ext - c_k * ((1 - omega) - tau * ext)
        d = (c_w * b * h * ACTIFS + g_aut) / denom

        heures = omega * d
        emploi = heures / h
        tension = emploi > ACTIFS
        if tension:                             # plein emploi : la production plafonne
            emploi = ACTIFS
            heures = emploi * h
            d = heures / omega
        e_ecran = sig_e * d / v_e / h
        e_main = sig_m * d / v_m / h
        # Reconversion : les nouveaux postes du secteur main ne se remplissent
        # qu'au rythme des départs non remplacés du secteur écran (les jeunes vont
        # ailleurs) et d'au plus `reconv` changements de secteur par an. Les postes
        # non pourvus restent vacants ; on néglige l'effet en retour sur la dépense.
        if prec is not None:
            capacite = DEPARTS * prec["emploi_ecran"] + reconv
            e_main_pourvu = min(e_main, prec["emploi_main"] + capacite)
            attente = e_main - e_main_pourvu
            e_main = e_main_pourvu
            emploi -= attente
        heures = emploi * h
        chomage = 1 - emploi / ACTIFS

        salaires = heures
        alloc = b * h * (ACTIFS - emploi)
        redistrib = tau * ext * d
        conso_reelle = c_w * (salaires + alloc + redistrib) / indice_prix
        pib_reel = v0 * (q_e * e_ecran + q_m * e_main) * h

        # Capital : la valeur du patrimoine suit les profits (rendement fixe).
        r0 = (1 - S_L0) / BETA0
        beta = (1 - omega) / r0
        # Travail fait par l'IA, en heures équivalentes de 2025 (milliards).
        h_ia = (q_e - 1) * e_ecran * h * HEURES_AN / 1000
        twh_ia = h_ia * kwh
        gw = twh_ia / (8.76 * UTILISATION)
        capital_ia = gw * EUR_PAR_GW               # milliards d'euros

        ligne = dict(scenario=nom, annee=annee, prod_ecran=q_e,
                     prix_ecran=p_e, emploi_ecran=e_ecran, emploi_main=e_main,
                     part_emploi_ecran=e_ecran / emploi, chomage=chomage,
                     part_salaires=omega, heures=h, pib_reel=pib_reel,
                     conso_reelle=conso_reelle, tension=int(tension),
                     capital_revenu=beta, heures_ia_mds=h_ia, twh_ia=twh_ia,
                     capital_ia_mds=capital_ia, attente=attente)
        # Rythme de réallocation : baisse de l'emploi écran, en points de l'emploi total.
        ligne["realloc_pts"] = 0.0 if prec is None else \
            100 * (prec["emploi_ecran"] - e_ecran) / emploi
        lignes.append(ligne)
        prec = ligne

    base = lignes[0]
    for l in lignes:                            # indices 2025 = 100
        l["pib_reel_i"] = 100 * l["pib_reel"] / base["pib_reel"]
        l["conso_reelle_i"] = 100 * l["conso_reelle"] / base["conso_reelle"]
    return lignes


# Paramètres et sources : voir plan.md, « Un modèle simple pour anticiper le choc ».
#   eps 0,4 : Comin, Lashkari et Mestieri (2021), Herrendorf et al. (2013) : < 1
#   c_w - c_k = 0,3 : Onaran et Galanis (2014), France
#   b 0,4 : environ 70 % du salaire net, mais 40 % des chômeurs non indemnisés
#   gain 1,4 : ordre de grandeur des estimations macro (Aghion et Bunel 2024,
#              environ +0,7 point de productivité par an) ; gain 3 et 10 : hypothèses
SCENARIOS = [
    ("sans IA", dict(sans_ia=True)),
    ("prudent, gains dans les prix", dict(gain=1.4, retard=0)),
    ("prudent, pause d'Engels", dict(gain=1.4)),
    ("fort, gains dans les prix", dict(retard=0)),
    ("fort, pause d'Engels", dict()),
    ("fort, gains captés", dict(theta=0.0)),
    ("fort, captés + redistribution", dict(theta=0.0, tau=0.5)),
    ("fort, pause + partage du travail", dict(eta=0.2)),
    ("fort, pause, demande élastique", dict(eps=1.2)),
    ("très rapide, pause d'Engels", dict(gain=10, milieu=2030, duree=8)),
    ("très rapide, gains dans les prix", dict(gain=5, milieu=2028, duree=3, retard=0)),
    ("très rapide, pause d'Engels (x5)", dict(gain=5, milieu=2028, duree=3)),
]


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


def main():
    toutes = []
    for nom, p in SCENARIOS:
        toutes += scenario(nom, **p)

    cols = ["scenario", "annee", "prod_ecran", "prix_ecran",
            "emploi_ecran", "emploi_main", "part_emploi_ecran", "chomage",
            "part_salaires", "heures", "pib_reel_i", "conso_reelle_i",
            "realloc_pts", "tension", "capital_revenu", "heures_ia_mds", "twh_ia",
            "capital_ia_mds", "attente"]
    sortie = os.path.join(DATA, "modele_ia_scenarios.csv")
    with open(sortie, "w", newline="") as f:
        f.write("# Sorties du modèle scripts/modele_ia.py. Scénarios illustratifs, pas des prévisions.\n")
        f.write("# emplois en millions ; chomage, part_salaires, part_emploi_ecran en fraction ; indices 2025 = 100.\n")
        w = csv.writer(f)
        w.writerow(cols)
        for l in toutes:
            w.writerow([l[c] if isinstance(l[c], (str, int)) else f"{l[c]:.4f}" for c in cols])

    # Extrait large pour la figure (pgfplots ne lit pas les noms entre guillemets).
    fig = {"sansia": "sans IA", "prix": "fort, gains dans les prix",
           "pause": "fort, pause d'Engels", "captes": "fort, gains captés",
           "rapide": "très rapide, gains dans les prix"}
    with open(os.path.join(DATA, "fig_modele_ia.csv"), "w", newline="") as f:
        f.write("# Extrait de modele_ia_scenarios.csv pour figures/fig-modele-ia.tex.\n")
        f.write("# Variables : emploi écran (M), chômage (%), consommation réelle (2025 = 100),\n")
        f.write("# patrimoine / revenu national (années), électricité de l'IA (TWh).\n")
        w = csv.writer(f)
        w.writerow(["annee"] + [f"{v}_{k}" for v in ("ecran", "chom", "conso", "ky", "twh") for k in fig])
        for an in range(2025, 2051):
            ligne = [an]
            for v, c, m in (("ecran", "emploi_ecran", 1), ("chom", "chomage", 100),
                            ("conso", "conso_reelle_i", 1), ("ky", "capital_revenu", 1),
                            ("twh", "twh_ia", 1)):
                for k, nom in fig.items():
                    l = next(x for x in toutes if x["scenario"] == nom and x["annee"] == an)
                    ligne.append(f"{m * l[c]:.2f}")
            w.writerow(ligne)

    print(f"{'scénario':34s} {'an':>4s} {'prod':>5s} {'écran':>6s} {'main':>6s} "
          f"{'chôm.':>6s} {'sal.':>5s} {'PIB':>5s} {'conso':>5s} {'réal.max':>8s}")
    for nom, _ in SCENARIOS:
        ls = [l for l in toutes if l["scenario"] == nom]
        rmax = max(l["realloc_pts"] for l in ls)
        for an in (2025, 2035, 2045):
            l = next(x for x in ls if x["annee"] == an)
            print(f"{nom:34s} {an:4d} {l['prod_ecran']:5.2f} {l['emploi_ecran']:6.1f} "
                  f"{l['emploi_main']:6.1f} {100*l['chomage']:5.1f}% {100*l['part_salaires']:4.0f}% "
                  f"{l['pib_reel_i']:5.0f} {l['conso_reelle_i']:5.0f} "
                  f"{rmax if an == 2045 else float('nan'):8.2f}{' *' if l['tension'] else ''}")
    print("\nSensibilité (scénario central) : pic de chômage selon c_k et le retard")
    print("c_k \\ retard " + "".join(f"{r:>8d}" for r in (0, 5, 10, 20)))
    for ck in (0.5, 0.6, 0.7, 0.8):
        pics = []
        for r in (0, 5, 10, 20):
            ls = scenario("s", c_k=ck, retard=r)
            pics.append(max(l["chomage"] for l in ls))
        print(f"{ck:12.1f}  " + "".join(f"{100*x:7.1f}%" for x in pics))
    for nom, (pts, an) in rythme_historique().items():
        print(f"histoire : baisse la plus rapide de la part {nom} : {pts:.2f} pt/an ({an}-{an+10})")


if __name__ == "__main__":
    main()

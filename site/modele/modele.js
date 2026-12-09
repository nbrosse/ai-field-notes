// Un modèle simple du choc de l'IA, à deux secteurs (France).
// Portage JavaScript (module ES, sans dépendance) de manuscrit/scripts/modele_ia.py,
// fonction `scenario` et listes de scénarios. Les deux doivent rester identiques :
// voir test_modele.mjs, qui compare ce module aux sorties du script Python
// (manuscrit/data/modele_ia_scenarios.csv).
//
// Ce n'est pas une prévision : les paramètres sont des hypothèses.
// Unités : le salaire horaire nominal vaut 1 ; les prix de 2025 valent 1.

// ---- Point de départ : France, ordres de grandeur ---------------------------
const ACTIFS = 31.8;          // millions de personnes actives, 2025 (INSEE)
const CHOMAGE0 = 0.077;       // taux de chômage 2025 (INSEE)
const PART_ECRAN0 = 0.47;     // part des emplois exposés à l'IA : hypothèse haute
const S_L0 = 0.65;            // part des salaires dans la valeur ajoutée
const BETA0 = 6.2;            // patrimoine national / revenu national, 2025 (WID)
const HEURES_AN = 1500;       // heures travaillées par personne et par an (2025)
const KWH_PAR_H = 0.1;        // électricité par heure de travail faite par l'IA, en 2025, au compteur
const BAISSE_KWH = 0.10;      // baisse annuelle de ces kWh, nette de l'alourdissement des tâches
const UTILISATION = 0.5;      // taux d'utilisation des centres de données
const PUE = 1.14;             // électricité du site / électricité des serveurs (Epoch AI 2026)
const USD_PAR_EUR = 1.13;     // dollars pour un euro, BCE août-novembre 2026
// Epoch AI (2026) : 37,9 Md$ d'investissement et 8,5 Md$/an de coût total par GW de serveurs.
// Ramenés au GW de puissance du site (division par le PUE) et en euros.
const EUR_PAR_GW = 37.9 / PUE / USD_PAR_EUR;       // ~29 Md€ par GW de site, puces comprises
const COUT_AN_PAR_GW = 8.5 / PUE / USD_PAR_EUR;    // ~6,6 Md€ par GW de site et par an
const SALAIRE_CHARGE = 44.0;  // coût horaire du travail, France 2025, entreprises de 10 salariés ou plus (Eurostat)
const DEPARTS = 1 / 42;       // part des travailleurs qui partent à la retraite chaque année
const RECONV = 0.25;          // millions de personnes qui peuvent changer de secteur par an

// Constantes, pour affichage.
export const CONSTANTES = Object.freeze({
  ACTIFS, CHOMAGE0, PART_ECRAN0, S_L0, BETA0, HEURES_AN, KWH_PAR_H, BAISSE_KWH,
  UTILISATION, PUE, USD_PAR_EUR, EUR_PAR_GW, COUT_AN_PAR_GW, SALAIRE_CHARGE,
  DEPARTS, RECONV,
});

// Paramètres par défaut de scenario() (mêmes noms et valeurs que le Python) :
// ceux du fil rouge du livre, le scénario « lent, captés ».
export const DEFAUTS = Object.freeze({
  gain: 3.0,      // gain de productivité maximal du secteur écran (x fois)
  milieu: 2035,   // année où la moitié de ce gain est atteinte
  duree: 20,      // années pour passer de 10 % à 90 % de la diffusion
  eps: 0.4,       // élasticité de substitution entre services écran et le reste
  theta: 0.5,     // part du gain de productivité répercutée à terme sur les prix
  retard: 10,     // années avant que le gain passe dans les prix (0 : immédiat)
  c_w: 0.9,       // part des revenus des ménages qui est dépensée
  c_k: 0.6,       // part des profits qui revient en dépense
  b: 0.4,         // allocation chômage, en part du salaire
  tau: 0.0,       // part des profits supplémentaires redistribuée aux ménages
  eta: 0.0,       // part des gains de productivité prise en baisse des heures
  sans_ia: false,
  kwh: KWH_PAR_H, // électricité par heure de travail faite par l'IA en 2025
  baisse: BAISSE_KWH, // baisse annuelle de ces kWh
  fuite: 0.25,    // part des profits supplémentaires versée à des propriétaires étrangers
  reconv: RECONV, // changements de secteur possibles par an (millions)
  kappa: 0.0,     // réaction de la dépense autonome au chômage de l'année précédente
                  // (test des amortisseurs : Z = Z0 (1 + kappa (u - u0)) quand u > u0)
});

/** Simule 2025-2050 et renvoie une liste de lignes annuelles. */
export function scenario(nom, params = {}) {
  for (const k of Object.keys(params)) {
    if (!(k in DEFAUTS)) throw new TypeError(`paramètre inconnu : ${k}`);
  }
  const { gain, milieu, duree, eps, theta, retard, c_w, c_k, b, tau, eta,
          sans_ia, kwh, baisse, fuite, reconv, kappa } = { ...DEFAUTS, ...params };

  const v0 = 1 / S_L0;                 // valeur ajoutée par heure en 2025 (salaire = 1)
  const sig0 = PART_ECRAN0;            // part de la dépense pour le secteur écran en 2025

  // Dépense autonome Z (g_aut), calée pour retrouver le chômage de départ.
  const emploi0 = ACTIFS * (1 - CHOMAGE0);
  const d0 = emploi0 * v0;
  const g_aut = d0 * (1 - c_w * S_L0 - c_k * (1 - S_L0)) - c_w * b * (ACTIFS - emploi0);
  if (!(0 <= theta && theta <= 1 && 0 <= fuite && fuite <= 1 && c_w <= 1 && c_k <= 1)) {
    throw new Error("paramètres hors bornes");
  }
  if (!(g_aut > 0)) throw new Error("dépense autonome négative : c_w et c_k trop élevés");

  // Productivité horaire du secteur écran (2025 = 1) : courbe en S.
  const s = (t) => 1 / (1 + Math.exp(-(t - milieu) * Math.log(81) / duree));
  function prod_ecran(annee) {
    if (sans_ia || annee <= 2025) return 1.0;
    const a = (s(annee) - s(2025)) / (1 - s(2025));   // rien n'est diffusé en 2025
    return 1 / ((1 - a) + a / gain);
  }

  const lignes = [];
  let prec = null;
  let attente = 0.0;                   // postes du secteur main non pourvus (M)
  for (let annee = 2025; annee <= 2050; annee++) {
    const q_e = prod_ecran(annee);
    const q_m = 1.0;                   // secteur main : inchangé

    // Prix : une part theta du gain passe dans les prix, avec un retard.
    const p_e = prod_ecran(annee - retard) ** (-theta);
    const p_m = 1.0;
    const v_e = v0 * p_e * q_e;        // valeur ajoutée par heure
    const v_m = v0 * p_m * q_m;

    // Répartition de la dépense entre secteurs (CES, élasticité eps).
    const x_e = sig0 * p_e ** (1 - eps);
    const x_m = (1 - sig0) * p_m ** (1 - eps);
    const sig_e = x_e / (x_e + x_m);
    const sig_m = 1 - sig_e;
    const indice_prix = eps !== 1 ? (x_e + x_m) ** (1 / (1 - eps)) : p_e ** sig0;

    const omega = sig_e / v_e + sig_m / v_m;   // part des salaires (heures x 1 / dépense)

    // Heures par personne : une part eta des gains va au temps libre.
    const prod_moy = (sig_e / v_e * q_e + sig_m / v_m * q_m) / omega;
    const h = prod_moy ** (-eta);

    // Dépense totale D (point fixe, résolu en une ligne).
    //   ménages = salaires + allocations + profits redistribués
    //   D = c_w x ménages + c_k x profits non redistribués + Z
    const ext = Math.max(0.0, (1 - omega) - (1 - S_L0));  // profits en plus de la part de 2025
    const ext_fr = (1 - fuite) * ext;                     // ... dont la part restée en France
    const denom = (1 - c_w * omega * (1 - b) - c_w * tau * ext_fr
                   - c_k * ((1 - omega) - fuite * ext - tau * ext_fr));

    // Dépense et emplois quand `attente` personnes attendent une reconversion.
    // Elles touchent l'allocation au lieu du salaire. Les nouveaux postes du
    // secteur main ne se remplissent qu'au rythme des départs non remplacés du
    // secteur écran et d'au plus `reconv` changements de secteur par an.
    function resoudre(attente) {
      const u_prec = prec === null ? CHOMAGE0 : prec.chomage;
      const z = g_aut * (1 + kappa * Math.max(0.0, u_prec - CHOMAGE0));
      let d = (c_w * b * h * ACTIFS - c_w * (1 - b) * h * attente + z) / denom;
      let emploi = omega * d / h;
      const tension = emploi > ACTIFS;
      if (tension) {                   // plein emploi : la production plafonne
        emploi = ACTIFS;
        d = emploi * h / omega;
      }
      const e_ecran = sig_e * d / v_e / h;
      const e_main = sig_m * d / v_m / h;
      if (prec === null) {
        return [d, emploi, tension, e_ecran, e_main, DEPARTS * e_ecran, 0.0];
      }
      const dep = DEPARTS * prec.emploi_ecran;
      const embauches = Math.min(dep, Math.max(0.0, dep + e_ecran - prec.emploi_ecran));
      // Capacité : débutants qui n'entrent plus dans les métiers écran
      // (départs non remplacés), plus les changements de secteur.
      const capacite = dep - embauches + reconv;
      const e_main_pourvu = Math.min(e_main, prec.emploi_main + capacite);
      return [d, emploi, tension, e_ecran, e_main_pourvu, embauches, e_main - e_main_pourvu];
    }

    // Point fixe sur l'attente : moins de salaires, moins de dépense, moins de
    // postes à pourvoir, donc moins d'attente (écart multiplié par ~ -0,6 par tour).
    let d, emploi, tension, e_ecran, e_main, embauches, nouv;
    attente = 0.0;
    for (let i = 0; i < 200; i++) {
      [d, emploi, tension, e_ecran, e_main, embauches, nouv] = resoudre(attente);
      if (Math.abs(nouv - attente) < 1e-10) break;
      attente = nouv;
    }
    attente = nouv;
    emploi -= attente;
    const heures = emploi * h;
    const chomage = 1 - emploi / ACTIFS;

    const salaires = heures;
    const alloc = b * h * (ACTIFS - emploi);
    const redistrib = tau * ext_fr * d;
    const conso_reelle = c_w * (salaires + alloc + redistrib) / indice_prix;
    const pib_reel = v0 * (q_e * e_ecran + q_m * e_main) * h;

    // Capital : la valeur du patrimoine suit les profits (rendement fixe).
    const r0 = (1 - S_L0) / BETA0;
    const beta = ((1 - omega) - fuite * ext) / r0;   // seuls les profits restés en France
    // Travail fait par l'IA, en heures équivalentes de 2025 (milliards).
    const h_ia = (q_e - 1) * e_ecran * h * HEURES_AN / 1000;
    const kwh_t = kwh * (1 - baisse) ** (annee - 2025);
    const twh_ia = h_ia * kwh_t;
    const gw = twh_ia / (8.76 * UTILISATION);        // GW de puissance de site
    const capital_ia = gw * EUR_PAR_GW;              // milliards d'euros, valeur à neuf
    const cout_ia = gw * COUT_AN_PAR_GW;             // milliards d'euros par an
    // Coût par heure : ne dépend pas du volume (kWh x coût du kWh fourni).
    const cout_h = kwh_t * COUT_AN_PAR_GW / (8.76 * UTILISATION);   // euros par heure

    const ligne = {
      scenario: nom, annee, prod_ecran: q_e,
      prix_ecran: p_e, emploi_ecran: e_ecran, emploi_main: e_main,
      part_emploi_ecran: e_ecran / emploi, chomage,
      part_salaires: omega, heures: h, pib_reel,
      conso_reelle, tension: tension ? 1 : 0,
      capital_revenu: beta, heures_ia_mds: h_ia, twh_ia,
      capital_ia_mds: capital_ia, cout_ia_mds_an: cout_ia,
      cout_par_heure: cout_h, embauches_jeunes: embauches,
      part_fuite: fuite * ext, attente,
      part_ia: q_e === 1 ? 0.0 : (1 - 1 / q_e) / (1 - 1 / gain),
      va_ecran: v_e, part_dep_ecran: sig_e, depense: d,
    };
    // Rythme de réallocation : baisse de l'emploi écran, en points de l'emploi total.
    ligne.realloc_pts = prec === null ? 0.0 : 100 * (prec.emploi_ecran - e_ecran) / emploi;
    lignes.push(ligne);
    prec = ligne;
  }

  const base = lignes[0];
  for (const l of lignes) {            // indices 2025 = 100
    l.pib_reel_i = 100 * l.pib_reel / base.pib_reel;
    l.conso_reelle_i = 100 * l.conso_reelle / base.conso_reelle;
    l.depense_i = 100 * l.depense / base.depense;
  }
  return lignes;
}

// Quatre scénarios possibles : deux axes croisés, gain x3 partout.
//   vitesse : lent (moitié en 2035, 10 -> 90 % en 20 ans) ou rapide (2029, 5 ans)
//   partage : partagés (prix après 2 ans, en entier, pas de fuite)
//             ou captés (après 10 ans, la moitié seulement du gain, 25 % de fuite)
// Le fil rouge du livre est « lent, captés » (les valeurs par défaut de scenario()).
export const LENT = { gain: 3, milieu: 2035, duree: 20 };
export const RAPIDE = { gain: 3, milieu: 2029, duree: 5 };
export const PARTAGES = { retard: 2, theta: 1.0, fuite: 0.0 };
export const CAPTES = { retard: 10, theta: 0.5, fuite: 0.25 };
export const FIL_ROUGE = { ...LENT, ...CAPTES };
export const FUTURS = [
  ["sans IA", { sans_ia: true }],
  ["lent, partagés", { ...LENT, ...PARTAGES }],
  ["lent, captés", FIL_ROUGE],
  ["rapide, partagés", { ...RAPIDE, ...PARTAGES }],
  ["rapide, captés", { ...RAPIDE, ...CAPTES }],
];
// Que peut faire l'État ? Trois leviers appliqués à « lent, captés », un par un puis ensemble.
//   concurrence : les prix suivent plus vite (R 10 -> 5) et en entier (theta 0,5 -> 1)
//   partage du travail : un cinquième des gains en temps libre (eta = 0,2)
//   redistribution : 30 % des profits en plus rendus aux ménages (tau = 0,3)
export const CONCURRENCE = { retard: 5, theta: 1.0 };
export const LEVIERS = [
  ["lent, captés", FIL_ROUGE],
  ["lent, captés + partage du travail", { ...FIL_ROUGE, eta: 0.2 }],
  ["lent, captés + redistribution", { ...FIL_ROUGE, tau: 0.3 }],
  ["lent, captés + pause raccourcie seule", { ...FIL_ROUGE, retard: 5 }],
  ["lent, captés + concurrence (pause raccourcie, prix entiers)", { ...FIL_ROUGE, ...CONCURRENCE }],
  ["lent, captés + les trois leviers", { ...FIL_ROUGE, ...CONCURRENCE, eta: 0.2, tau: 0.3 }],
];
// Test des amortisseurs (dernière colonne du tableau des quatre scénarios).
export const KAPPA_AMORTI = 5;
export const SCENARIOS = [...FUTURS, ...LEVIERS.slice(1)];

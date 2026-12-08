// Vérifie que modele.js reproduit les sorties du script Python
// (manuscrit/data/modele_ia_scenarios.csv, écrites avec 4 décimales).
// Lancer depuis la racine du dépôt : node site/modele/test_modele.mjs
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { scenario, SCENARIOS, CONSTANTES } from "./modele.js";

const CSV = fileURLToPath(new URL("../../manuscrit/data/modele_ia_scenarios.csv", import.meta.url));
const TOL = 6e-5;   // le CSV arrondit à 4 décimales (écart max 5e-5), plus une marge

// Lecture CSV avec champs entre guillemets (csv.writer de Python : "a, b", "" pour ").
function lireLigne(ligne) {
  const champs = [];
  let i = 0;
  while (i <= ligne.length) {
    let champ = "";
    if (ligne[i] === '"') {
      i++;
      while (i < ligne.length) {
        if (ligne[i] === '"') {
          if (ligne[i + 1] === '"') { champ += '"'; i += 2; continue; }
          i++; break;
        }
        champ += ligne[i++];
      }
      if (i < ligne.length && ligne[i] !== ",") throw new Error(`CSV mal formé : ${ligne}`);
    } else {
      while (i < ligne.length && ligne[i] !== ",") champ += ligne[i++];
    }
    champs.push(champ);
    i++;   // saute la virgule
  }
  return champs;
}

const lignes = readFileSync(CSV, "utf8").split("\n")
  .filter((l) => l.length > 0 && !l.startsWith("#"))
  .map(lireLigne);
const [entete, ...donnees] = lignes;

const erreurs = [];
let comparaisons = 0;

// Mêmes scénarios des deux côtés.
const nomsCsv = new Set(donnees.map((r) => r[0]));
const nomsJs = new Set(SCENARIOS.map(([n]) => n));
for (const n of nomsJs) if (!nomsCsv.has(n)) erreurs.push(`scénario absent du CSV : ${n}`);
for (const n of nomsCsv) if (!nomsJs.has(n)) erreurs.push(`scénario absent de SCENARIOS : ${n}`);
if (nomsJs.size !== SCENARIOS.length) erreurs.push("noms de scénarios en double dans SCENARIOS");

// Comparaison colonne par colonne.
const cache = new Map();
for (const [nom, p] of SCENARIOS) cache.set(nom, scenario(nom, p));
for (const r of donnees) {
  const ls = cache.get(r[0]);
  if (!ls) continue;
  const annee = Number(r[1]);
  const l = ls.find((x) => x.annee === annee);
  if (!l) { erreurs.push(`${r[0]} ${annee} : année absente`); continue; }
  for (let j = 2; j < entete.length; j++) {
    const col = entete[j];
    const attendu = Number(r[j]);
    const obtenu = l[col];
    comparaisons++;
    if (typeof obtenu !== "number" || !(Math.abs(obtenu - attendu) <= TOL)) {
      erreurs.push(`${r[0]} ${annee} ${col} : js=${obtenu} csv=${r[j]}`);
    }
  }
}
const attenduLignes = SCENARIOS.length * 26;
if (donnees.length !== attenduLignes) erreurs.push(`${donnees.length} lignes dans le CSV, ${attenduLignes} attendues`);

// Test : sans IA, le chômage reste à son niveau de 2025 toutes les années.
for (const l of scenario("sans IA", { sans_ia: true })) {
  if (!(Math.abs(l.chomage - CONSTANTES.CHOMAGE0) < 1e-9)) {
    erreurs.push(`sans IA ${l.annee} : chomage=${l.chomage} != ${CONSTANTES.CHOMAGE0}`);
  }
}

console.log(`${SCENARIOS.length} scénarios, ${donnees.length} lignes, ${comparaisons} valeurs comparées (tolérance ${TOL}).`);
if (erreurs.length) {
  console.log(`ÉCHEC : ${erreurs.length} écarts. Premiers :`);
  for (const e of erreurs.slice(0, 20)) console.log("  " + e);
  process.exit(1);
}
console.log("OK : modele.js reproduit modele_ia.py.");

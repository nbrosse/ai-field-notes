# 03 — Un modèle simple : l'IA, l'emploi devant un écran et le turnover

## La question

Comment l'IA va-t-elle transformer le travail devant un écran, qui représente environ la moitié des emplois en France ? Et surtout : les personnes qui feront ce travail demain seront-elles les mêmes qu'aujourd'hui ?

Les modèles progressent si vite que les études empiriques sont dépassées presque dès leur publication. Plutôt que d'empiler des résultats, je prends un modèle très simple, avec quelques paramètres clés, que l'on peut recaler à mesure que les données arrivent.

## Le choix de départ : ce n'est pas le coût du calcul qui limite

Le coût des tokens baisse si vite qu'il ne freine plus grand-chose. La contrainte qui reste est **le temps humain de vérification** : quelqu'un doit juger si le résultat de l'IA est bon. Ce temps dépend de l'expertise de la personne. On retrouve la distinction de la note 01 entre produire, vérifier et comprendre : quand la production devient presque gratuite, la vérification devient le facteur rare.

## Le modèle : cinq paramètres

| paramètre | sens |
|---|---|
| **t₅₀** | année où l'IA fait de façon fiable la moitié des tâches « écran » |
| **τ** | retard de diffusion dans les organisations, en années |
| **v** | temps de vérification d'une tâche faite par l'IA, en fraction du temps qu'il faut pour la faire soi-même |
| **ε** | élasticité de la demande : quand le prix du service baisse, la demande augmente-t-elle beaucoup ? |
| **s** | part des travailleurs actuels capables de piloter l'IA, c'est-à-dire de vérifier son travail |

**1. Capacité.** a(t) est la part des tâches que l'IA prend en charge. Elle suit une courbe en S et entre dans les organisations avec un retard τ :

  a(t) = 1 / (1 + e^{−(t − τ − t₅₀)/2})

**2. Productivité.** Une personne fait elle-même la part 1 − a des tâches et vérifie la part a :

  P = 1 / ((1 − a) + v·a)

Même avec une IA parfaite (a = 1), la productivité plafonne à 1/v. L'expertise, qui fait baisser v, fixe ce plafond.

**3. Emploi.** Le prix du service baisse comme 1/P et la demande réagit avec l'élasticité ε :

  L = L₀ · P^(ε−1)

Si ε < 1, l'emploi baisse ; si ε > 1, il augmente. Le cas ε = 1 est la frontière.

**4. Qui garde le poste.** Parmi les postes restants, une part a consiste à piloter l'IA, et seuls les travailleurs « pilotes » (part s des titulaires) peuvent les occuper. Les autres postes, (1 − a)·L, restent accessibles à tous. Les pilotes occupent d'abord les postes de pilotage, puis les postes classiques. Il en sort deux flux :
- les **titulaires qui partent**, soit parce que leur poste disparaît, soit parce qu'ils ne savent pas piloter l'IA ;
- les **recrues pilotes** : de nouvelles personnes embauchées quand les pilotes en place ne suffisent plus.

Point de départ : L₀ ≈ 14 millions d'emplois « strictement devant un écran » en France, soit environ 47 % de l'emploi (voir `articles/societe-de-services`, section « La main et l'écran »).

## Quatre scénarios

Les paramètres sont **choisis pour illustrer**, pas estimés. Résultats en 2035 :

| scénario (t₅₀, τ, v, ε, s) | a | P | emplois | titulaires partis | recrues pilotes |
|---|---|---|---|---|---|
| central (2030, 2, 0,2, 0,5, 0,4) | 0,82 | 2,9 | 8,2 M | 6,9 M | 1,1 M |
| demande élastique (2030, 2, 0,2, **1,2**, 0,4) | 0,82 | 2,9 | **17,3 M** | **5,2 M** | **8,6 M** |
| rapide (2028, 1, 0,1, 0,5, 0,4) | 0,95 | 7,0 | 5,3 M | 8,7 M | 0 |
| lent (2034, 4, 0,3, 0,7, 0,4) | 0,18 | 1,1 | 13,4 M | 0,6 M | 0 |

## Ce qu'on en retire

- **Un solde net positif peut cacher un turnover massif.** Dans le scénario « demande élastique », l'emploi augmente de 14 à 17 millions, mais 5 millions de titulaires partent et 8,6 millions de personnes nouvelles entrent. Le taux de chômage seul ne verrait presque rien. C'est l'intuition de départ, formalisée : ce ne sont pas les mêmes personnes.
- **Deux paramètres décident de presque tout.** ε décide du sens de l'effet sur l'emploi, et s de l'ampleur du renouvellement. La vitesse des modèles agit surtout sur t₅₀ : elle décide *quand*, beaucoup moins *combien*.
- **Le plafond 1/v fait de l'expertise la ressource rare.** Plus la vérification est rapide, plus le gain est grand, et ce gain revient à ceux qui savent vérifier.

## Ce qu'on peut mesurer, même quand l'IA va vite

- **t₅₀** : la durée des tâches que les modèles réussissent (mesures de METR), qui double tous les quelques mois. Ce paramètre se met à jour tout seul.
- **v** : des chronométrages sur des tâches réelles, y compris les miennes.
- **ε** : l'historique des métiers déjà automatisés (comptabilité, traduction, saisie).
- **s** : des enquêtes sur l'usage de l'IA au travail, ou un test de vérification.

## Limites

- Un seul bloc « écran », homogène. En réalité, a, v et ε varient fortement d'un métier à l'autre.
- Pas de dynamique : s est fixe, alors qu'on peut former des gens. La vraie question est de savoir si s monte plus vite que a.
- Les titulaires qui partent ne sont pas suivis : vont-ils vers les métiers manuels, au chômage, à la retraite ?
- Le travail créé par l'IA (nouvelles tâches, nouveaux métiers) n'est compté qu'à travers ε.

## Pistes

- Faire varier ε et s sur une grille pour situer les points de bascule.
- Rendre s dynamique : s(t) monte avec la formation, et l'on compare sa vitesse à celle de a(t).
- Découper le bloc écran en quelques métiers (ISCO à 1 chiffre), avec les scores d'exposition de l'OIT déjà présents dans `articles/societe-de-services/data/`.

## Le script

```python
import math

L0 = 14.0  # millions d'emplois "strictement devant un écran", France

def run(t50, tau, v, eps, s, w=2.0, annees=(2026, 2028, 2030, 2032, 2035)):
    for y in annees:
        a = 1 / (1 + math.exp(-((y - tau) - t50) / w))  # part des tâches faites par l'IA
        P = 1 / ((1 - a) + v * a)                          # productivité par personne
        L = L0 * P ** (eps - 1)                            # emploi
        pilotes, classiques = a * L, (1 - a) * L
        S, U = s * L0, (1 - s) * L0                        # titulaires pilotes / autres
        k1 = min(pilotes, S)                               # pilotes en poste de pilotage
        k2 = min(classiques, (S - k1) + U)                 # le reste sur les postes classiques
        print(f"{y} a={a:.2f} P={P:.1f} emplois={L:.1f}M "
              f"titulaires_partis={L0 - k1 - k2:.1f}M recrues_pilotes={max(0, pilotes - S):.1f}M")

scenarios = {
    "central":           (2030, 2, 0.2, 0.5, 0.4),
    "demande élastique": (2030, 2, 0.2, 1.2, 0.4),
    "rapide":            (2028, 1, 0.1, 0.5, 0.4),
    "lent":              (2034, 4, 0.3, 0.7, 0.4),
}
for nom, p in scenarios.items():
    print(nom, p)
    run(*p)
```

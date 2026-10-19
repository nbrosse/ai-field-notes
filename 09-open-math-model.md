# 09 — Réagir à Open Math Model

*Lu le 17 oct. 2026 : [openmathmodel.org](https://www.openmathmodel.org/),
[initiative](https://openmathmodel.org/initiative/). Lié aux axes D (institutions) et
E (consolidation).*

## Ce que c'est

Initiative de la **SAIR Foundation** (cofondée par Terence Tao), annoncée sur son blog
le 18 sept. 2026. Encore en phase de lancement : aucun modèle entraîné, pas de dates,
recherche de partenaires (calcul, financement).

Trois briques :

| brique | contenu | statut |
|---|---|---|
| **Modèles ouverts** | poids et code sous licence ouverte, méthodes d'entraînement publiées, évaluations reproductibles | promis |
| **Open Math OS** | plateforme de travail par équipe : machine cloud avec Lean + Mathlib, SageMath, PARI/GP, LaTeX ; modèles open-weight (Kimi, DeepSeek, GLM, Nemotron) ; « Ultramath », des agents qui explorent plusieurs approches et rendent leurs résultats à un humain | sur candidature |
| **Gouvernance des données** | la communauté possède ses données ; entraînement seulement avec consentement explicite ; règles publiques | promis |

Phrase clé : *« Mathematics is built in the open. Its tools should be too. »*

## Mon diagnostic : complémentaire

L'intuition est juste, avec une nuance.

- **Ce qu'ils couvrent** : qui contrôle les **modèles** et les **données
  d'entraînement**, et un **environnement de travail**. C'est la réponse au scénario
  pessimiste de 04 pour la couche « modèles ».
- **Ce qu'ils ne couvrent pas** : un **registre public des résultats**, c'est-à-dire
  ce qui a été essayé, ce qui est prouvé, par quelle revue, ce qui reste ouvert. Le
  mot « data » désigne chez eux les données d'entraînement, pas une base de
  connaissances.
- **Tension** : dans Open Math OS, les projets sont **privés par défaut**. Le travail
  des agents reste dans l'équipe, comme aujourd'hui dans les trois preuves de KLS, où
  les routes échouées ne sont pas publiées.
- **Le goulot qu'ils déplacent sans le traiter** : Ultramath « rend ses résultats pour
  revue humaine ». C'est exactement la thèse du dossier : la production devient bon
  marché, la revue humaine devient rare. Rien n'indique comment un statut est gagné
  ni comment une revue reste liée au texte qu'elle a lu.

## La carte des couches

| couche | question | qui |
|---|---|---|
| Modèle | qui contrôle l'IA ? | Open Math Model |
| Environnement de travail | où travaillent humains et agents ? | Open Math OS |
| **Registre de recherche** | qu'est-ce qui a été essayé, prouvé, revu, et par qui ? | Human–AI Mathematics (conjecture search) |
| **Carte du savoir** | comment les résultats s'organisent et se consolident ? | cartographie-mathematiques (en projet) |
| Certificat formel | est-ce vrai ? | Lean / Mathlib |

Ouvrir les modèles ne suffit pas à ouvrir la science : il faut aussi ouvrir le
**registre** de ce que les modèles produisent et de la façon dont c'est vérifié.

## Précautions

- Juger sur une page d'accueil un projet qui a un mois : rester constructif,
  formuler en « complément », pas en « manque ».
- Tao cofonde SAIR et est la référence principale de 02 : une réaction bienveillante
  sert aussi le billet pivot.
- Le format de Human–AI Mathematics pourrait tourner dans Open Math OS (Lean
  préinstallé, agents multiples) : c'est une offre de collaboration, pas une
  concurrence.

## Comment réagir

Par ordre d'efficacité :

1. **Zulip SAIR**, canal Open Math Model : message court qui propose la couche
   registre, avec le manuscrit KLS comme exemple. C'est là que se discutent les
   priorités.
2. **Candidature d'équipe** sur Open Math OS : tester une conjecture search dans leur
   environnement. Donnée concrète, et éventuellement matière à un billet Mesurer.
3. **Note LinkedIn sans billet** (format prévu par la ligne éditoriale), entre deux
   billets. Brouillon :

```text
SAIR's Open Math Model wants mathematicians, not a few labs, to control the AI models they use: open weights, open training methods, community governance of data. I think that is the right fight.

It leaves one layer open. Open Math OS lets agents explore many approaches and hand their findings to a person for review. As production gets cheap, that review becomes the scarce resource, and the record of it matters: what was tried, what failed, what was checked, by whom, against which exact text.

That record is what we are building with Human–AI Mathematics. On the KLS conjecture, three proofs were rebuilt and reviewed by agents, each statement showing how its status was earned. No person has read them yet, which is exactly the gap.

Open models and an open record of results look complementary to me. I would be glad to try our format inside Open Math OS.

https://openmathmodel.org
```

4. Dans le **billet pivot** (06), section 5 : une phrase sur Open Math Model comme
   exemple d'infrastructure publique pour la couche modèles, et sur ce qui manque
   encore pour la couche vérification.

## À vérifier

- [ ] Lire le billet de Tao du 18 sept. 2026 (pas trouvé en accès direct).
- [ ] Organisation GitHub de SAIR : un dépôt de résultats ou de projets publics ?
- [ ] Ce qu'Ultramath conserve exactement des tentatives et des revues.

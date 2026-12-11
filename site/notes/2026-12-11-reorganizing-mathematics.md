---
title: "Reorganizing mathematics when proofs become cheap"
author: "Nicolas Brosse"
date: 2026-12-11
description: "The social organization of mathematics rests on the scarcity of proofs. If AI makes them cheap, what should replace the paper, the journal and the referee?"
categories: [science, mathematics, research]
citation:
  id: brosse2026reorganizing
  container-title: "AI Field Notes"
---

::: {.callout-note appearance="simple"}
## In short

Mathematics turns proofs into credit, and credit into careers, on the assumption that **a proof is rare and costly, and therefore a good signal**. AI breaks that assumption: the scarce resource becomes expert human attention. The reorganization I would propose: **unbundle what the paper and the journal used to bundle, attach credit to each function, and make those who consume verification pay for it.**
:::

## The chain, and where the scarcity moves

| link | today | what AI changes |
|---|---|---|
| **Producing** | small teams, alphabetical authorship, little equipment | the cost of a candidate proof falls toward zero |
| **Depositing** | arXiv fixes priority | volume explodes; arXiv now caps new submissions per submitter |
| **Certifying** | the referee: unpaid, anonymous, one to two years | becomes the bottleneck |
| **Selecting** | a handful of general journals (*Annals*, *Acta*, *JAMS*, *Inventiones*, *Publ. IHÉS*) act as the compact signal | the only signal that is hard to automate, so it risks concentrating further |
| **Accepting** | talks, simplifications, reviews: the community *digests* the result | slow and human, cannot be optimized by the authors |
| **Training** | the thesis problem is a vehicle for learning | if a machine solves it, the vehicle disappears |

The strain is already visible. Six probability and statistics journals [paused submissions](https://www.edpsciences.org/en/news-highlights/3058-esaim-probability-and-statistics-takes-action-to-address-increasing-manuscript-submissions) for three weeks in October 2026, citing AI-driven volume. A [survey of 152 arXiv papers](https://proofsandprompts.com/2026/10/16/on-ai-statements-in-mathematics-papers/) found that about a third used AI for the mathematics and more than half carried no AI statement. In October, the KLS conjecture was proved three times by three teams within days, with almost nothing shared along the way ([account](https://human-ai-mathematics.github.io/kls-conjecture-search/)). Terence Tao [puts it](https://arxiv.org/abs/2608.16753) this way: community acceptance is “slow and human”, and the referees who provide it do so “voluntarily and largely without credit”.

## Seven changes

1. **The statement, not the paper, as the basic unit.** Each claim carries its status (conjectured, proved, refuted, proved but not yet reviewed), its evidence, its dependencies and its attribution. The paper remains, as the narrative around these claims.
2. **Name the checks instead of saying “verified”.** Formal correctness (a proof assistant), faithfulness of the formal statement (a person who signs), the informal argument (a referee), novelty (a literature audit), exposition (a digestion or a talk). **The burden falls on the submitter**: whoever submits at volume, or with heavy AI help, first provides what can be automated, and human attention comes after, for faithfulness and significance. Not Lean everywhere, which would favor the fields that are easy to formalize.
3. **Refereeing as recognized, funded work.** Citable reports with a persistent identifier, counted in evaluations; a recognized role of certified verifier; and **verification capacity financed by those who generate volume**. Today the labs produce and the community checks for free: an externality to internalize. The [AGMAI guidelines](https://agmai.org/general-sep29/) already ask labs to publish unsolved attempts and their selection procedure.
4. **Journals as overlays for significance and exposition.** Correctness is certified upstream; the journal selects what matters and why, and digestion becomes publishable research. Prestige reattaches to significance and clarity rather than to having produced a proof.
5. **Credit by role, evaluation by reading.** A taxonomy of contributions adapted to mathematics (question, statement, route, proof, formalization, verification, exposition, maintenance), keeping alphabetical order; evaluation on three to five chosen contributions with a narrative. The Harvard [summit report](https://cmsa.fas.harvard.edu/media/2026/10/Summit-on-Math-Research-in-the-Age-of-AI.pdf) points the same way.
6. **A shared record of attempts.** Citable route reports (routes tried, obstacles, refutations), a common exchange format between platforms, and a priority rule: credit goes to a deposit with its evidence, not to a press release. This is what our [conjecture search](https://human-ai-mathematics.github.io/conjecture-search/proposal.html) tries; the point is to turn tools into a norm.
7. **Training and autonomy.** A thesis judged on understanding, exposition and the ability to ask questions; formalization as a basic skill; public access to models and compute for academics; arXiv, zbMATH, Mathlib and LMFDB funded as public equipment, like a telescope.

## What I would not do

- **Ban AI**: unenforceable, and it pushes people not to disclose.
- **Replace human referees with AI**: verification then becomes one machine agreeing with another, as argued in [*Is understanding still necessary?*](2026-11-16-is-understanding-still-necessary.md). The [Leiden Declaration](https://leidendeclaration.ai/), endorsed by the IMU, keeps responsibility with human authors.
- **Build one more platform monopoly**: better a federation around shared records.

The risks are real: labels nobody reads, a bias toward formalizable fields, labels gamed as soon as they count, and certification concentrating where prestige already is. **Hence light, tooled labels, and verification funded outside the large centers too.**

The scheme is not specific to mathematics: in the experimental sciences, replication plays the role of verification, and the same question arises of who pays for it.

## Open questions

- Who funds refereeing once it becomes the bottleneck, and how is the levy on labs set without capturing the journals?
- Can a certified overlay acquire the prestige of the top journals, or will prestige stay where it is?
- How do you assess a doctoral student when the result is no longer a signal?
- Will mathematics come to resemble the laboratory sciences, with large collaborations and roles, or the reverse?

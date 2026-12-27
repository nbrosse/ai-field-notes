---
title: "When proofs are cheap, what is worth proving?"
author: "Nicolas Brosse"
date: 2026-12-24
description: "If machines can produce proofs and check them, who decides which questions deserve the effort, and on what grounds?"
image: ../card-worth-proving.png
image-alt: "Proving is largely done by agents; checking is done by machines, and a person signs the statement; choosing what is worth proving is left to people, whose time is the scarce resource."
categories: [science, mathematics, research]
citation:
  id: brosse2026worthproving
  container-title: "AI Field Notes"
---

::: {.callout-note appearance="simple"}
## In short

AI makes proofs cheaper to produce and to check, but it does not say which ones matter. The scarce resource becomes the time people have to understand the results. **The question to ask of a result, and of a research program, is who wants to understand the answer and what they will do with it.** Checking can be left largely to machines, provided a person answers for the statement; choosing cannot.
:::

## Proving, checking, choosing

| step | when proofs are costly | when proofs are cheap |
|---|---|---|
| **Proving** | the bottleneck, and what earns credit | largely done by agents, except on the hardest problems |
| **Checking** | a referee reads the proof | a proof assistant or several agents, and a person who signs the statement |
| **Choosing** | mostly implicit: no one spends two years on a question they find pointless | has to become explicit, because effort no longer filters anything |

The last line is the one that changes most. The cost of a proof was also a filter: it forced mathematicians to choose their questions carefully. If that cost falls, the filter disappears with it.

The strain is already visible. Since [October 2026](https://blog.arxiv.org/2026/10/01/updated-rate-limit-policy), arXiv limits each submitter to two submissions a month. The same month, *ESAIM: Probability and Statistics* [suspended new submissions for three weeks](https://www.edpsciences.org/en/news-highlights/3058-esaim-probability-and-statistics-takes-action-to-address-increasing-manuscript-submissions), citing a rise in volume driven largely by AI. Such measures limit the flow without saying what should be in it.

## An example

Take a known inequality. Left running overnight, an agent extends it to a wider class of functions, improves a constant and adds twenty variants. Every proof is correct, and the introduction explains convincingly why the result matters. Should it be published? Nothing in the text answers that question, because the text would look the same if nobody cared. **What is missing is not in the paper: it is a reader.**

## Certification as an entry condition

A paper should reach a human referee only once its proof has been certified, by a proof assistant such as Lean where the field allows it, or else by several agents built on different models, with public reports. The second route is weaker, since agents can share the same blind spots.

Neither route is enough alone. Lean guarantees that a proof is correct, not that the formal statement captures the intended question. **A person therefore has to sign the statement and answer for it**; otherwise verification becomes one machine agreeing with another (see [“Is understanding still necessary?”](2026-11-16-is-understanding-still-necessary.md)). And if certification is required, the tools must be open to all, or the rule will shut out those who cannot pay for them.

The referee can then concentrate on the question that machines do not settle: whether the result is worth other people's time.

## What makes a result worth it

Interest is hard to judge, and harder still when a machine can write a good case for anything. Three signs are more reliable than the introduction of the paper:

1. **An existing question**: people were already asking it before the answer arrived.
2. **A use within mathematics**: the result unlocks or simplifies something else.
3. **A commitment**: someone undertakes to understand it and to explain it to others.

A result with none of the three may well be true, but it can wait.

## Sharing the compute

The same criterion applies earlier, when deciding what to search for. By default the choice belongs to those who own the compute, and an AI lab has good reasons to prefer famous problems. Compute for mathematics could instead be allocated like telescope time, in three shares:

- **Programs chosen by the community**, funded in stages and stopped when nothing moves.
- **Small free allocations** for individual researchers, because committees miss strange ideas.
- **A share reserved for explanation**: simplifying proofs, writing surveys, teaching the results.

The total should follow what people can absorb rather than what machines can produce. More compute can be bought; the attention of the mathematicians who would read the results is much harder to increase.

## What this could miss

Number theory was long considered useless before it became the basis of modern cryptography. A criterion of usefulness would have ruled it out. This one would not, because **it asks for a curious person, not for an application**, and the free allocations exist for that person. It would still miss some results whose value only appears later. That loss is easier to accept when proofs are cheap: a question set aside today can be taken up again the day someone needs the answer.

## Open questions

- Who allocates the compute, and how can the choice avoid following fashion?
- What happens if AI labs keep most of the means, and with them the choice of questions?
- If an AI can understand a result and use it in our place, does the result still need a human reader?

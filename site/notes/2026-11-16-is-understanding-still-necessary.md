---
title: "Is understanding still necessary?"
author: "Nicolas Brosse"
date: 2026-11-16
description: "Does scientific progress still require humans to understand what they discover? Producing, verifying and understanding no longer necessarily go together."
image: https://nbrosse.github.io/ai-field-notes/card-understanding.png
image-alt: "Three steps that AI pulls apart: producing a result, verifying it, understanding it. Understanding may come later, or never. A lack of understanding is tolerable; a lack of verification is not."
categories: [science, mathematics]
citation:
  id: brosse2026understanding
  container-title: "AI Field Notes"
---

::: {.callout-note appearance="simple"}
## In short

AI separates three things that used to go together: producing a result, verifying it, understanding it. **A lack of understanding is tolerable; a lack of verification is not.** But independent verification needs someone who understands what is being checked. So understanding is not necessary for every result, but it remains necessary **somewhere in the system**.
:::

## Producing, verifying, understanding

| level | molecule | mathematics |
|---|---|---|
| **Producing** | an AI proposes a promising molecule | an agent writes a proof |
| **Verifying** | independent experiments show that it works | a proof assistant accepts the proof |
| **Understanding** | researchers explain the mechanism | someone knows *why* it is true and what difference it makes |

Many discoveries already came before their explanation, but AI can pull these levels much further apart. Mathematics is the limiting case: a formal proof can be checked mechanically without anyone understanding it. “Verified but not understood” becomes possible there in its purest form.

## We already rely on what we don't understand

No scientist understands everything their work rests on: a biologist uses physics they have not mastered, a mathematician cites a theorem whose proof they have never read. Knowledge is already collective, held together by trust in experts, journals and protocols. But **“no one understands everything” does not imply “no one needs to understand”**. The first describes how understanding is spread among people; the second would remove it from the system altogether.

## What understanding is for

1. **Detecting errors**: noticing the wrong question, the badly formalized statement, the result that is true but not about what we thought.
2. **Transferring**: adapting a result to a neighboring situation.
3. **Choosing the questions**: knowing which problems are worth the effort.
4. **Passing it on**: teaching and explaining, which also reveal gaps.

Not every result needs all four. A drug can be used before its mechanism is known. These functions operate at the level of the system, not of each result.

## Where I draw the line

Not knowing *why* a result works is one thing; having no independent way of knowing *whether* it works is another. And verification cannot be fully separated from understanding: someone has to know what the statement claims, whether the formalization captures it, what the protocol actually tests. **Without understanding, verification becomes one machine agreeing with another**, and the choice of problems drifts toward what is easy to produce or to evaluate automatically.

## Understanding later, or never

Understanding could become a *consequence* of progress rather than a *precondition*: accept the verified result, use it, explain it later. The risk is that “later” never comes, as results pile up faster than anyone can absorb them. Deferred understanding is a real option only if the traces, the intermediate steps and people with time to go back to them are preserved. And AI can produce explanations that are convincing without being right: the four functions above are a better test than the feeling of having understood.

Terence Tao describes the same shift in mathematics. AI has driven “the cost of idea generation down to almost zero”, he [says](https://the-decoder.com/terence-tao-says-ai-drives-idea-generation-cost-to-near-zero-but-shifts-the-bottleneck-to-verification); now “we have to verify them, evaluate them.” For centuries, **science was limited by our capacity to understand; it could become limited by our capacity to verify**, and to govern knowledge we no longer fully understand.

## Open questions

- Is verification by an agent a verification, or an intermediate level between producing and verifying?
- How much understanding must a field keep to preserve independent verification, and can it be measured?
- How can we tell a useful explanation from one that is merely convincing?

---
title: "Is understanding still necessary?"
date: 2026-11-16
description: "Does scientific progress still require humans to understand what they discover? Producing, verifying and understanding no longer necessarily go together."
categories: [science, mathematics]
---

## The question

Does scientific progress still require humans to understand what they discover?

My intuition is that human understanding may no longer be a necessary condition of every advance. But the answer depends on a distinction between three things that, until now, have mostly gone together.

## Producing, verifying, understanding

| level | molecule | mathematics |
|---|---|---|
| **Producing** | an AI proposes a promising molecule | an agent writes a proof |
| **Verifying** | independent experiments show that it works | a proof assistant accepts the proof, or an independent review |
| **Understanding** | researchers explain the mechanism | someone knows *why* it is true and what difference it makes |

Historically, these levels were closely linked, even though many discoveries came before their theoretical explanation. AI can separate them much further.

Mathematics is the limiting case. A formal proof can be checked mechanically, by a small trusted kernel, without anyone understanding it. In the experimental sciences, verification itself still requires a protocol designed and interpreted by people. Mathematics is therefore the field where “verified but not understood” becomes possible in its purest form, and where the question arises most sharply.

## We already work without understanding everything

No scientist today understands all the knowledge their work rests on. A biologist uses physics they have not mastered; a researcher relies on statistical methods whose subtleties they do not always know; a mathematician cites a theorem whose proof they have never read. Science rests on trust distributed among experts, publications, institutions and protocols. Knowledge is already collective rather than individual.

AI could push this logic much further: we would depend not only on knowledge produced by other people, but on knowledge produced by systems that no one fully understands.

But “no one understands everything” does not imply “no human understanding is needed”. The first statement describes how understanding is spread among people; the second would remove it from the system altogether. Getting from one to the other takes an argument.

## What understanding is for

To decide whether understanding is still necessary, we have to ask what it is for. At least four functions:

1. **Detecting errors.** Someone who understands why a result holds notices when it cannot be right: a consequence that contradicts known cases, a hypothesis that seems too weak for the conclusion. Mechanical verification checks the steps; understanding spots the wrong question, the badly formalized statement, the result that is true but is not about what we thought.
2. **Transferring.** Understanding makes it possible to adapt a result to a neighboring situation. A fact that is verified but not understood can only be reused as is.
3. **Choosing the questions.** Knowing which problems are worth the effort, and which results matter, requires a picture of how things fit together. Without it, effort drifts toward what is easy to produce or easy to evaluate automatically.
4. **Passing it on.** Teaching, explaining and synthesizing require understanding, and they also produce it: explaining a result often reveals gaps and new connections.

Not all of these functions are needed for every result. A drug that works can be used before its mechanism is known; one can rely on a lemma without anyone having an intuition for it. These functions operate at the level of the system, not of each element.

## Where I draw the line

**A lack of understanding is tolerable; a lack of verification is not.** Not knowing why a result works is one thing. Having no independent way of knowing *whether* it works is another.

If AIs produce knowledge that only other AIs can evaluate, very robust mechanisms are needed to keep errors from spreading through the whole scientific system. The difficulty might no longer be to make each discovery intelligible, but to build an infrastructure of trust able to vouch for knowledge that exceeds what any one person understands.

Yet verification cannot be entirely separated from understanding. Independent verification requires someone who understands what they are checking: what the statement claims, whether the formalization captures it, what the protocol actually tests. If understanding disappears from the system, verification loses its independence and becomes one machine agreeing with another. And the choice of problems deteriorates, because no one holds the picture that makes some questions better than others anymore.

My position is therefore: **understanding is not necessary for every result, but it remains necessary somewhere in the system.** The open question is: how much, where, and who pays for it.

## Understanding as a consequence, or understanding deferred indefinitely

There is a tempting reversal. Why wait to understand a phenomenon before exploiting a discovery whose validity can be rigorously checked? Understanding could become a *consequence* of progress rather than a *precondition*: we accept the result, use it, and the explanation comes later, perhaps with the help of AI, by comparing proofs, building examples, spelling out the steps.

The risk is that this “later” never comes. Results pile up faster than anyone can absorb them, each one verified, none understood, and the promise of a future explanation is renewed indefinitely. Deferred understanding is a real option only if something keeps it possible: the traces, the intermediate steps, people who have the time to go back to them. Otherwise, “we will understand later” is a polite way of saying that we will not understand.

A related danger: AI can also produce explanations that are convincing without being right. An explanation that gives the feeling of understanding is not the same as an explanation that makes it possible to detect errors, transfer or teach. The four functions above are a better test than the feeling.

## The underlying question

Underneath lies an old question: does science aim to understand the world, or to produce reliable knowledge that lets us predict it and act on it? The two aims have long gone together. They could now begin to diverge.

If an AI predicts a phenomenon perfectly and no one can explain why, have we understood the world better, or simply gained power over it? I do not think I can settle this here, but the question can be put sharply: for centuries, science was limited by our capacity to understand; it could become limited by our capacity to verify, organize and govern knowledge that we no longer fully understand.

Terence Tao makes a similar point: when proofs go from scarce to abundant, judgment about what to believe and what to formalize becomes scarce, and a filter is only as good as the person who holds it. *(Read his texts directly before quoting.)* That judgment is a form of understanding, and it is human time.

## Open questions

- Is verification by an agent a verification, or an intermediate level between producing and verifying?
- How much understanding must a field keep to preserve independent verification? Can it be measured?
- What must be preserved for deferred understanding to remain possible?
- How can we tell a useful explanation from one that is merely convincing?

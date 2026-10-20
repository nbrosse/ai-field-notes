# 02 — Is understanding still necessary?

## The question

Does scientific progress still require that humans understand what they discover?

My intuition is that human understanding may no longer be a necessary condition for every advance. But the answer depends on separating three things that have usually travelled together.

## Produce, verify, understand

| level | molecule | mathematics |
|---|---|---|
| **Produce** | an AI proposes a promising molecule | an agent writes a proof |
| **Verify** | independent experiments show that it works | a proof assistant accepts the proof, or an independent review does |
| **Understand** | researchers explain the mechanism | a person knows *why* it is true and what it changes |

Historically these levels were closely linked, although many discoveries came before their theoretical explanation. AI can pull them apart much further.

Mathematics is the limit case. A formal proof can be checked mechanically, by a small trusted kernel, without anyone understanding it. In experimental science, verification itself still requires a protocol designed and interpreted by people. So mathematics is where "verified but not understood" becomes possible in its purest form, and where the question can be asked most cleanly.

## We already work without understanding everything

No scientist today understands all the knowledge their work relies on. A biologist uses physics they have not mastered; a researcher relies on statistical methods whose subtleties they do not always know; a mathematician cites a theorem whose proof they have never read. Science rests on distributed trust between experts, publications, institutions and protocols. Knowledge is already collective rather than individual.

AI could push this logic much further: we would depend not only on knowledge produced by other people, but on knowledge produced by systems that no one fully understands.

But "no one understands everything" does not imply "no human understanding is needed". The first describes how understanding is divided among people; the second would remove it from the system altogether. The step from one to the other needs an argument.

## What understanding does

To decide whether understanding is still necessary, it helps to ask what it is for. At least four functions:

1. **Detecting errors.** Someone who understands why a result holds notices when it cannot be right: a consequence that contradicts known cases, a hypothesis that seems too weak for the conclusion. Mechanical checking verifies the steps; understanding catches the wrong question, the misformalised statement, the result that is true but not about what we thought.
2. **Transferring.** Understanding is what allows a result to be adapted to a neighbouring situation. A verified fact without understanding is reusable only as it stands.
3. **Choosing questions.** Knowing which problems are worth working on, and which results matter, depends on a picture of how things fit together. Without it, effort drifts towards what is easy to produce or easy to evaluate automatically.
4. **Transmitting.** Teaching, explaining and synthesising require understanding, and they also produce it: explaining a result often reveals gaps and new connections.

Not all of these are needed for every result. A drug that works can be used before its mechanism is known; a lemma can be relied on without anyone having a feel for it. The functions apply at the level of the system, not of each item.

## Where I draw the line

**Lack of understanding is tolerable; lack of verification is not.** Not knowing why a result works is one thing. Having no independent means of knowing *whether* it works is another.

If AIs produce knowledge that only other AIs can evaluate, we need very robust mechanisms to keep errors from spreading through the whole scientific system. The difficulty may no longer be to make each discovery intelligible, but to build an infrastructure of trust that can guarantee knowledge beyond any individual's understanding.

Yet verification is not entirely separable from understanding. An independent check needs someone who understands what is being checked: what the statement claims, whether the formalisation captures it, what the protocol actually tests. If understanding disappears from the system, verification loses its independence and becomes one machine agreeing with another. And the choice of problems degrades, because nobody holds the picture that makes some questions better than others.

So my position is: **understanding is not necessary for each result, but it remains necessary somewhere in the system.** The open question is how much, where, and who pays for it (see note 01).

## Understanding as a consequence, or understanding indefinitely deferred

There is an attractive reversal. Why wait to understand a phenomenon before exploiting a discovery whose validity can be rigorously checked? Understanding could become a *consequence* of progress rather than a *precondition*: we accept the result, use it, and the explanation comes later, perhaps with AI's help, comparing proofs, building examples, making steps explicit.

The risk is that "later" never comes. Results accumulate faster than anyone can absorb them, each one verified, none understood, and the promise of a future explanation is renewed indefinitely. Deferred understanding is only a real option if something keeps it possible: the traces, the intermediate steps, the people with time to go back. Otherwise "we will understand it later" is a polite way of saying we will not.

A related danger: AI can also produce explanations that are persuasive without being right. An explanation that makes us feel we understand is not the same as one that lets us detect errors, transfer or teach. The four functions above are a better test than the feeling.

## The background question

Underneath lies an old question: does science aim to understand the world, or to produce reliable knowledge that lets us predict and act on it? The two aims have long gone together. They may now start to diverge.

If an AI predicts a phenomenon perfectly and no one can explain why, have we understood anything more about the world, or simply gained more power over it? I do not think this can be settled here, but it can be stated sharply: for centuries science was limited by our capacity to understand; it may become limited by our capacity to verify, organise and govern knowledge we no longer fully understand.

Terence Tao makes a related point: as proofs move from scarcity to abundance, the judgement about what to believe and what to formalise becomes scarce, and a filter is only as good as the person holding it. *(Read his texts directly before citing.)* That judgement is a form of understanding, and it is human time.

## Open questions

- Is verification by an agent verification, or an intermediate level between producing and verifying?
- How much understanding must a field keep to retain independent verification? Can that be measured?
- What should be preserved so that deferred understanding stays possible?
- How do we tell a useful explanation from a merely persuasive one?

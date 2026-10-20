# 04 — Who gets the credit? Priority, reward and AI agents

*Case study: my own project, [human-ai-mathematics](https://github.com/human-ai-mathematics), where AI agents work on open conjectures and humans certify the results.*

## The question

Science rewards being first. Whoever writes down and proves a result before anyone else gets the credit, and credit is what turns into positions, grants and prizes. There is a lot of ego in this, and it often looks petty.

When AI agents can produce proofs, reductions and counterexamples in hours, what does "being first" still mean? And if I want mathematicians to work with agents, what do I offer them in return?

## Priority is an institution, not only ego

It is tempting to dismiss the priority race as vanity. But it does a job. Merton described the priority disputes that run through the history of science (*Priorities in Scientific Discovery*, 1957), and economists of science later explained what the rule achieves (Dasgupta and David, *Toward a new economics of science*, 1994):

- **It pays for disclosure.** A result in a drawer earns nothing. Credit only goes to whoever publishes, so the rule turns private work into public knowledge, and fast.
- **It signals ability.** A proved theorem shows that its author can prove theorems. Hiring committees, funding agencies and promotion boards rely on that signal because they cannot judge everything themselves.
- **It converts ego into a public good.** The desire for recognition is the fuel; the open literature is what society gets in exchange.

So the problem is not that scientists have egos. The problem is that the rule solved a specific scarcity, and that scarcity is moving.

## What agents break

| what priority did | what happens with agents |
|---|---|
| pay for disclosure | producing and disclosing cost almost nothing; what is scarce is verification and attention (note 03) |
| signal ability | a theorem no longer shows that a person can prove it, only that they ran an agent on it |
| attribute a result | credit splits: who asked the question, who launched the agent, which model, who checked, who understood |
| reward the first | the race becomes a race for compute, won by whoever has the most of it or announces loudest |

The old disputes are not going away; they are getting stranger. In October 2025, researchers at OpenAI announced that GPT-5 had "solved" several Erdős problems listed as open. Thomas Bloom, who maintains erdosproblems.com, pointed out that "open" on his site only meant he did not know of a solution: the model had found existing papers that solved them. Finding forgotten literature is useful. But the episode was a priority dispute, fought on behalf of a machine, about results that already had human authors.

## My case: what I am actually asking for

In human-ai-mathematics, agents search the papers of colleagues in my lab for open questions, work on them, and write up what they find. A result counts as proved only when it is certified, ideally by a named human. In practice, I write to the mathematician who posed the question: here is what the agents found on your conjecture, would you check it?

Seen from their side, this is not an obvious offer.

- **Certifying is refereeing**, the least rewarded job in science: unpaid, mostly anonymous, and here not even requested.
- **The risk is asymmetric.** If they put their name on a wrong result produced by agents, they lose. If it is right, the visible credit goes to "AI agents, supervised by Nicolas Brosse".
- **It is their question.** An unsolicited message that partly settles your conjecture can read as a gift, as a scoop, or as someone harvesting the open problems of the lab. The framing matters a great deal.
- **The pleasure is gone.** Many mathematicians do mathematics to understand things themselves. If the agents found the proof, what remains is checking it, which is the least enjoyable part. Some will say no for that reason alone, and that is legitimate.

So the honest question is: which mathematician would agree to this, and why?

## Who would say yes

There is no single incentive, but there are several profiles.

1. **The one who needs the result.** In statistics and machine learning, a conjecture is often a tool: someone needs a property to hold to justify an algorithm. For them, the reward is using the result, not owning it. This is where applied mathematics differs from pure mathematics, and where I think the first collaborations will happen.
2. **The senior, secure and curious.** Tenured people with nothing to lose in career terms and an interest in the experiment, as with Polymath or Tao's Equational Theories Project. They are rare, but they make the format legitimate for everyone else.
3. **The PhD student or postdoc.** Certifying is a way into a topic and a co-authored paper. They need the classical currency most, and they are also the most exposed if work done with agents ends up valued less.
4. **The one who receives a gift.** A correction to a remark, a counterexample, a proof of a special case, offered with no strings attached. Hagstrom described science as a gift economy (*The Scientific Community*, 1965): you give results to the community and receive recognition in return. A gift creates goodwill, not obligation.

## What can be offered now

During the transition, careers are still evaluated by papers. No one can switch currency alone: a young researcher who spends a year certifying agent output, with nothing on their CV, is making a sacrifice, not a choice. It is a coordination problem. The realistic answer is to **pay in the old currency while recording the new roles**:

- **Authorship by default.** Whoever certifies a result and brings understanding to it co-signs the paper that comes out of it. Journals and arXiv do not accept AI systems as authors, so all formal credit goes to humans. That is a strong incentive, and also a tension worth stating openly: the humans get credit for work they did not do, in exchange for responsibility they do take.
- **Named roles.** The CRediT taxonomy, a standard many journals already use, lists contributions such as *Conceptualization* (posing the question) and *Validation* (checking the results). The template already records who certified what; it could say it in CRediT's vocabulary, so that the record is legible outside the project.
- **A small, bounded ask.** Certify one lemma, not a dossier. Let agents review first, so a human only sees what survived. Say in advance how long it should take.
- **Reverse the request.** Not "please check our work", but "here is something useful for your research; shall we write it up together?"

## What should change in the long run

If verification and attention are what is scarce, they are what should be rewarded:

- **posing good questions**, which agents need and cannot yet choose well;
- **verifying**, which note 01 suggests could be rewarded with prizes as results are now;
- **understanding and explaining**, which note 02 argues must remain somewhere in the system even if no single result needs it;
- **curating**, deciding what is the same as what, what matters and what is wrong.

None of this is new. Referees, editors, textbook writers and the people who maintain Mathlib already do it, and they are poorly rewarded. What changes is the proportion: when proving gets cheap, these jobs stop being side work and become most of the work. An institution that keeps rewarding only the first proof will keep rewarding whoever runs the most agents.

## My position in this

I am the person launching the agents. If the project works, I benefit from the credit system I am describing. It would be dishonest to write this note without saying so. The least I can do is make the record of who did what complete and public, and make sure that the humans who certify get more out of it than I do.

## Open questions

- Does priority disappear, or does it move upstream, to whoever asks the question first?
- Will a result obtained with agents count for less on a CV? If so, co-authorship is a weaker incentive than it looks.
- Should someone who certifies a wrong result lose credit, as an author of a wrong paper does today?
- Who certifies when the agents are better than every available human on a question?
- Does the pleasure of doing mathematics need protecting, and by whom?

## References

- R. K. Merton, "Priorities in Scientific Discovery: A Chapter in the Sociology of Science", *American Sociological Review* 22(6), 1957.
- W. O. Hagstrom, *The Scientific Community*, Basic Books, 1965.
- P. Dasgupta and P. A. David, "Toward a new economics of science", *Research Policy* 23(5), 487–521, 1994.
- CRediT, Contributor Roles Taxonomy, ANSI/NISO Z39.104-2022: [credit.niso.org](https://credit.niso.org/).
- On the Erdős problems episode: [TechCrunch, 19 October 2025](https://techcrunch.com/2025/10/19/openais-embarrassing-math/); [The Decoder](https://the-decoder.com/leading-openai-researcher-announced-a-gpt-5-math-breakthrough-that-never-happened/).
- T. Tao et al., "The Equational Theories Project: Advancing Collaborative Mathematical Research at Scale", [arXiv:2512.07087](https://arxiv.org/abs/2512.07087).

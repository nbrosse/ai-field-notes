# 01 — What we pay for when we fund mathematics, and two futures

*The historical material comes from a chatbot-assisted survey: dates and figures below must be checked against primary sources before publication.*

## The question

What, concretely, do we buy when we fund mathematics?

Mathematics needs little equipment and a great deal of protected human time. Funding it has always meant paying salaries, doctoral students and postdocs, teaching releases, visitors, seminars and travel; more recently, some computing and software engineering. That particularity shapes most of the discipline's sociology, and it gives a useful lens for asking what AI changes.

## Three centuries in one lens: funded research time

**Patronage (around 1700).** The research mathematician in the modern sense barely exists. Euler does not hold a university post with a teaching load and a grant; he enters a European market of savants run by courts and academies, moving from Saint Petersburg to Frederick II's Berlin and back. Monarchies pay because they need navigation, astronomy, cartography, artillery, fortification and taxation. The dependence is personal: funding hangs on a king, a minister, the politics of a court.

The same century invents two mechanisms that look strikingly modern. The **prize**: in 1714 the British Parliament promises up to £20,000 for a method to find longitude at sea, paying for a result after the fact. And the **public project**, such as the mapping of France.

**The profession (1820–1900).** The sequence *savant → patron → occasional publication* becomes *studies → doctorate → university post → teaching → research → papers → promotion → students*. The German university invents the research seminar; at Göttingen, Felix Klein uses the Prussian administration and industrial patrons to build an international centre around Hilbert. The mechanism is already cumulative: prestige brings good hires, students, money, new posts, more prestige.

**Philanthropy and pure time (1920s–1930s).** The Rockefeller Foundation funds fellowships, travel and institutes (Göttingen, the Institut Henri Poincaré). It does not order a theorem; it funds an ecosystem likely to produce good theorems. In 1930 the Institute for Advanced Study is founded with a gift from Louis Bamberger and Caroline Bamberger Fuld, and Flexner's idea is radical: select excellent researchers, remove teaching and administration as far as possible, and give them time. Economically, the IAS is a machine for producing one thing: high-quality cognitive time.

The same decade shows that this capital can move. In 1933 a large part of German mathematics emigrates, and the centre of gravity of the discipline moves with the people.

**The state (1945–1970).** The Office of Naval Research (1946) and then the NSF (1950) fund a great deal of open, fundamental research, with peer evaluation. Part of the golden age of American pure mathematics is paid for by the national-security state, on an insurance logic: since no one knows in advance which mathematics will be useful, funding a strong community is a technological hedge. Number theory, the classic example of useless mathematics, later becomes the basis of cryptography. In France, the CNRS (1939) creates permanent research posts.

**The project economy (1970 to today).** Military funding of basic research recedes; budgets turn out to be cyclical. From the 1990s and especially after 2000, a growing share of resources goes through competitive calls: the researcher becomes an academic entrepreneur who must regularly write a programme, make it legible, assemble a team and convince a panel. The ERC (2007) adds a European market of prestige; the Simons Foundation brings back, in professional form, something of the eighteenth century: a private fortune paying for the time and institutions of mathematicians.

## Mechanisms pile up

None of these mechanisms replaced the previous ones. They were stacked.

| mechanism | what is actually paid for | example | what AI may change *(hypothesis)* |
|---|---|---|---|
| Patronage | a person | Euler | little: one pays for judgement |
| Permanent post | decades of time | professor, CNRS | time shifts from producing towards reading and choosing |
| Prize | a result, after the fact | Longitude Prize | most exposed: results get cheap, especially when checking is easy |
| Contract | a mission | military research | partly executable by agents |
| Grant | a proposed project | NSF, ANR, ERC | writing no longer filters; evaluation becomes the bottleneck |
| Foundation | people, programmes | Rockefeller, Simons | already funds compute and software |
| Institute | a community brought together | IHP, IAS | concentrated human attention, precisely what becomes scarce |
| Training | future researchers | doctorates | training people able to check and to judge |

AI will most likely add a layer rather than remove one.

## Three permanent questions

Read this way, the great institutional invention of the history of mathematics is not the academy, the university, the CNRS or the grant. It is **funded research time**: someone pays so that a person does not have to do anything else for a while. And most of the social history of mathematics since 1700 answers three questions:

- Who gets that time?
- Who decides they deserve it?
- How far does the one who pays decide what it is spent on?

The differences between Frederick II's court, Göttingen in 1900, the ONR in 1950, the CNRS, the ERC and the Simons Foundation lie in how they answer them.

## A new phase: mathematics becomes less capital-light

For most of its history the mathematician's main tools were very cheap: paper, blackboard, library, colleagues. A growing part of the work now involves three infrastructures: large-scale computing, proof assistants and AI models. These cost money, engineering and maintenance. Foundations already fund research software posts and computing programmes. If the trend continues, parts of the discipline will need capital in a way they never did.

This matters for the three questions. When the scarce input was a person's time, a modest salary bought it. When part of the work requires models, data and compute, the question of who pays starts to include who owns the tools.

## Two futures, as ends of a gradient

**Equipped and open.** Public institutions have the budgets, infrastructure, AI tools and skills to use the transformation. They keep exploring fundamental questions where economic incentives are weak or horizons long, coordinate effort, and produce an open base of knowledge that the private sector then turns into applications. AI strengthens the complementarity between public research and private innovation.

**Drift to the private.** Institutions lack the means. Companies with the best models, data, compute and talent build their own knowledge bases and graphs, continuously enriched by AI. They stop merely exploiting academic research and develop their own scientific production, at a speed and scale academia cannot match. The centre of gravity moves, and a growing share of scientific knowledge becomes proprietary. The risk is not only that public research progresses more slowly, but that it loses the ability to set the directions of science.

This framing is not new; the compute gap between industry and academia is well documented. What I want to add is a criterion for where a given field sits between the two ends.

**The decisive variable is who holds the capacity to verify.** Producing faster is not the deepest risk. If only companies have the systems able to evaluate a piece of knowledge (to check a proof at scale, to reproduce a result, to tell what has been tried and failed), they also become its judges. That is a deeper concentration than the privatisation of publications or databases: one can work around a paywall, not around the absence of any independent means of checking.

Seen this way, the future is not binary. A field can have open models and closed verification, or open publications and verification that only one actor can afford. The question to ask of each field, and each institution, is: who could check this result, independently, if they wanted to?

The 1933 episode is a reminder that this kind of shift can be fast. Mathematical capital then was people; it moved with them. Today it is also people (who increasingly have attractive private options), and in addition models, data and compute.

## A concrete instance of the open path: Open Math Model

The SAIR Foundation's Open Math Model initiative, announced in September 2026, is an attempt at the open end of the gradient. It promises open-weight models with published training methods and reproducible evaluations; a shared working environment (Open Math OS) with Lean and Mathlib, computer algebra systems and agents that explore several approaches and hand their findings to a person; and community governance of training data, used only with explicit consent. Its motto: *"Mathematics is built in the open. Its tools should be too."* At the time of writing, no model has been trained and the project is looking for compute and funding partners.

It addresses the model layer: who controls the AI. It leaves another layer open. Nothing yet describes a public record of results (what was tried, what was proved, by which review, what remains open), and projects in the working environment are private by default. The bottleneck is also displaced rather than handled: agents "return their results for human review", which is exactly the point where human time becomes scarce. Opening the models does not by itself open the science; the record of what the models produce, and of how it was checked, needs to be open too.

## The counter-argument

The history itself gives the strongest objection. For much of fundamental mathematics, the scarce resource will probably remain what Frederick II, Rockefeller, Flexner, the CNRS and the ERC were all buying: an excellent person with months or years to think about a hard problem. The technology changes; the basic cognitive economy much less.

The honest formulation is therefore partial. Scarcity shifts, mainly where production is already automatable, from producing results to reading, checking and choosing them. Public funding has always bought protected time; the new question is whether it will buy **protected time to verify and judge**, and the open infrastructure that makes this possible.

## Open questions

- Where exactly does the frontier lie between fields where production becomes cheap and fields where long individual thought stays the bottleneck?
- Should prizes reward verification rather than results?
- Can a public institution hold verification capacity without matching private compute, for instance through formal proof, which is cheap to check even when expensive to produce?
- Who funds the record of results, the layer that neither open models nor publications provide?

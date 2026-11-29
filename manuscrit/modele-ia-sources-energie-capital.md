# AI energy and capital: sourced orders of magnitude (for France 2025-2050 model)

Compiled 2026-11-25. Grades: **A** = primary source page read (via fetch); **B** = secondary summary / search snippet of the primary; **C** = weak, unverified, or from memory.

## 1. World data-centre electricity

| Quantity | Value | Source | Grade | Note |
|---|---|---|---|---|
| DC electricity 2024 | ~415 TWh, ~1.5% of world electricity | IEA (2025), *Energy and AI*, ch. "Energy demand from AI", https://www.iea.org/reports/energy-and-ai/energy-demand-from-ai | A | |
| DC electricity 2030 (Base Case) | ~945 TWh, "just under 3%" | same | A | ~+15%/yr 2024-30 |
| DC electricity 2035 | Base ~1,200 TWh (B); Lift-Off >1,700 TWh (4.4%); High Efficiency ~970 TWh (2.6%); Headwinds ~700 TWh (<2%) | same | A (cases), B (Base 2035) | Base 2035 implied by "Lift-Off ~45% above Base" |
| Accelerated (AI) servers | ~+30%/yr in Base Case; ~half of net DC demand increase to 2030 | same | A | |
| AI servers share 2024 | ~15% of DC electricity (~24% of server electricity) | Scientific American summary of IEA 2025, https://scientificamerican.com/article/ai-will-drive-doubling-of-data-center-energy-demand-by-2030 | B | Servers are ~60% of DC electricity |
| DC electricity 2025 | 485 TWh (+17% in 2025); AI-focused DCs +50% | IEA (Apr 2026), *Key Questions on Energy and AI*, exec. summary, https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary ; press release 16 Apr 2026 https://www.iea.org/news/data-centre-electricity-use-surged-in-2025-even-with-tightening-bottlenecks-driving-a-scramble-for-solutions | A | Central path unchanged vs 2025 report |
| DC electricity 2030 (2026 update) | ~950 TWh (~3%); AI-focused DC demand x3 2025-2030 | same | A | |
| Efficiency trend | Energy per AI task fell "at least 10x per year" recently; reasoning/video/agentic tasks use "hundreds to thousands of times" more energy than a simple text query | same | A | Key for the per-hour-equivalent range |

## 2. France

| Quantity | Value | Source | Grade | Note |
|---|---|---|---|---|
| Total electricity consumption 2025 | 451 TWh (weather/calendar-corrected, mainland), +0.4% vs 2024 | RTE (2026), *Bilan électrique 2025*, https://assets.rte-france.com/prod/public/2026-02/Bilan-electrique-2025-principaux-resultats.pdf | B | Production 547.5 TWh; net exports 92.3 TWh |
| DC consumption 2024 | 4-5 TWh dedicated sites; 5-10 TWh incl. in-house server rooms (1-2%) | RTE (Dec 2025), *Bilan prévisionnel 2025*, as reported by jechange.fr https://www.jechange.fr/energie/electricite/news/datacenters-850-mw-8000-mw-consommation-5-a-7-millions-logements ; RTE PDF https://assets.rte-france.com/prod/public/2025-12/2025-12-16-bilan-previsionnel-principaux-resultats-2025.pdf | B | Other estimates ~10 TWh (ADEME, 352 sites) |
| RTE projection DC | 2030: 10-15 TWh; 2035: 21-32 TWh (30% vs 60% of connection requests realised) | same | B | Avg. utilisation of connected capacity ~20% at 2030 |
| RTE projection, earlier | 2030: 15-20 TWh; 2035: 23-28 TWh | RTE (2023), *Bilan prévisionnel 2023*, ch. 2 https://assets.rte-france.com/prod/public/2023-11/Bilan-previsionnel-2023-chapitre2-consommation.pdf | B | |
| RTE total demand | 2035: ~505 TWh (slow decarb.) to ~580 TWh (fast) | RTE BP2025 via Banque des Territoires https://www.banquedesterritoires.fr/la-france-doit-donner-la-priorite-lelectricite-pour-saffranchir-des-importations-denergies-fossiles | B | |
| ADEME prospective | 2035 trend: ~105 TWh for French uses, of which ~36.7 TWh located in France (x3.7); 2060: from /2 to x7 across 5 scenarios | ADEME (6 Jan 2026), prospective DC 2024-2060, via Connaissance des Énergies https://www.connaissancedesenergies.org/data-centers-en-france-quelle-consommation-delectricite-venir | B | |
| Grid requests | ~30 GW transmission access rights end-2025, ~14 GW for DCs; govt (Jan 2026): 28.6 GW sought, 5.8 GW secured | AFP via Connaissance des Énergies (Jun 2026) https://www.connaissancedesenergies.org/afp/en-france-larrivee-denormes-centres-de-donnees-bouscule-les-territoires-260612 | B | |
| Primary energy 2024 | 2,577 TWh (≈9.3 EJ) → **≈135 GJ/cap** (68.6 M inhabitants) | SDES (Mar 2026), *Bilan énergétique de la France pour 2024*, https://www.statistiques.developpement-durable.gouv.fr/bilan-energetique-de-la-france-pour-2024 | B (value), own calc (per cap) | |
| Final energy 2024 (energy uses) | 1,499 TWh (≈5.4 EJ) → **≈79 GJ/cap** | same | B | Electricity ~26% of final |
| Electricity per capita | 451 TWh / 68.6 M ≈ 6.6 MWh ≈ 24 GJ/cap | own calc | — | |

## 3. Energy per unit of AI work

| Quantity | Value | Source | Grade | Note |
|---|---|---|---|---|
| Gemini median text prompt | 0.24 Wh, 0.03 gCO2e, 0.26 mL water (May 2025); 33x energy reduction in 1 year | Elsworth et al. / Google (Aug 2025), arXiv 2508.15734, https://arxiv.org/abs/2508.15734 ; blog https://cloud.google.com/blog/products/infrastructure/measuring-the-environmental-impact-of-ai-inference | B | Full-stack incl. idle & overhead; accelerators 58%; token count not disclosed |
| GPT-4o typical query | ~0.3 Wh (~500 output tokens); ~2.5 Wh for 10k-token input; ~40 Wh for 100k input | You, Epoch AI (Feb 2025), "How much energy does ChatGPT use?", https://epoch.ai/gradient-updates/how-much-energy-does-chatgpt-use | B | Long-input figures as relayed by Couch (2026) |
| ChatGPT average query | ~0.34 Wh | Altman, blog "The Gentle Singularity" (Jun 2025) | C | Average, not median; unverified |
| Task-specific vs generative | Generative multi-purpose models orders of magnitude costlier per 1,000 inferences than task-specific models | Luccioni, Jernite, Strubell (2024), "Power Hungry Processing", FAccT'24, https://arxiv.org/abs/2311.16863 | B | Old hardware/models; no single Wh figure retained |
| Coding-agent session (Claude Code) | Median ~41 Wh/session (~590k tokens, 24 requests, mostly cache reads); assumed ~390 Wh/M input, ~1,950 Wh/M output, ~39 Wh/M cache read | S. Couch (Jan 2026), "Electricity use of AI coding agents", https://www.simonpcouch.com/blog/2026-01-20-cc-impact/ | A (page read) but method = napkin math → treat as C | Snippets of an earlier version cite 0.6 kWh median (0.25-1.2 kWh) for heavy sub-agent sessions |
| Agentic workflow | 50-500 Wh for 5-50 frontier calls; ~459 Wh for 100k-token Opus session (A. Masley calculator) | blog estimates via search (skepticalscience.com, 2026) | C | |
| Agentic vs linear | ~4.3x energy per goal | arXiv 2605.22883 (May 2026), "Energy per Successful Goal" | B | Small benchmark |

### Derived: kWh per hour-equivalent of human screen work done by AI (2025-26 technology)

Assumptions (explicit, own construction):

| Case | What 1 h of human screen work becomes | Energy | kWh / h-eq |
|---|---|---|---|
| Low | Chat-assist style: ~10-20 simple prompts at 0.24-0.3 Wh | 3-6 Wh | **~0.005** |
| Central | 1-3 agent sessions of Couch-median type (~0.6 M tokens each, mostly cached, ~41 Wh), plus retries/verification | 40-150 Wh | **~0.1** |
| High | Reasoning-heavy, multi-agent, long context, low cache hit, failed attempts (0.25-1.2 kWh sessions) | 0.5-2 kWh | **~1** |

**Caveat.** The central case rests on Couch's napkin estimate (C), and above all on an unsourced equivalence: "1-3 agent sessions = 1 hour of human work". That equivalence is the model's free parameter, not a measured fact.

Scaling to the model's 21 bn screen-hours/year (100% substitution, 2025-26 efficiency): low ~0.1 TWh, central ~2 TWh, high ~21 TWh, i.e. 0.02% / 0.5% / 5% of French 2025 consumption (451 TWh). The high case is about RTE's low 2035 DC projection (21 TWh). For comparison, a human's own screen equipment (laptop + monitor) is ~0.03-0.1 kWh/h (C, own estimate). Trends pull both ways: per-task efficiency x10/yr (IEA 2026) against more tokens per task (reasoning, agents).

## 4. Capital cost

| Quantity | Value | Source | Grade | Note |
|---|---|---|---|---|
| Capex per GW IT (all in) | ~$37.9 bn/GW: servers 21.2, facility 11.4, network 4.9, land 0.2, utility works 0.2; opex ~$0.9 bn/yr (energy 0.59); TCO ~$8.5 bn/yr per GW | Michael & Cottier, Epoch AI (14 May 2026), "Servers account for 60% of the TCO of a 1 GW AI data center", https://epoch.ai/data-insights/ai-datacenter-cost-breakdown | A | GB200 NVL72, PUE 1.14, util. 71%, IT life 5 yr, facility 14 yr; per GW of *facility* power ~$30 bn |
| Nvidia estimate | $50-60 bn/GW (incl. land, power, building, compute); Nvidia content ~$18 bn (Hopper) → ~$25 bn (Blackwell) → ~$40 bn+ (Rubin) per GW | J. Huang statements 2025-26, via 247wallst / tikr / stocktwits, e.g. https://247wallst.com/investing/2026/09/24/nvidias-ceo-says-a-1-gigawatt-ai-factory-rents-for-50-billion-a-year-as-much-as-it-costs-to-build/ | B/C | Vendor figure, upper bound |
| Analyst estimate | ~$35 bn/GW | Bernstein, via Investing.com "How much does a GW of data center capacity actually cost" https://www.investing.com/news/stock-market-news/how-much-does-a-gw-of-data-center-capacity-actually-cost-4314046 | B | |
| Lambda breakdown | power plant $2-3 bn, facility $10-15 bn, servers $35-45 bn per GW | via fourweekmba.com (secondhand) | C | |
| Frontier DC 2030 | Leading single DC ~2 M chips, ~$200 bn, ~9 GW by June 2030 | Epoch AI (Apr 2025), via TechCrunch https://techcrunch.com/2025/04/24/within-six-years-building-the-leading-ai-data-center-may-cost-200b | B | |
| Hyperscaler capex 2025 | >$400 bn (top 5 tech firms); ~$410 bn (4 hyperscalers, FT) | IEA (Apr 2026) exec. summary (above); Tom's Hardware/FT https://www.tomshardware.com/tech-industry/big-tech/big-techs-ai-spending-plans-reach-725-billion | A / B | |
| Hyperscaler capex 2026 | ~$700-725 bn (MSFT ~190, GOOGL 180-190, AMZN ~200, META 125-145), +~75% | same; IEA *Powering AI* (2026): ">$700 bn" | B | Q1-2026 guidance; Q3 revisions not checked. 2027 >$1 tn (Evercore, BofA) |
| Global DC investment 2024 | ~$0.5 tn | IEA (2025) *Energy and AI* | C | From memory, not re-verified |
| France: AI Action Summit (Feb 2025) | €109 bn private investment announced "by 2031": incl. UAE/MGX 1 GW campus €30-50 bn, Brookfield €20 bn, Fluidstack €10 bn (1 GW), Digital Realty >€5 bn, Prologis €3.5 bn (400 MW) | Élysée (11 Feb 2025), https://www.elysee.fr/emmanuel-macron/2025/02/11/faire-de-la-france-une-puissance-de-lia ; Maddyness https://www.maddyness.com/2025/02/10/ia-ce-que-contient-le-plan-a-109-milliards-deuros-annonce-par-emmanuel-macron/ | B | |
| France: second wave | +€93 bn announced in 2026 (giga DCs, Hauts-de-France) | AFP via Connaissance des Énergies (Jun 2026), link above | B | |
| France: materialised | **No source found** quantifying € actually spent or MW commissioned; best proxy 5.8 GW "secured" (site + connection commitment) of 28.6 GW sought; colocation ~850 MW end-2025 (Rexecode) | AFP (Jun 2026); Rexecode via jechange.fr | B | Announced ≠ built |

Derived capital needed (own calc, Epoch $38 bn/GW IT, 71% util.): 1 GW IT ≈ 1.14 GW facility ≈ 7 TWh/yr. Central 0.1 kWh/h-eq → 21 bn h needs ~2 TWh/yr ≈ 0.3 GW ≈ $11 bn. Servers alone, renewed every ~5 yr: 0.3 × 21.2 / 5 ≈ $1.3 bn/yr (corrected: an earlier version divided the whole capex by 5). The better measure is the annual TCO: 0.3 × 8.5 ≈ $2.5 bn/yr. High (1 kWh/h-eq) ≈ 3 GW ≈ $110 bn; low ≈ 0.015 GW ≈ $0.6 bn.

**Energy is a small part of the cost.** Energy is ~7% of the TCO (0.59 of 8.5 $ bn/yr per GW); servers ~60%. The constraint is capital and grid connection, not the price of electricity.

### Cost per hour-equivalent (used in `scripts/modele_ia.py`)

Model constants: utilisation u = 0.5 (between Epoch's 71% for an AI site and RTE's ~20% of connected capacity in 2030); kWh "at the meter" (PUE included); PUE 1.14; 1.13 $/€.
- Investment per GW of *facility* power: 37.9 / 1.14 / 1.13 ≈ **€29 bn** (the code previously used €35 bn).
- Annual TCO per GW of facility power: 8.5 / 1.14 / 1.13 ≈ **€6.6 bn/yr**.
- Cost per kWh delivered: 6.6 bn € / (8,760 h × 0.5 × 1 GW) ≈ €1.5/kWh, so **cost per hour-eq = kWh/h × 1.5 €** : low ~€0.008, central ~**€0.15**, high ~€1.5, against a loaded labour cost of ~€40/h (C, to check). This does not depend on volume. Prices charged today are higher (vendor margins), which is part of the "leak" below.
- Trend: the model lowers kWh/h by 10%/yr net (assumption; IEA observes ≥10× per year per task, but tasks get heavier). Sensitivity 0-30%/yr.

### Two distinctions to keep

- **French uses ≠ sited in France.** ADEME: ~105 TWh for French uses in 2035, of which ~36.7 TWh located in France. The model's TWh are French *uses*; comparing them to RTE's 451 TWh assumes the compute is in France.
- **Flows ≠ stocks.** The €109 bn (and +€93 bn) are gross announced investment flows over ~6 years; servers (~60% of capex) last ~5 years. The net stock will never reach these amounts, so the ratios to national wealth below are upper bounds. And much of this capital belongs to foreign investors (MGX, Brookfield, US hyperscalers), so it may not enter French national wealth at all.

## 5. Foreign share of AI gains (parameter `fuite`)

| Quantity | Value | Source | Grade | Note |
|---|---|---|---|---|
| Imports, telecom/computer/information services | €30.7 bn (2024), €32.7 bn (2025); balance −5.3 / −7.2 | Banque de France, *Balance des paiements 2025* (Jul 2026), pp. 51-54, https://www.banque-france.fr/system/files/2026-07/BDP2025_web.pdf | A | Deficit widening (−4.1 in 2023). Flows routed via Ireland (7.4 vs 2.4 € bn from US directly, 2023) |
| Imports, charges for use of IP (licences) | €15.2 bn (2024), €15.7 bn (2025); balance +3.9 | same | A | Profits of US subsidiaries in France are FDI income, not imports |
| Cloud market share, Europe 2024 | Amazon + Microsoft + Google ≈ 70%; European providers 15% (29% in 2017); market €61 bn | Synergy Research, https://srgresearch.com/articles/european-cloud-providers-local-market-share-now-holds-steady-at-15 | A | |
| French firms' cloud and software spend going to US vendors | ~83% (€54 bn of €66 bn) | Asterès for Cigref (Apr 2025), https://asteres.fr/site/wp-content/uploads/2025/05/Etude-Asteres-La-dependance-technologique-aux-services-de-cloud-et-logiciels-americains-avril-2025.pdf | A (method fragile: 6 CIO interviews) | SMEs: ~37% non-European (B) |
| EUR/USD 2026 | ~1.136 average Aug-Nov 2026 (1.094-1.170) | ECB reference rates, https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-usd.en.html | A (average computed, not official) | Model uses 1.13 |

**Bounding `fuite` (judgment).** The leak applies to the *extra profits* from AI, not to AI spending. Most of the productivity gain stays with user firms; part flows back to vendors through pricing power. Low 0.10 (competition lowers AI prices), central **0.25**, high 0.50 (oligopolistic vendors capture the rent: spending share ≈ 0.8 × half of the gain).

## 6. France national wealth

| Quantity | Value | Source | Grade | Note |
|---|---|---|---|---|
| Patrimoine économique national, end 2025 | **€20,196 bn** (+1.2%); ≈ **8.3 years of net domestic product** | INSEE Première n°2135 (12 Nov 2026), Bonomo, Makhzoum, Lattaud, "Le patrimoine économique national en 2025", https://www.insee.fr/fr/statistiques/9111734 | A | |
| Non-financial assets end 2025 | €20,292 bn: housing 6,045; other buildings & civil eng. 2,830; built land 7,032; machinery & equipment 831; inventories 713; other produced (incl. IP, software) 907; other non-produced 1,934 | same | A | AI capital mostly falls in machinery/equipment + buildings + IP |
| End 2024 | €19,559 bn (first estimate, IP n°2081, Nov 2025), revised growth +3.1% | INSEE https://www.insee.fr/fr/statistiques/8661938 | B | |
| Households | ~8.5 years of net disposable income (end 2025); 76.5% of national wealth (end 2024) | INSEE IP 2135; Banque de France Bulletin 261/1 | A / B | |
| Comparisons (own calc) | €109 bn = 0.54% of national wealth = 13% of the machinery & equipment stock; €202 bn (109+93) = 1.0% / 24% | — | — | |

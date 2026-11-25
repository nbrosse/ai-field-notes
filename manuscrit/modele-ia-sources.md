# Parameters, sourced: two-sector AI shock model (France)

Compiled 2026-11-25. Reliability: **A** = read in the primary source (or its official abstract); **B** = official or secondary summary, not checked line by line; **C** = from memory or weak, check before citing.

## 1. Diffusion speed of general-purpose technologies

| Item | Value / range | Source | Reliability |
|---|---|---|---|
| Electricity in US factories | Electric motors were about 5% of mechanical drive in 1899 and about 50% around 1919-1920. From memory: about 25% in 1909 and about 78% in 1929 (Devine 1983 data cited by David). Roughly 35-40 years from 10% to 90% | David, P. A. (1990), "The Dynamo and the Computer: An Historical Perspective on the Modern Productivity Paradox", *AER P&P* 80(2): 355-361. https://www.jstor.org/stable/2006600 | 1899 and 1919 figures: B (secondary summary). 1909, 1929 and the 10-to-90 span: C |
| PCs, US households | 8.2% (1984), 15.0% (1989), 36.6% (1997), 51.0% (2000), about 77% (2010) | US Census Bureau, CPS Computer and Internet Use, appendix table 1984-2009. https://census.gov/history/pdf/internet-computer1984-2009.pdf | B. The 2010 figure is from a Scribd copy of Census Table 7. 10% to 75% took about 25 years |
| Internet, US households | 18.0% (1997), 41.5% (2000), about 71% (2010) | Same Census series | B. 18% to 71% took 13 years |
| Average technology adoption lag across countries | About 45 years on average (166 countries, 15 technologies) | Comin, D. & Hobijn, B. (2010), "An Exploration of Technology Diffusion", *AER* 100(5): 2031-59 | C (from memory) |
| Generative AI, US individuals | 39% of 18-64 year-olds (Aug 2024), 45% (late 2024). 27-28% of workers used it at work in the previous week, about 10% every workday. 1-7% of work hours assisted. Adoption at work is as fast as the PC; overall adoption is faster than PC or internet | Bick, A., Blandin, A. & Deming, D. (2024, revised Oct 2025), "The Rapid Adoption of Generative AI", NBER WP 32966 / St. Louis Fed WP 2024-027. https://www.nber.org/papers/w32966 | A/B |
| US firms (Census BTOS) | About 5% (mid-2024), about 10% (late 2025, old question "to produce goods/services"), about 18% at end-2025 and about 20% in early 2026 (new question "any business function", Nov 2025) | Federal Reserve, FEDS Notes, "Monitoring AI Adoption in the U.S. Economy" (2026-04-03), https://www.federalreserve.gov/econres/notes/feds-notes/monitoring-ai-adoption-in-the-u-s-economy-20260403.html ; Minneapolis Fed (2026), https://www.minneapolisfed.org/article/2026/ai-adoption-in-business-grows-steadily-but-unevenly | B. Series break in Nov 2025 |
| France firms (10+ employees) | 6% (2023), 10% (2024), 18% (2025) use at least one AI technology | INSEE Première n°2061 (2025) https://www.insee.fr/fr/statistiques/8604126 and n°2120 (2026) https://www.insee.fr/fr/statistiques/9025878 | A/B. Firms using AI in 2024 held about 40% of employment (secondary source) |
| EU firms (Eurostat) | About 8% (2023), 13.5% (2024), 20.0% (2025). Range: Denmark 42%, Romania 5.2% | Eurostat, "Use of artificial intelligence in enterprises" (Dec 2025). https://ec.europa.eu/eurostat/statistics-explained/index.php/Use_of_artificial_intelligence_in_enterprises | A/B. The 2023 EU figure is C |

**Calibration note.** Past GPTs took about 25-40 years to go from 10% to 90%. A logistic curve with a 10%-to-90% span of 25-40 years has a slope k = ln(81)/span ≈ 0.11-0.18 per year. Generative AI is moving much faster at the individual-use level, with firm adoption in France rising 6%→18% in two years. That points to a span of about 10-15 years (k ≈ 0.3-0.45), but the intensity of use is low (1-7% of hours), so "adoption" is not the same as "full productivity effect".

## 2. Elasticity of substitution between sectors

| Item | Value / range | Source | Reliability |
|---|---|---|---|
| Value-added specification (US postwar) | σ ≈ 0.002, i.e. essentially Leontief | Herrendorf, B., Rogerson, R. & Valentinyi, Á. (2013), "Two Perspectives on Preferences and Structural Transformation", *AER* 103(7): 2752-89. https://e-archivo.uc3m.es/bitstream/10016/21442/1/two_herrendorf_AER_2013_ps.pdf | A |
| Final-expenditure specification | σ ≈ 0.85 (Stone-Geary-type nonhomothetic terms) | Same | A |
| Nonhomothetic CES, US household data | σ = 0.26 | Comin, D., Lashkari, D. & Mestieri, M. (2021), "Structural Change with Long-Run Income and Price Effects", *Econometrica* 89(1): 311-374. NBER WP 21595. https://www.nber.org/papers/w21595 | A (NBER revision; the published version may differ slightly) |
| Nonhomothetic CES, 39-country panel | σ = 0.57 (robustness check: 0.83, s.e. 0.14) | Same | A |
| Theory | Services' share rises with relative prices only if σ < 1 | Ngai, L. R. & Pissarides, C. (2007), "Structural Change in a Multisector Model of Growth", *AER* 97(1): 429-443 | A (theoretical, no estimate) |

**Consensus:** σ < 1, so the sectors are gross complements. A plausible range is 0.2-0.6, with ≈0 for value added. In a model where écran output is produced by value added, σ ≈ 0.3-0.5 is a defensible central value. With σ < 1, the AI productivity gain lowers the écran sector's employment share (Baumol effect).

## 3. Productivity gains from generative AI

### Task level

| Study | Value | Source | Reliability |
|---|---|---|---|
| Customer support (5,172 agents) | +14% issues resolved per hour (WP) / +15% (QJE). +34% for novices (WP). About 0% for the most experienced | Brynjolfsson, E., Li, D. & Raymond, L. (2025), "Generative AI at Work", *QJE* 140(2): 889-942. NBER WP 31161. https://www.nber.org/papers/w31161 | A |
| Professional writing (453 workers) | Time -40%, quality +18% | Noy, S. & Zhang, W. (2023), "Experimental evidence on the productivity effects of generative artificial intelligence", *Science* 381(6654): 187-192. https://economics.mit.edu/sites/default/files/inline-files/Noy_Zhang_1_0.pdf | A |
| BCG consultants (758) | Inside the "frontier": +12.2% tasks, 25.1% faster, quality +40% (the figure depends on the version). Outside the frontier: 19 pp less likely to reach the correct solution | Dell'Acqua, F. et al. (2023), "Navigating the Jagged Technological Frontier", HBS WP 24-013. https://papers.ssrn.com/abstract=4573321 | A/B |
| GitHub Copilot (programming) | Task completed 55.8% faster (lab setting) | Peng, S., Kalliamvakou, E., Cihon, P. & Demirer, M. (2023), "The Impact of AI on Developer Productivity: Evidence from GitHub Copilot", arXiv 2302.06590 | A (from memory, well known) |
| Counterexample: experienced developers on their own repos (2025 RCT) | 19% *slower* | Becker, J. et al. (METR, 2025), "Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity", arXiv 2507.09089 | C (from memory) |
| Real-world use, Denmark (25,000 workers) | Reported time savings 2.8% of hours. No detectable effect on wages or hours (rules out effects >1%) | Humlum, A. & Vestergaard, E. (2025), "Large Language Models, Small Labor Market Effects", NBER WP 33777. https://ideas.repec.org/p/nbr/nberwo/33777.html | A/B |

### Macro estimates

| Study | Value | Source | Reliability |
|---|---|---|---|
| Acemoglu | TFP ≤ +0.66% *cumulated* over 10 years (≈0.07 pp/yr). GDP about +0.9-1.1% | Acemoglu, D. (2025), "The Simple Macroeconomics of AI", *Economic Policy* 40(121): 13-58. NBER WP 32487. https://nber.org/papers/w32487 | A (TFP). GDP figure: B |
| Goldman Sachs | +7% global GDP (level) over 10 years. US labour productivity +1.5 pp/yr. 300 M full-time jobs exposed | Briggs, J. & Kodnani, D. (2023), "The Potentially Large Effects of Artificial Intelligence on Economic Growth", GS Global Economics Analyst. https://www.goldmansachs.com/insights/articles/generative-ai-could-raise-global-gdp-by-7-percent | B (optimistic) |
| Aghion & Bunel (France / Europe) | Task-based approach: median +0.68 pp/yr TFP (range 0.07-1.24). GPT analogy: +0.8 (ICT) to +1.3 pp/yr (electricity). Transitory effect | Aghion, P. & Bunel, S. (2024), "AI and Growth: Where Do We Stand?", note. https://www.frbsf.org/wp-content/uploads/AI-and-Growth-Aghion-Bunel.pdf | B. These figures were used by the Commission IA (2024) |
| OECD | TFP +0.25-0.6 pp/yr (labour productivity +0.4-0.9) over 10 years. Baumol effects limit the gain | Filippucci, F., Gal, P. & Schief, M. (2024), "Miracle or Myth? Assessing the macroeconomic productivity gains from AI", OECD AI Papers No. 29. https://www.oecd.org/en/publications/miracle-or-myth-assessing-the-macroeconomic-productivity-gains-from-artificial-intelligence_b524a072-en.html | B |
| Penn Wharton Budget Model | TFP/GDP level +1.5% in 2035, about +3% in 2055. Peak contribution 0.2 pp/yr (2032). Labour cost savings 25% rising to 40% on adopted tasks | PWBM (2025-09-08), "The Projected Impact of Generative AI on Future Productivity Growth". https://budgetmodel.wharton.upenn.edu/p/2025-09-08-the-projected-impact-of-generative-ai-on-future-productivity-growth/ | B |

**Calibration note.** Task-level gains are large: 15-55% on targeted tasks, concentrated among novices. Measured gains in real use are much smaller (about 3% of hours). Macro estimates span about two orders of magnitude, from 0.07 to 1.5 pp/yr. For the écran sector, "+20-40% productivity at full adoption, spread over 10-20 years" is consistent with Brynjolfsson et al., Noy & Zhang and PWBM. It implies about +0.1-0.7 pp/yr for the whole economy once weighted by exposure (about 47% of jobs × a fraction of tasks). This is weak in absolute terms, so run sensitivity analyses.

## 4. Marginal propensity to consume: wages vs profits

| Item | Value / range | Source | Reliability |
|---|---|---|---|
| MPC gap c_W − c_R (econometric, France) | 0.305: a +1 pp rise in the profit share lowers C/Y by 0.305 pp. Euro area 0.44, Germany 0.50, US 0.43, UK 0.30. G20 range 0.15-0.50 | Onaran, Ö. & Galanis, G. (2012), "Is aggregate demand wage-led or profit-led?", ILO Conditions of Work No. 40 (Table 3). https://www.ilo.org/wcmsp5/groups/public/---ed_protect/---protrav/---travail/documents/publication/wcms_192121.pdf ; published as "Income distribution and growth: a global model", *Environment and Planning A* 46(10), 2014 | A |
| Levels, typical post-Keynesian calibration | c_W ≈ 0.7-0.9 (Kaldor: s_W ≈ 0). c_R ≈ 0.3-0.6 | Kaldor (1956). Stockhammer, Onaran & Ederer (2009), *CJE* 33(1). Hein (2014), *Distribution and Growth after Keynes* | C (orders of magnitude from memory; the estimated gaps above are reliable) |
| Micro MPC (Norwegian lotteries) | Year-of-win MPC: about 1 for small prizes and low-liquidity households, slightly below 0.5 for large prizes and high-liquidity households. Spending returns to normal within about 5 years | Fagereng, A., Holm, M. B. & Natvik, G. J. (2021), "MPC Heterogeneity and Household Balance Sheets", *AEJ: Macro* 13(4): 1-54. https://www.aeaweb.org/articles?id=10.1257/mac.20190211 | A (abstract) |

**Calibration note.** c_W ≈ 0.8, c_R ≈ 0.4-0.5, so the gap is about 0.3-0.4 (Onaran-Galanis France: 0.31). For the unemployed (transfer income), use c ≈ 0.9-1.

## 5. France, latest values

| Item | Value | Source | Reliability |
|---|---|---|---|
| Labour force (ILO definition, 15-69) | 31.8 million (2025 average) | INSEE Résultats, "Activité, emploi et chômage en 2025" (July 2026). https://www.insee.fr/fr/statistiques/8977323 | A/B |
| Total employment | 30.5 million at end-2025 (27.0 M employees + 3.5 M self-employed). National-accounts domestic employment for 2024: 30.62 million | INSEE, Estimations d'emploi / infographie emploi. https://www.insee.fr/fr/statistiques/fichier/8733125/Infographie_Insee_emploi_chomage_revenus_travail.pdf ; INSEE comptes nationaux base 2020, table 6.208. https://www.insee.fr/en/statistiques/8574764 | A |
| Unemployment rate (ILO) | 7.7% (2025 average; 7.4% in 2024). Q4 2025: 7.9%. Q1 2026: 8.1%. Most recent: 8.3% (Q2 2026) | INSEE Informations Rapides. https://www.insee.fr/fr/statistiques/8735266 | A. Q2 2026 date not fully verified. The Q2 2026 scope changed to include Mayotte |
| Household saving rate | 18.2% (2024, from memory). Peak 18.7% (Q2 2025), 18.3% (Q3 2025), 17.9% (Q4 2025) | INSEE, Comptes trimestriels, résultats détaillés T4 2025 (27 Feb 2026). https://www.insee.fr/fr/statistiques/8885657 | A (quarters). 2024 annual: C |
| Net replacement rate (Unédic, average for benefit recipients) | 71-75% of former net wage (75% in 2019; 79% at the minimum wage, 64% at €3,000 net). Gross rate 57-75% | Unédic, "Taux de remplacement du salaire par l'allocation chômage" / study of benefit recipients 2019 (Oct 2020). https://www.unedic.org/publications/taux-de-remplacement-du-salaire-par-lallocation-chomage | B. No figure after the 2019-2023 reforms found. The rate is probably a little lower now |
| Net replacement rate (OECD, single person, average wage, initial phase) | About 67% (2005, OECD Benefits & Wages). OECD average 58% (2024) | CESifo DICE / OECD; OECD *Society at a Glance 2024*. https://www.oecd.org/en/publications/society-at-a-glance-2024_918d8db3-en/full-report/unemployment-and-social-safety-net-benefits_ddfedfa8.html | C for France (old). For an up-to-date value, use the OECD Benefits & Wages database. Note: about 40% of jobseekers receive no unemployment insurance benefit, so the *effective* rate over all unemployed is much lower |

## 6. Historical pace of sectoral reallocation in France

Computed from INSEE, comptes nationaux annuels base 2020, table 6.208 "Emploi intérieur total par branche" (1949-2024), https://www.insee.fr/en/statistiques/8574764 (file T_6208.xlsx). Reliability: **A** (my calculation from the official series).

| Item | Value | Notes |
|---|---|---|
| Agriculture share of employment | 29.3% (1949), 28.7% (1950), 21.4% (1960), 13.3% (1970), 10.3% (1975), 5.5% (1990), 2.3% (2024) | |
| Pace of agricultural decline, 1950-1975 | **-0.74 pp of total employment per year** on average | Largest decline over 10 years: -0.82 pp/yr (1954-1964). About -3%/yr in headcount (5.6 M → 2.25 M) |
| Industry share (excl. construction) | 24.9% (1974, peak), 22.8% (1980), 18.2% (1990), 14.7% (2000), 11.3% (2010), 10.1% (2024) | Industry + construction: 34.0% (1974) → 16.7% (2024) |
| Pace of industrial decline after 1974 | **-0.42 pp/yr (1974-1990)**, -0.39 (1974-2000), -0.30 (1974-2024) | Largest decline over 10 years: -0.50 pp/yr (1978-1988). Loss of about 2.5 M industrial jobs between 1974 and 2018 (Marchand & Minni 2019) |
| Cross-check | Early 1960s: agriculture 21%, industry + construction 31%, services 48%. Today: 3%, 17%, 80% | Marchand, O. & Minni, C. (2019), "Les grandes transformations du marché du travail en France depuis le début des années 1960", *Économie et Statistique* 510-511-512. https://www.insee.fr/fr/statistiques/fichier/4253035/510_511_512_Marchand_Minni_FR.pdf (A) |

**Calibration note.** The fastest reallocation France has absorbed is about 0.75-0.8 pp of employment per year (the rural exodus), and that happened with strong growth and near full employment. Deindustrialisation ran at about 0.4-0.5 pp/yr and came with rising unemployment. For comparison, moving 10% of écran jobs (about 4.7 pp of total employment) over 5 years would mean about 0.9 pp/yr, faster than the rural exodus.

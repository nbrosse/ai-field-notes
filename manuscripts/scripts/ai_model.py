"""A simple two-sector model of the AI shock (France), 2025-2050.

Not a forecast: the parameters are assumptions, bounded by history where possible
(see the appendix "The parameters and their sources" of the second book).

Sectors
  screen   : work done in front of a screen, exposed to AI (~47% of jobs)
  hands-on : the rest (care, construction, retail, production), untouched here

Mechanisms, one per link of the grid
  production : screen-sector productivity follows an S-curve
  prices     : a share theta of the gain lowers the price, after a delay; the rest goes
               to margins (during the delay, everything goes to margins)
  employment : demand is split between sectors with the elasticity eps
  income     : wages, profits and unemployment benefits
  spending   : spending = c_w x household income + c_k x profits + autonomous spending
               (spending sets employment: this is the consumption loop)
  capital    : wealth / income = profit share / r, with r fixed at its 2025 level
               (an assumption: wealth follows profits)
  leakage    : a share `leakage` of the extra profits (above the 2025 share) goes to foreign
               owners: it is neither spent in France, nor redistributable, nor counted in
               national wealth
  energy     : AI electricity = kWh per hour of work done by AI (falling by `kwh_decline`
               a year) x hours done by AI; capacity = electricity / (8,760 h x utilization);
               physical capital = capacity x cost per GW; annual cost = capacity x total
               annual cost per GW (depreciation of chips and buildings, energy)
  retraining : each year, the screen jobs lost are absorbed by retirements (not replaced)
               and by at most RETRAINING sector changes; the rest wait in unemployment

Units: the nominal hourly wage is 1; 2025 prices are 1.

Outputs (data/): model_scenarios.csv, the figure CSVs model_figure_*.csv, and the book tables
in both languages, data/tables/fr/*.tex and data/tables/en/*.tex.

Run from manuscripts/:  python3 -I scripts/ai_model.py
"""
import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")
LANGS = ("fr", "en")

# ---- Starting point: France, orders of magnitude -----------------------------
LABOR_FORCE = 31.8     # millions of people in the labor force, 2025 (INSEE)
UNEMP0 = 0.077         # unemployment rate 2025 (INSEE)
SCREEN_SHARE0 = 0.47   # share of jobs exposed to AI: high assumption (studies range from 5 to 60%,
                       # Trésor-Éco no. 391, 2026; ILO 34% in rich countries; IMF ~60% advanced economies)
S_L0 = 0.65            # wage share of value added
BETA0 = 6.2            # national wealth / national income, 2025 (WID)
HOURS_YEAR = 1500      # hours worked per person and per year (2025)
KWH_PER_H = 0.1        # electricity per hour of work done by AI, in 2025, at the meter (cooling
                       # included); range 0.005-1 (see the second book, chapter on wealth and energy)
KWH_DECLINE = 0.10     # annual decline of these kWh, net of heavier tasks (assumption: the IEA 2026
                       # sees /10 a year per task, but tasks get heavier; we keep a slow, lasting decline)
UTILIZATION = 0.5      # utilization rate of data centers (Epoch: 71% for an AI site;
                       # RTE: ~20% of connected capacity in 2030)
PUE = 1.14             # site electricity / server electricity (Epoch AI 2026)
USD_PER_EUR = 1.13     # dollars for one euro, ECB August-November 2026 (average ~1.136)
# Epoch AI (2026): $37.9bn of investment and $8.5bn a year of total cost per GW of servers.
# Brought to a GW of site capacity (division by the PUE) and to euros.
EUR_PER_GW = 37.9 / PUE / USD_PER_EUR          # ~€29bn per GW of site, chips included
ANNUAL_COST_PER_GW = 8.5 / PUE / USD_PER_EUR   # ~€6.6bn per GW of site and per year
LABOR_COST = 44.0      # hourly labor cost, France 2025, firms with 10+ employees (Eurostat lc_lci_lev: €44.3)
RETIREMENTS = 1 / 42   # share of workers retiring each year (COR 2026: 43 years of contributions for a
                       # full pension; DREES: 718,000 retirements in 2024, ~2.3% of the labor force)
RETRAINING = 0.25      # millions of people who can change sector each year
                       # (record of the rural exodus, 0.8 point of employment a year)


def scenario(name, gain=3.0, midpoint=2035, duration=20, eps=0.4, theta=0.5, delay=10,
             c_w=0.9, c_k=0.6, b=0.4, tau=0.0, eta=0.0, no_ai=False,
             kwh=KWH_PER_H, kwh_decline=KWH_DECLINE, leakage=0.25, retraining=RETRAINING, kappa=0.0):
    """Simulate 2025-2050 and return a list of yearly rows.

    The defaults are those of the book's running example, the "slow, captured" scenario.

    gain       : maximum productivity gain of the screen sector (x times)
    midpoint   : year when half of this gain is reached
    duration   : years to go from 10% to 90% of diffusion
    eps        : elasticity of substitution between screen services and the rest
                 (< 1: demand follows price cuts little)
    theta      : share of the productivity gain passed on to prices in the end
                 (1: all to consumers; 0: all to margins)
    delay      : years before the gain reaches prices (Engels' pause; 0: immediate)
    c_w        : share of household income that is spent
    c_k        : share of profits that comes back as spending (owners' consumption
                 and investment)
    b          : unemployment benefit, as a share of the wage
    tau        : share of extra profits (above the 2025 share) redistributed to households
    eta        : share of productivity gains taken as fewer hours
                 (French history since 1950: about 0.2)
    leakage    : share of extra profits paid to foreign owners
                 (0 / 0.25 / 0.50: judgment; 83% of firms' cloud and software spending
                 goes to American suppliers, Asterès 2025)
    kwh        : electricity per hour of work done by AI in 2025
    kwh_decline: annual decline of these kWh
    retraining : millions of people who can change sector each year
    kappa      : response of autonomous spending to last year's unemployment:
                 Z = Z0 (1 + kappa x (u - u0)) when u > u0. Not an extension of the model,
                 but a test of its main limit (a government that lets its deficit run);
                 0 everywhere, except in this test.
    """
    v0 = 1 / S_L0                      # value added per hour in 2025 (wage = 1)
    sig0 = SCREEN_SHARE0               # share of spending on the screen sector in 2025

    # Autonomous spending Z, calibrated to reproduce the starting unemployment rate.
    employment0 = LABOR_FORCE * (1 - UNEMP0)
    d0 = employment0 * v0
    z0 = d0 * (1 - c_w * S_L0 - c_k * (1 - S_L0)) - c_w * b * (LABOR_FORCE - employment0)
    assert 0 <= theta <= 1 and 0 <= leakage <= 1 and c_w <= 1 and c_k <= 1, "parameters out of bounds"
    assert z0 > 0, "negative autonomous spending: c_w and c_k too high"

    def screen_productivity(year):
        """Hourly productivity of the screen sector (2025 = 1)."""
        if no_ai or year <= 2025:
            return 1.0
        s = lambda t: 1 / (1 + math.exp(-(t - midpoint) * math.log(81) / duration))
        a = (s(year) - s(2025)) / (1 - s(2025))   # nothing is diffused in 2025
        return 1 / ((1 - a) + a / gain)

    rows = []
    prev = None
    waiting = 0.0                               # unfilled hands-on jobs (M)
    for year in range(2025, 2051):
        q_e = screen_productivity(year)
        q_m = 1.0                               # hands-on sector: unchanged

        # Prices: a share theta of the gain reaches prices, after a delay.
        p_e = screen_productivity(year - delay) ** (-theta)
        p_m = 1.0
        v_e = v0 * p_e * q_e                    # value added per hour
        v_m = v0 * p_m * q_m

        # Split of spending between sectors (CES, elasticity eps).
        x_e = sig0 * p_e ** (1 - eps)
        x_m = (1 - sig0) * p_m ** (1 - eps)
        sig_e = x_e / (x_e + x_m)
        sig_m = 1 - sig_e
        price_index = (x_e + x_m) ** (1 / (1 - eps)) if eps != 1 else p_e ** sig0

        omega = sig_e / v_e + sig_m / v_m       # wage share (hours x 1 / spending)

        # Hours per person: a share eta of the gains goes to free time.
        mean_productivity = (sig_e / v_e * q_e + sig_m / v_m * q_m) / omega
        h = mean_productivity ** (-eta)

        # Total spending D (fixed point, solved in one line).
        #   households = wages + benefits + redistributed profits
        #   D = c_w x households + c_k x profits not redistributed + Z
        extra = max(0.0, (1 - omega) - (1 - S_L0))  # profits above the 2025 share
        extra_fr = (1 - leakage) * extra             # ... the part that stays in France
        denom = (1 - c_w * omega * (1 - b) - c_w * tau * extra_fr
                 - c_k * ((1 - omega) - leakage * extra - tau * extra_fr))

        def solve(waiting):
            """Spending and jobs when `waiting` people are waiting to retrain.

            They receive the benefit instead of the wage: household income falls by
            (1 - b) x h x waiting, and spending with it.
            Retraining: new hands-on jobs are filled only as fast as unreplaced screen-sector
            retirements (young people go elsewhere) and at most `retraining` sector changes a year.
            Entry-level hiring in screen jobs: retirements minus jobs lost, capped by retirements
            (if screen employment rises again, the extra is rehired among the unemployed, no limit).
            """
            u_prev = UNEMP0 if prev is None else prev["unemployment"]
            z = z0 * (1 + kappa * max(0.0, u_prev - UNEMP0))
            d = (c_w * b * h * LABOR_FORCE - c_w * (1 - b) * h * waiting + z) / denom
            employment = omega * d / h
            tight = employment > LABOR_FORCE
            if tight:                           # full employment: output hits its ceiling
                employment = LABOR_FORCE
                d = employment * h / omega
            e_screen = sig_e * d / v_e / h
            e_hands = sig_m * d / v_m / h
            if prev is None:
                return d, employment, tight, e_screen, e_hands, RETIREMENTS * e_screen, 0.0
            retired = RETIREMENTS * prev["screen_jobs"]
            hiring = min(retired, max(0.0, retired + e_screen - prev["screen_jobs"]))
            # Capacity: the young entrants who no longer join screen jobs (unreplaced
            # retirements), plus sector changes.
            capacity = retired - hiring + retraining
            e_hands_filled = min(e_hands, prev["hands_on_jobs"] + capacity)
            return d, employment, tight, e_screen, e_hands_filled, hiring, e_hands - e_hands_filled

        # Fixed point on the waiting line: fewer wages, less spending, fewer jobs to fill,
        # so a shorter line. Converges: each round multiplies the gap by
        # -(sigma_m / v_m) c_w (1 - b) / denom, about -0.5 at the peak of the line (< 1 in absolute value).
        waiting = 0.0
        for _ in range(200):
            d, employment, tight, e_screen, e_hands, hiring, new = solve(waiting)
            if abs(new - waiting) < 1e-10:
                break
            waiting = new
        waiting = new
        employment -= waiting
        hours = employment * h
        unemployment = 1 - employment / LABOR_FORCE

        wages = hours
        benefits = b * h * (LABOR_FORCE - employment)
        redistributed = tau * extra_fr * d
        real_consumption = c_w * (wages + benefits + redistributed) / price_index
        real_gdp = v0 * (q_e * e_screen + q_m * e_hands) * h

        # Capital: the value of wealth follows profits (fixed return).
        r0 = (1 - S_L0) / BETA0
        beta = ((1 - omega) - leakage * extra) / r0   # only the profits that stay in France
        # Work done by AI, in 2025-equivalent hours (billions).
        h_ai = (q_e - 1) * e_screen * h * HOURS_YEAR / 1000
        kwh_t = kwh * (1 - kwh_decline) ** (year - 2025)
        twh_ai = h_ai * kwh_t
        gw = twh_ai / (8.76 * UTILIZATION)         # GW of site capacity
        capital_ai = gw * EUR_PER_GW               # billions of euros, replacement value
        cost_ai = gw * ANNUAL_COST_PER_GW          # billions of euros a year
        # Cost per hour: does not depend on volume (kWh x cost of the kWh delivered).
        cost_h = kwh_t * ANNUAL_COST_PER_GW / (8.76 * UTILIZATION)   # euros per hour

        row = dict(scenario=name, year=year, screen_productivity=q_e,
                   screen_price=p_e, screen_jobs=e_screen, hands_on_jobs=e_hands,
                   screen_job_share=e_screen / employment, unemployment=unemployment,
                   wage_share=omega, hours=h, real_gdp=real_gdp,
                   real_consumption=real_consumption, tight=int(tight),
                   wealth_income=beta, ai_hours_bn=h_ai, ai_twh=twh_ai,
                   ai_capital_bn=capital_ai, ai_cost_bn_year=cost_ai,
                   cost_per_hour=cost_h, entry_hiring=hiring,
                   leakage_share=leakage * extra, waiting=waiting,
                   ai_share=0.0 if q_e == 1 else (1 - 1 / q_e) / (1 - 1 / gain),
                   screen_value_added=v_e, screen_spending_share=sig_e, spending=d)
        # Pace of reallocation: fall in screen employment, in points of total employment.
        row["realloc_pts"] = 0.0 if prev is None else \
            100 * (prev["screen_jobs"] - e_screen) / employment
        rows.append(row)
        prev = row

    base = rows[0]
    for r in rows:                              # indices 2025 = 100
        r["real_gdp_i"] = 100 * r["real_gdp"] / base["real_gdp"]
        r["real_consumption_i"] = 100 * r["real_consumption"] / base["real_consumption"]
        r["spending_i"] = 100 * r["spending"] / base["spending"]
    return rows


# Parameters and sources: see the appendix of the second book ("The parameters and their sources").
#   eps 0.4: Comin, Lashkari and Mestieri (2021), Herrendorf et al. (2013): < 1
#   c_w - c_k = 0.3: Onaran and Galanis (2014), France
#   b 0.4: order of magnitude (Unédic: 72% of net wage; some unemployed receive nothing)

# Four possible scenarios: two crossed axes, each defined once, gain x3 everywhere.
#   speed : slow (half in 2035, 10 -> 90% in 20 years) or fast (2029, 5 years)
#   split : shared (prices after 2 years, in full, no leakage)
#           or captured (after 10 years, half of the gain only, 25% leakage)
# The book's running example is "slow, captured" (the defaults of scenario()).
SLOW = dict(gain=3, midpoint=2035, duration=20)
FAST = dict(gain=3, midpoint=2029, duration=5)
SHARED = dict(delay=2, theta=1.0, leakage=0.0)
CAPTURED = dict(delay=10, theta=0.5, leakage=0.25)
RUNNING_EXAMPLE = dict(SLOW, **CAPTURED)
# (key, short key for figure columns, label by language, parameters)
FUTURES = [
    ("no_ai", "noai", {"fr": "sans IA", "en": "no AI"}, dict(no_ai=True)),
    ("slow_shared", "slowsh", {"fr": "lent, partagés", "en": "slow, shared"}, dict(SLOW, **SHARED)),
    ("slow_captured", "slowcap", {"fr": "lent, captés", "en": "slow, captured"}, RUNNING_EXAMPLE),
    ("fast_shared", "fastsh", {"fr": "rapide, partagés", "en": "fast, shared"}, dict(FAST, **SHARED)),
    ("fast_captured", "fastcap", {"fr": "rapide, captés", "en": "fast, captured"}, dict(FAST, **CAPTURED)),
]
# What can the government do? Three levers applied to "slow, captured", one by one, then together.
#   competition  : prices follow sooner (R 10 -> 5) and in full (theta 0.5 -> 1);
#                  the "shorter pause only" row isolates the effect of R
#   work sharing : a fifth of the gains as free time (eta = 0.2)
#   redistribution: 30% of the extra profits returned to households (tau = 0.3)
COMPETITION = dict(delay=5, theta=1.0)
LEVERS = [
    ("slow_captured", {"fr": "aucun", "en": "none"}, RUNNING_EXAMPLE),
    ("slow_captured+work_sharing", {"fr": "partage du travail", "en": "work sharing"},
     dict(RUNNING_EXAMPLE, eta=0.2)),
    ("slow_captured+redistribution", {"fr": "redistribution", "en": "redistribution"},
     dict(RUNNING_EXAMPLE, tau=0.3)),
    ("slow_captured+shorter_pause", {"fr": "pause raccourcie seule", "en": "shorter pause only"},
     dict(RUNNING_EXAMPLE, delay=5)),
    ("slow_captured+competition", {"fr": "concurrence (pause raccourcie, prix entiers)",
                                   "en": "competition (shorter pause, full prices)"},
     dict(RUNNING_EXAMPLE, **COMPETITION)),
    ("slow_captured+all_levers", {"fr": "les trois leviers", "en": "all three levers"},
     dict(RUNNING_EXAMPLE, **COMPETITION, eta=0.2, tau=0.3)),
]
# Sensitivity of the running example: one parameter at a time, the others unchanged.
# Values are written once per language: ({"fr": ..., "en": ...}, parameters).
SENSITIVITY = [
    ({"fr": "Pause des prix $R$", "en": "Price pause $R$"},
     [({"fr": "0 an", "en": "0 years"}, dict(delay=0)), ({"fr": "5 ans", "en": "5 years"}, dict(delay=5)),
      ({"fr": "20 ans", "en": "20 years"}, dict(delay=20))]),
    ({"fr": "Part du gain dans les prix $\\theta$", "en": "Share of the gain in prices $\\theta$"},
     [({"fr": "0", "en": "0"}, dict(theta=0.0)), ({"fr": "1", "en": "1"}, dict(theta=1.0))]),
    ({"fr": "Fuite $f$", "en": "Leakage $f$"},
     [({"fr": "0", "en": "0"}, dict(leakage=0.0)), ({"fr": "0,5", "en": "0.5"}, dict(leakage=0.5))]),
    ({"fr": "Gain maximal $\\gamma$", "en": "Maximum gain $\\gamma$"},
     [({"fr": "$\\times$1,4", "en": "$\\times$1.4"}, dict(gain=1.4)),
      ({"fr": "$\\times$5", "en": "$\\times$5"}, dict(gain=5))]),
    ({"fr": "Dépense des profits $c_k$", "en": "Spending out of profits $c_k$"},
     [({"fr": "0,5", "en": "0.5"}, dict(c_k=0.5)), ({"fr": "0,8", "en": "0.8"}, dict(c_k=0.8))]),
    ({"fr": "Élasticité $\\varepsilon$", "en": "Elasticity $\\varepsilon$"},
     [({"fr": "1,2", "en": "1.2"}, dict(eps=1.2))]),
    ({"fr": "Reconversion $\\rho$", "en": "Retraining $\\rho$"},
     [({"fr": "0,5 M par an", "en": "0.5 M a year"}, dict(retraining=0.5))]),
]
KAPPA_STABILIZER = 5   # stabilizer test: one point of GDP of spending per point of unemployment, less than in 2009

SCENARIOS = [(k, p) for k, _, _, p in FUTURES] + [(k, p) for k, _, p in LEVERS[1:]]


def historical_pace():
    """Fastest fall, over 10 years, of the agricultural and industrial shares (INSEE)."""
    series = {}
    with open(os.path.join(DATA, "france_employment_by_sector.csv")) as f:
        for r in csv.reader(line for line in f if not line.startswith("#")):
            if r and r[-1] == "INSEE_CNA2020_T6208":
                series[int(r[0])] = (float(r[1]), float(r[2]))
    res = {}
    for k, name in enumerate(("agriculture", "industry")):
        res[name] = max(((series[y][k] - series[y + 10][k]) / 10, y)
                        for y in series if y + 10 in series)
    return res


def num(x, dec, lang):
    """A number for LaTeX: decimal comma in French, decimal point in English."""
    s = f"{x:.{dec}f}"
    return s.replace(".", "{,}") if lang == "fr" else s


def pct(x, dec, lang):
    """A percentage for LaTeX (x in %): thin space before % in French only."""
    return num(x, dec, lang) + ("\\,\\%" if lang == "fr" else "\\%")


def rows_of(all_rows, key):
    """The yearly rows of one scenario, in year order."""
    return [r for r in all_rows if r["scenario"] == key]


def summary(rows):
    """Indicators of a scenario: peak unemployment and its year, minimum wage share,
    real consumption in 2045, unemployment in 2050, years without young entrants."""
    peak = max(rows, key=lambda r: r["unemployment"])
    return dict(peak=peak["unemployment"], peak_year=peak["year"],
                wage_min=min(r["wage_share"] for r in rows),
                cons45=next(r for r in rows if r["year"] == 2045)["real_consumption_i"],
                u50=rows[-1]["unemployment"],
                no_entrants=sum(1 for r in rows if r["year"] > 2025 and r["entry_hiring"] < 1e-9))


HEADER = "% Generated by scripts/ai_model.py: do not edit by hand.\n"
# Column headings of the tables, by language.
HEAD = {
    "fr": dict(scenario="Scénario", peak="\\makecell[r]{Pic de\\\\chômage}",
               wage_min="\\makecell[r]{Part des sal.\\\\(minimum)}", cons45="\\makecell[r]{Conso. réelle\\\\2045}",
               u50="\\makecell[r]{Chômage\\\\2050}", no_entrants="\\makecell[r]{Années sans\\\\débutants}",
               peak_stab="\\makecell[r]{Pic, avec\\\\amortisseur}", levers="Leviers, sur « lent, captés »",
               parameter="Paramètre", value="Valeur", reference="\\emph{Lent, captés (référence)}",
               variable="Variable"),
    "en": dict(scenario="Scenario", peak="\\makecell[r]{Peak\\\\unemployment}",
               wage_min="\\makecell[r]{Wage share\\\\(minimum)}", cons45="\\makecell[r]{Real cons.\\\\2045}",
               u50="\\makecell[r]{Unemployment\\\\2050}", no_entrants="\\makecell[r]{Years without\\\\young entrants}",
               peak_stab="\\makecell[r]{Peak, with\\\\stabilizer}", levers="Levers, on “slow, captured”",
               parameter="Parameter", value="Value", reference="\\emph{Slow, captured (reference)}",
               variable="Variable"),
}


def table_path(lang, name):
    folder = os.path.join(DATA, "tables", lang)
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, name + ".tex")


def write_outcomes(all_rows, lang):
    """Tables of the chapter "Four possible scenarios": the scenarios, then the levers."""
    t = HEAD[lang]
    with open(table_path(lang, "outcomes"), "w") as f:
        f.write(HEADER)
        f.write("\\begin{tabular}{@{}lrrrrrr@{}}\n\\toprule\n")
        f.write(f"{t['scenario']} & {t['peak']} & {t['wage_min']} & {t['cons45']} & {t['u50']} "
                f"& {t['no_entrants']} & {t['peak_stab']} \\\\\n\\midrule\n")
        for key, _, label, p in FUTURES:
            r = summary(rows_of(all_rows, key))
            stab = max(row["unemployment"] for row in scenario(key, kappa=KAPPA_STABILIZER, **p))
            # Without AI, unemployment does not move: no peak to date.
            no_ai = p.get("no_ai")
            peak = "--" if no_ai else f"{pct(100*r['peak'], 1, lang)} ({r['peak_year']})"
            stab = "--" if no_ai else pct(100 * stab, 1, lang)
            f.write(f"{label[lang]} & {peak} & {pct(100*r['wage_min'], 0, lang)} "
                    f"& {num(r['cons45'], 0, lang)} & {pct(100*r['u50'], 1, lang)} & {r['no_entrants']} "
                    f"& {stab} \\\\\n")
        f.write("\\bottomrule\n\\end{tabular}\n")

    with open(table_path(lang, "policy"), "w") as f:
        f.write(HEADER)
        f.write("\\begin{tabular}{@{}lrrrr@{}}\n\\toprule\n")
        f.write(f"{t['levers']} & {t['peak']} & {t['cons45']} & {t['u50']} & {t['no_entrants']} \\\\\n\\midrule\n")
        for key, label, _ in LEVERS:
            r = summary(rows_of(all_rows, key))
            f.write(f"{label[lang]} & {pct(100*r['peak'], 1, lang)} ({r['peak_year']}) & {num(r['cons45'], 0, lang)} "
                    f"& {pct(100*r['u50'], 1, lang)} & {r['no_entrants']} \\\\\n")
        f.write("\\bottomrule\n\\end{tabular}\n")


def write_sensitivity(lang):
    """Sensitivity of the running example: one parameter at a time."""
    t = HEAD[lang]

    def line(label, value, p):
        r = summary(scenario("s", **p))
        return (f"{label} & {value} & {pct(100*r['peak'], 1, lang)} ({r['peak_year']}) "
                f"& {pct(100*r['wage_min'], 0, lang)} & {num(r['cons45'], 0, lang)} "
                f"& {pct(100*r['u50'], 1, lang)} \\\\\n")
    with open(table_path(lang, "sensitivity"), "w") as f:
        f.write(HEADER)
        f.write("\\begin{tabular}{@{}llrrrr@{}}\n\\toprule\n")
        f.write(f"{t['parameter']} & {t['value']} & {t['peak']} & {t['wage_min']} & {t['cons45']} & {t['u50']} "
                "\\\\\n\\midrule\n")
        f.write(line(t["reference"], "", dict()))
        f.write("\\midrule\n")
        for label, values in SENSITIVITY:
            for k, (value, p) in enumerate(values):
                f.write(line(label[lang] if k == 0 else "", value[lang], p))
        f.write("\\bottomrule\n\\end{tabular}\n")


# One year followed end to end: the intermediate variables of the running example.
# (label by language, symbol, column, multiplier, decimals, percent?)
STEP_BY_STEP = [
    ({"fr": "Part du travail écran faite par l'IA", "en": "Share of screen work done by AI"},
     "$a$", "ai_share", 100, 0, True),
    ({"fr": "Productivité horaire, secteur écran", "en": "Hourly productivity, screen sector"},
     "$q_e$", "screen_productivity", 1, 2, False),
    ({"fr": "Prix des services écran", "en": "Price of screen services"},
     "$p_e$", "screen_price", 1, 2, False),
    ({"fr": "Valeur ajoutée par heure, secteur écran", "en": "Value added per hour, screen sector"},
     "$v_e$", "screen_value_added", 1, 2, False),
    ({"fr": "Part de la dépense pour le secteur écran", "en": "Share of spending on the screen sector"},
     "$\\sigma_e$", "screen_spending_share", 100, 1, True),
    ({"fr": "Part des salaires", "en": "Wage share"}, "$\\omega$", "wage_share", 100, 1, True),
    ({"fr": "Profits partis à l'étranger (part de la dépense)", "en": "Profits going abroad (share of spending)"},
     "$f x$", "leakage_share", 100, 1, True),
    ({"fr": "Dépense totale (indice 2025 = 100)", "en": "Total spending (index 2025 = 100)"},
     "$D$", "spending_i", 1, 0, False),
    ({"fr": "Emplois devant un écran (millions)", "en": "Jobs in front of a screen (millions)"},
     "$E_e$", "screen_jobs", 1, 1, False),
    ({"fr": "Emplois à la main, pourvus (millions)", "en": "Hands-on jobs, filled (millions)"},
     "$E_m$", "hands_on_jobs", 1, 1, False),
    ({"fr": "En attente de reconversion (millions)", "en": "Waiting to retrain (millions)"},
     "$M$", "waiting", 1, 2, False),
    ({"fr": "Chômage", "en": "Unemployment"}, "$u$", "unemployment", 100, 1, True),
]


def write_step_by_step(lang):
    """The running example, variable by variable, in 2025, 2035 and 2045."""
    by_year = {r["year"]: r for r in scenario("running example")}
    years = (2025, 2035, 2045)
    with open(table_path(lang, "step-by-step"), "w") as f:
        f.write(HEADER)
        f.write("% Running example “slow, captured”: gain x3, midpoint 2035, diffusion over 20 years,\n"
                "% prices after 10 years for half of the gain, 25% leakage.\n")
        f.write("\\begin{tabular}{@{}llrrr@{}}\n\\toprule\n")
        f.write(f"{HEAD[lang]['variable']} & & " + " & ".join(map(str, years)) + " \\\\\n\\midrule\n")
        for label, sym, col, m, dec, is_pct in STEP_BY_STEP:
            fmt = pct if is_pct else num
            f.write(f"{label[lang]} & {sym} & " + " & ".join(fmt(m * by_year[y][col], dec, lang) for y in years)
                    + " \\\\\n")
        f.write("\\bottomrule\n\\end{tabular}\n")


def write_csv(name, header_lines, columns, rows):
    with open(os.path.join(DATA, name), "w", newline="") as f:
        for line in header_lines:
            f.write(f"# {line}\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(columns)
        w.writerows(rows)


def write_figure_data(all_rows):
    """Data of the figures: scenarios (model_figure_scenarios.csv), cost and electricity of the
    running example (model_figure_extensions.csv), diffusion and prices (model_figure_prices.csv)."""
    by_key = {key: {r["year"]: r for r in rows_of(all_rows, key)} for key, _, _, _ in FUTURES}
    variables = (("screen", "screen_jobs", 1), ("unemp", "unemployment", 100), ("cons", "real_consumption_i", 1),
                 ("wages", "wage_share", 100), ("ky", "wealth_income", 1), ("twh", "ai_twh", 1),
                 ("young", "entry_hiring", 1000))
    write_csv("model_figure_scenarios.csv",
              ["The four scenarios and the no-AI reference (scripts/ai_model.py). Columns <variable>_<scenario>.",
               "screen: jobs in front of a screen (M); unemp: unemployment (%); cons: real consumption",
               "(2025 = 100); wages: wage share (%); ky: wealth / income (years);",
               "twh: AI electricity (TWh); young: entry-level hiring in screen jobs (thousands a year).",
               "Scenarios: noai, slowsh (slow, shared), slowcap (slow, captured), fastsh, fastcap."],
              ["year"] + [f"{v}_{short}" for v, _, _ in variables for _, short, _, _ in FUTURES],
              [[y] + [f"{m * by_key[k][y][c]:.3f}" for _, c, m in variables for k, _, _, _ in FUTURES]
               for y in range(2025, 2051)])

    cost = {"high": dict(kwh=1.0, kwh_decline=0.0), "central": dict(), "low": dict(kwh=0.005)}
    twh = {"d0": dict(kwh_decline=0.0), "d10": dict(kwh_decline=0.10), "d30": dict(kwh_decline=0.30)}
    series = {}
    for k, p in cost.items():
        series[f"cost_{k}"] = [r["cost_per_hour"] for r in scenario(k, **p)]
    for k, p in twh.items():
        series[f"twh_{k}"] = [r["ai_twh"] for r in scenario(k, **p)]
    write_csv("model_figure_extensions.csv",
              ["Cost and electricity of AI, running example “slow, captured” (scripts/ai_model.py).",
               "cost: euros per hour of work done by AI; twh: AI electricity (TWh a year);",
               "d0, d10, d30: annual decline of kWh per hour of 0, 10 and 30%."],
              ["year"] + list(series),
              [[y] + [f"{series[k][i]:.5g}" for k in series] for i, y in enumerate(range(2025, 2051))])

    series = {}
    for k, p in (("slow", SLOW), ("fast", FAST)):
        rows = scenario(k, **p)
        series[f"a_{k}"] = [r["ai_share"] for r in rows]
        series[f"q_{k}"] = [r["screen_productivity"] for r in rows]
    prices = {"immediate": dict(delay=0, theta=1.0), "shared": SHARED, "captured": CAPTURED,
              "competition": dict(CAPTURED, **COMPETITION)}
    for k, p in prices.items():
        series[f"p_{k}"] = [r["screen_price"] for r in scenario(k, **dict(SLOW, **p))]
    write_csv("model_figure_prices.csv",
              ["Diffusion and prices (scripts/ai_model.py). a: share of screen work done by AI;",
               "q: screen productivity (2025 = 1); p: price of screen services (2025 = 1), slow diffusion."],
              ["year"] + list(series),
              [[y] + [f"{series[k][i]:.5f}" for k in series] for i, y in enumerate(range(2025, 2051))])


def main():
    all_rows = []
    for key, p in SCENARIOS:
        all_rows += scenario(key, **p)
    # Test: without AI, unemployment stays at its 2025 level every year.
    assert all(abs(r["unemployment"] - UNEMP0) < 1e-9 for r in all_rows if r["scenario"] == "no_ai")

    cols = ["scenario", "year", "screen_productivity", "screen_price",
            "screen_jobs", "hands_on_jobs", "screen_job_share", "unemployment",
            "wage_share", "hours", "real_gdp_i", "real_consumption_i",
            "realloc_pts", "tight", "wealth_income", "ai_hours_bn", "ai_twh",
            "ai_capital_bn", "waiting", "ai_cost_bn_year", "cost_per_hour",
            "entry_hiring", "leakage_share"]
    write_csv("model_scenarios.csv",
              ["Outputs of scripts/ai_model.py. Possible scenarios, not forecasts.",
               "jobs and hiring in millions; unemployment, wage_share, screen_job_share, leakage_share",
               "as fractions; indices 2025 = 100; cost_per_hour in euros; capital and costs in billions of euros."],
              cols,
              [[r[c] if isinstance(r[c], (str, int)) else f"{r[c]:.4f}" for c in cols] for r in all_rows])

    for lang in LANGS:
        write_outcomes(all_rows, lang)
        write_sensitivity(lang)
        write_step_by_step(lang)
    write_figure_data(all_rows)

    print(f"{'scenario':30s} {'peak':>6s} {'year':>5s} {'w.min':>7s} {'cons45':>7s} {'u2050':>6s} {'realloc':>8s}")
    for key, _ in SCENARIOS:
        rows = rows_of(all_rows, key)
        r = summary(rows)
        print(f"{key:30s} {100*r['peak']:5.1f}% {r['peak_year']:5d} {100*r['wage_min']:6.0f}% "
              f"{r['cons45']:7.0f} {100*r['u50']:5.1f}% {max(x['realloc_pts'] for x in rows):8.2f}")
    print(f"\ncost per GW of site: €{EUR_PER_GW:.1f}bn; total annual cost: €{ANNUAL_COST_PER_GW:.2f}bn per GW")
    rows = scenario("c")
    print(f"cost per hour done by AI: €{rows[0]['cost_per_hour']:.3f} in 2025, "
          f"€{rows[20]['cost_per_hour']:.3f} in 2045 (labor cost ≈ €{LABOR_COST:.0f})")
    for name, (pts, y) in historical_pace().items():
        print(f"history: fastest fall of the {name} share: {pts:.2f} pt a year ({y}-{y+10})")


if __name__ == "__main__":
    main()

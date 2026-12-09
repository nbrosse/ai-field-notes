"""Derive the CSV files read by the figures from the source CSVs in data/.

Selection, pivoting, unit changes and 1950-based indices only: no modelling.
Writes:
  maddison.csv               GDP per capita (FRA, GBR, USA) and population of France
  top10_share.csv            pre-tax income share of the top 10%, France and United States
  france_by_reliability.csv  France, each series split by the reliability of its source
  history_indices.csv        France, hourly productivity, GDP per capita and hours, 1950 = 100
  history_employment.csv     employment by sector, France 1400-2025, and British agriculture

Run from manuscripts/:  python3 -I scripts/derive_figure_data.py
"""
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


def read(name):
    """Rows of a CSV in data/, skipping the # comment lines."""
    with open(DATA / name, encoding="utf-8") as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))


def write(name, header, columns, rows):
    """Write a CSV in data/ with # comment lines first."""
    with open(DATA / name, "w", encoding="utf-8", newline="") as f:
        for line in header:
            f.write(f"# {line}\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(columns)
        w.writerows(rows)


def num(x, div=1.0):
    return "" if x in ("", None) else f"{float(x) / div:.4g}"


def wide(table, columns, keep=lambda year: True):
    """Rows [year, values...] of a {year: {column: value}} table."""
    return [[y] + [table[y].get(c, "") for c in columns[1:]] for y in sorted(table) if keep(y)]


# ---- Maddison: GDP per capita (thousands of 2011 dollars) and population of France (millions).
maddison = read("maddison_gdp_population.csv")
countries = ["FRA", "GBR", "USA"]
by_year = {}
for r in maddison:
    if r["country_code"] in countries:
        d = by_year.setdefault(int(r["year"]), {})
        d["gdp_" + r["country_code"]] = num(r["gdp_per_capita"], 1000)
        if r["country_code"] == "FRA":
            d["pop_FRA"] = num(r["population_thousands"], 1000)
cols = ["year"] + [f"gdp_{c}" for c in countries] + ["pop_FRA"]
write("maddison.csv",
      ["Derived from maddison_gdp_population.csv (Maddison Project Database 2023) by scripts/derive_figure_data.py.",
       "gdp_*: GDP per capita, thousands of 2011 international dollars; pop_FRA: millions. Years >= 1500."],
      cols, wide(by_year, cols, lambda y: y >= 1500))

# ---- WID: income share of the top 10%, France (annual and benchmark years apart) and United States.
wid = read("wid_inequality.csv")
by_year = {}
for r in wid:
    if r["country"] == "France":
        key = "fr_benchmark" if r["year_type"] == "benchmark" else "fr_annual"
    elif r["country"] == "United_States" and r["year_type"] != "benchmark":
        key = "us_annual"
    else:
        continue
    by_year.setdefault(int(r["year"]), {})[key] = r["top10_share"]
cols = ["year", "fr_annual", "fr_benchmark", "us_annual"]
write("top10_share.csv",
      ["Derived from wid_inequality.csv (WID, sptinc992j p90p100) by scripts/derive_figure_data.py.",
       "Pre-tax national income share of the top 10%, in %. fr_benchmark: benchmark years (1820, 1850, 1880)."],
      cols, wide(by_year, cols))

# ---- France, split by the reliability of the source: est = indirect estimate (dots),
# rec = reconstruction (dashes), off = official statistics (solid line).
# The cuts follow the source breaks documented in the CSV headers. The cut year belongs to both
# segments that meet there, so that the curve is continuous, except for inequality: the 1980
# change of method stays visible.
france = {}


def put(year, col, val):
    if val not in ("", None):
        france.setdefault(int(float(year)), {})[col] = val


def split(year, val, prefix, segments):
    """segments: list of (suffix, first year, last year), both included."""
    y = int(float(year))
    for suffix, first, last in segments:
        if first <= y <= last:
            put(y, f"{prefix}_{suffix}", val)


for r in maddison:
    if r["country_code"] == "FRA":
        split(r["year"], num(r["gdp_per_capita"], 1000), "gdp",
              [("est", 1500, 1819), ("rec", 1820, 1950), ("off", 1950, 2100)])
        split(r["year"], num(r["population_thousands"], 1000), "pop",
              [("est", 1500, 1819), ("off", 1820, 2100)])
for r in read("energy_long_run.csv"):
    split(r["year"], r["France"], "e", [("rec", 0, 1950), ("off", 1950, 2100)])
for r in read("productivity.csv"):
    split(r["year"], r["y_l_FRA"], "yl", [("rec", 0, 1950), ("off", 1950, 2100)])
for r in read("wid_wealth_income.csv"):
    if r["country"] == "France":
        split(r["year"], r["k_over_y"], "ky", [("rec", 0, 1970), ("off", 1970, 2100)])
for r in wid:
    if r["country"] == "France":
        if r["year_type"] == "benchmark":
            put(r["year"], "top10_est", r["top10_share"])
        else:
            split(r["year"], r["top10_share"], "top10", [("rec", 1900, 1979), ("off", 1980, 2100)])
for r in read("hours_long_run.csv"):
    split(r["year"], r["France"], "h", [("est", 0, 1949), ("off", 1950, 2100)])

cols = ["year", "gdp_est", "gdp_rec", "gdp_off", "pop_est", "pop_off", "e_rec", "e_off",
        "yl_rec", "yl_off", "ky_rec", "ky_off", "top10_est", "top10_rec", "top10_off", "h_est", "h_off"]
write("france_by_reliability.csv",
      ["France: series split by the reliability of their source. Derived by scripts/derive_figure_data.py from",
       "maddison_gdp_population.csv, energy_long_run.csv, productivity.csv, wid_wealth_income.csv,",
       "wid_inequality.csv, hours_long_run.csv. Same units as common/figures/history/grid-*.tex.",
       "Suffixes: est = indirect estimate; rec = reconstruction; off = official statistics.",
       "Cuts: GDP per capita 1820 and 1950; population 1820; energy and productivity 1950; K/Y 1970;",
       "top 10%: benchmarks before 1900, tax data 1900-1979, distributional accounts since 1980; hours 1950."],
      cols, wide(france, cols, lambda y: y >= 1500))

# ---- France, 1950 = 100: hourly productivity, GDP per capita, hours per worker.
rows = read("france_by_reliability.csv")
base = {r["year"]: r for r in rows}["1950"]
ref = {"yl": float(base["yl_off"]), "gdp": float(base["gdp_off"]), "h": float(base["h_off"])}
series = [("yl_rec", "yl"), ("yl_off", "yl"), ("gdp_rec", "gdp"), ("gdp_off", "gdp"), ("h_off", "h")]
out = []
for r in rows:
    if int(r["year"]) < 1890:
        continue
    vals = [f"{100 * float(r[c]) / ref[k]:.1f}" if r[c] else "" for c, k in series]
    if any(vals):
        out.append([r["year"]] + vals)
write("history_indices.csv",
      ["Derived from france_by_reliability.csv by scripts/derive_figure_data.py. France, index 1950 = 100.",
       "yl: hourly productivity (Bergeaud-Cette-Lecat v2.7); gdp: GDP per capita (Maddison 2023);",
       "h: hours per worker (OWID, Penn World Table). Suffixes: rec = reconstruction, off = official statistics."],
      ["year"] + [c for c, _ in series], out)

# ---- Employment by sector, France 1400-2025, and British agriculture (selection only).
# The HRV censuses of 1954-1968 are left out for France: they overlap the INSEE series with
# another definition (see the header of the source CSV).
cols = ["year", "fr_agri_est", "fr_agri_rec", "fr_ind_rec", "fr_serv_rec",
        "fr_agri_off", "fr_ind_off", "fr_serv_off", "gb_agri"]
table = {}
for r in read("france_employment_by_sector.csv"):
    y, s = int(r["year"]), r["source_code"]
    row = table.setdefault(y, {})
    if s == "ALLEN2000_via_BG2013":
        row["fr_agri_est"] = r["agriculture"]
    elif s == "HRV2014_Mitchell" and y <= 1946:
        row.update(fr_agri_rec=r["agriculture"], fr_ind_rec=r["industry"], fr_serv_rec=r["services"])
    elif s == "INSEE_CNA2020_T6208":
        row.update(fr_agri_off=r["agriculture"], fr_ind_off=r["industry"], fr_serv_off=r["services"])
for r in read("countries_employment_by_sector.csv"):
    y, s, c = int(r["year"]), r["source_code"], r["country"]
    if (c == "England/Great Britain" and s == "BCV2013_T7B") or (c == "United Kingdom" and s == "HRV2014" and y >= 1861):
        table.setdefault(y, {})["gb_agri"] = r["agriculture"]
write("history_employment.csv",
      ["Derived by scripts/derive_figure_data.py. Share of employment (or of the labor force) by sector, in %.",
       "fr_agri_est: France, agriculture, Allen (2000) via Broadberry and Gardner (2013), indirect estimates 1400-1800.",
       "fr_*_rec: France, censuses 1856-1946, Herrendorf, Rogerson and Valentinyi (2014) after Mitchell (2007), via OWID.",
       "fr_*_off: France, INSEE, national accounts base 2020, table 6.208, domestic employment 1949-2025.",
       "gb_agri: agriculture, England (1381-1700) then Great Britain (1759-1851), Broadberry, Campbell and van Leeuwen (2013),",
       "  table 7B; United Kingdom 1861-2010, HRV (2014). Break in source and territory in 1851/1861.",
       "BREAK France: censuses (labor force) up to 1946, INSEE domestic employment afterwards."],
      cols, wide(table, cols))
print("figure data written")

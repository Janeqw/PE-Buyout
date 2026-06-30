"""Stage 0 — industry screen from downloaded data.

Combines REAL per-sector aggregates (profitability, EBITDA margin, FCF conversion, capital
intensity, leverage headroom — computed from data/processed/fundamentals.csv) with documented,
transparent QUALITATIVE LBO-suitability scores (recurring revenue, defensiveness, fragmentation,
trend, low-disruption) that are not directly observable in the data.

Out: data/processed/industry_scores.csv  (GICS group x criteria -> weighted LBO-suitability, ranked)
Run: python -m src.transform.score_industries
"""
from __future__ import annotations
import statistics as st
from ..utils.io import read_csv, write_csv

# Qualitative LBO-suitability scores (1-5) per GICS industry group — analyst judgment, documented.
# Columns: recurring revenue, defensiveness, fragmentation (buy&build), long-term trend, low disruption/reg risk
QUAL = {
 "Commercial & Professional Services": (5,4,4,3,3),
 "Health Care Equipment & Services":   (4,5,4,5,3),
 "Food, Beverage & Tobacco":           (4,5,2,2,3),
 "Consumer Staples Distribution & Retail":(4,5,2,2,3),
 "Household & Personal Products":       (4,4,2,3,3),
 "Utilities":                           (5,5,1,2,2),
 "Insurance":                           (5,4,2,3,3),
 "Financial Services":                  (4,3,3,3,3),
 "Transportation":                      (4,3,3,3,3),
 "Telecommunication Services":          (5,4,1,2,3),
 "Software & Services":                 (5,3,3,4,3),
 "Consumer Services":                   (3,3,4,3,3),
 "Media & Entertainment":               (3,2,3,3,2),
 "Capital Goods":                       (2,2,4,3,3),
 "Consumer Discretionary Distribution & Retail":(2,2,3,2,3),
 "Consumer Durables & Apparel":         (2,2,3,2,3),
 "Automobiles & Components":            (2,2,3,2,3),
 "Technology Hardware & Equipment":     (2,2,3,3,2),
 "Real Estate Management & Development":(3,2,2,2,3),
 "Equity Real Estate Investment Trusts (REITs)":(4,3,2,2,3),
 "Materials":                           (1,1,4,3,3),
 "Energy":                              (1,1,3,2,3),
 "Pharmaceuticals, Biotechnology & Life Sciences":(1,3,3,4,2),
 "Banks":                               (4,3,1,2,2),
}
QUAL_DEFAULT = (2,2,3,3,3)
QUAL_COLS = ["recurring","defensive","fragmentation","trend","low_disruption"]

# weights: data-derived criteria + qualitative criteria  (sum used to normalise)
W = {"cashflow_stability":5, "fcf_conversion":4, "low_capital_intensity":4, "leverage_headroom":2,
     "recurring":5, "defensive":5, "fragmentation":3, "trend":3, "low_disruption":2}

def med(xs):
    xs = [x for x in xs if x is not None]
    return st.median(xs) if xs else None

def f(x):
    try: return float(x)
    except (TypeError, ValueError): return None

def score_band(value, lo, hi):
    """Map a value in [lo,hi] to a 1-5 score (clamped)."""
    if value is None: return 3.0
    v = max(lo, min(hi, value))
    return 1 + 4 * (v - lo) / (hi - lo)

def main():
    fund = read_csv("data", "processed", "fundamentals.csv")
    universe = read_csv("data", "processed", "asx_universe.csv")
    full_counts = {}
    for u in universe:
        full_counts[u["gics_group"]] = full_counts.get(u["gics_group"], 0) + 1

    by = {}
    for r in fund:
        by.setdefault(r["gics_group"], []).append(r)

    rows = []
    for g, recs in by.items():
        if g in ("Not Applic", ""): continue
        eb = [f(r["ebitda"]) for r in recs]
        rev = [f(r["totalRevenue"]) for r in recs]
        margins = [f(r["ebitdaMargins"]) for r in recs]
        profitable = [1 for x in eb if x and x > 0]
        pct_prof = (len(profitable) / len(recs)) if recs else 0
        # leverage headroom: median net_debt/ebitda among profitable (low = good)
        lev = []
        for r in recs:
            e, nd = f(r["ebitda"]), f(r["net_debt"])
            if e and e > 0 and nd is not None: lev.append(nd / e)
        med_lev = med(lev)
        # fcf conversion: median fcf/ebitda among profitable
        conv = []
        for r in recs:
            e, fcf = f(r["ebitda"]), f(r["freeCashflow"])
            if e and e > 0 and fcf is not None: conv.append(fcf / e)
        med_conv = med(conv)
        # capital intensity: median capex/revenue
        capi = []
        for r in recs:
            cx, rv = f(r["capex_est"]), f(r["totalRevenue"])
            if cx is not None and rv and rv > 0: capi.append(abs(cx) / rv)
        med_capi = med(capi)
        # midcaps: market cap 300m..5bn
        midcap = sum(1 for r in recs if (f(r["marketCap"]) or 0) and 3e8 <= f(r["marketCap"]) <= 5e9)

        # data-derived 1-5 sub-scores
        s_stab = score_band(pct_prof, 0.3, 0.95)
        s_conv = score_band(med_conv, -0.2, 0.8)
        s_capi = score_band(1 - (med_capi if med_capi is not None else 0.15), 0.7, 1.0)
        s_lev  = score_band(3 - (med_lev if med_lev is not None else 2.0), -2, 3)  # low leverage -> high score
        q = QUAL.get(g, QUAL_DEFAULT)
        sub = {"cashflow_stability":s_stab, "fcf_conversion":s_conv, "low_capital_intensity":s_capi,
               "leverage_headroom":s_lev, "recurring":q[0], "defensive":q[1], "fragmentation":q[2],
               "trend":q[3], "low_disruption":q[4]}
        weighted = sum(sub[k]*W[k] for k in W)
        rows.append({
            "gics_group": g,
            "n_listed": full_counts.get(g, len(recs)),
            "n_with_data": len(recs),
            "pct_profitable": round(pct_prof, 2),
            "median_ebitda_margin": round(med(margins), 3) if med(margins) is not None else None,
            "median_net_leverage_x": round(med_lev, 2) if med_lev is not None else None,
            "median_fcf_conversion": round(med_conv, 2) if med_conv is not None else None,
            "median_capex_intensity": round(med_capi, 3) if med_capi is not None else None,
            "n_midcap_300m_5bn": midcap,
            **{f"s_{k}": round(sub[k], 2) for k in W},
            "weighted_score": round(weighted, 1),
            "pct_of_max": round(weighted / (5 * sum(W.values())) * 100, 1),
        })
    rows.sort(key=lambda r: r["weighted_score"], reverse=True)
    for i, r in enumerate(rows, 1): r["rank"] = i
    cols = (["rank","gics_group","weighted_score","pct_of_max","n_listed","n_with_data","n_midcap_300m_5bn",
             "pct_profitable","median_ebitda_margin","median_net_leverage_x","median_fcf_conversion",
             "median_capex_intensity"] + [f"s_{k}" for k in W])
    write_csv(rows, "data", "processed", "industry_scores.csv", fieldnames=cols)
    print(f"industry_scores.csv: {len(rows)} sectors ranked")
    for r in rows[:8]:
        print(f"  {r['rank']:2d}. {r['gics_group'][:42]:42}  score {r['weighted_score']:5.1f} ({r['pct_of_max']}%)  "
              f"midcaps={r['n_midcap_300m_5bn']} margin={r['median_ebitda_margin']}")

if __name__ == "__main__":
    main()

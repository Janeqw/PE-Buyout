"""Stage 1 — company screen (two-question split) from downloaded fundamentals.

Q1 (good business to own?) = financial + business quality: EBITDA margin, FCF conversion,
   low existing leverage (debt headroom), scale.
Q2 (buyable & affordable deal?) = valuation vs sector peers (cheap = good), mid-cap buyability,
   leverage headroom to add debt.

Out: data/processed/company_scores.csv  (ranked, with Q1/Q2 split and passes_both)
     data/processed/target_financials.csv (the selected illustrative target's real data)
Run: python -m src.transform.score_companies [--target CODE]
"""
from __future__ import annotations
import argparse, statistics as st
from ..utils.io import read_csv, write_csv

# investable lane: defensive / recurring-revenue services groups (Stage-0 thesis)
INVESTABLE = {
 "Commercial & Professional Services","Health Care Equipment & Services","Software & Services",
 "Consumer Services","Transportation","Insurance","Financial Services","Food, Beverage & Tobacco",
 "Utilities","Telecommunication Services","Household & Personal Products",
 "Consumer Staples Distribution & Retail",
}
MCAP_MIN, MCAP_MAX = 2e8, 5e9      # mid-cap, single-sponsor financeable

def f(x):
    try: return float(x)
    except (TypeError, ValueError): return None

def clamp(v, lo, hi): return max(lo, min(hi, v))
def band(v, lo, hi):  # -> 0..100
    if v is None: return 50.0
    return clamp((v - lo) / (hi - lo), 0, 1) * 100

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--target", default=None); a = ap.parse_args()
    fund = read_csv("data", "processed", "fundamentals.csv")

    pool = []
    for r in fund:
        eb, rev, mc = f(r["ebitda"]), f(r["totalRevenue"]), f(r["marketCap"])
        evx = f(r["enterpriseToEbitda"])
        if not (eb and eb > 0 and rev and rev > 0 and mc): continue
        if not (MCAP_MIN <= mc <= MCAP_MAX): continue
        if r["gics_group"] not in INVESTABLE: continue
        if evx is None or not (0 < evx < 40): continue
        r["_eb"], r["_rev"], r["_mc"], r["_evx"] = eb, rev, mc, evx
        r["_margin"] = f(r["ebitdaMargins"])
        nd = f(r["net_debt"]); r["_lev"] = (nd / eb) if nd is not None else None
        fcf = f(r["freeCashflow"]); r["_conv"] = (fcf / eb) if fcf is not None else None
        pool.append(r)

    # sector median EV/EBITDA within the pool (peer anchor for undervaluation)
    by = {}
    for r in pool: by.setdefault(r["gics_group"], []).append(r["_evx"])
    grp_med = {g: st.median(v) for g, v in by.items() if v}

    for r in pool:
        # Q1 business quality
        q_margin = band(r["_margin"], 0.05, 0.40)
        q_conv   = band(r["_conv"], 0.0, 0.9)
        q_lev    = band(2.5 - (r["_lev"] if r["_lev"] is not None else 2.0), -1.0, 3.0)  # low leverage -> high
        q_scale  = band((r["_rev"]), 1e8, 2e9)
        Q1 = round(0.35*q_margin + 0.25*q_conv + 0.25*q_lev + 0.15*q_scale, 1)
        # Q2 deal feasibility / valuation
        peer = grp_med.get(r["gics_group"])
        disc = (peer - r["_evx"]) / peer if peer else 0       # cheaper than peers -> +
        d_val  = band(disc, -0.6, 0.6)
        d_size = band(-abs(r["_mc"] - 1.2e9), -2e9, 0)         # sweet-spot ~A$1.2bn
        d_lev  = band(2.5 - (r["_lev"] if r["_lev"] is not None else 2.0), -1.0, 3.0)
        Q2 = round(0.55*d_val + 0.25*d_size + 0.20*d_lev, 1)
        r["Q1_business_quality"] = Q1
        r["Q2_buyable_affordable"] = Q2
        r["combined"] = round((Q1 + Q2) / 2, 1)
        r["peer_ev_ebitda"] = round(peer, 1) if peer else None
        r["passes_both"] = "yes" if (Q1 >= 55 and Q2 >= 55) else "no"

    pool.sort(key=lambda r: (r["passes_both"] == "yes", r["combined"]), reverse=True)
    out = []
    for i, r in enumerate(pool, 1):
        out.append({
            "rank": i, "code": r["code"], "name": r.get("asx_name") or r.get("longName"),
            "gics_group": r["gics_group"],
            "market_cap_m": round(r["_mc"]/1e6, 0), "ev_ebitda": round(r["_evx"], 1),
            "peer_ev_ebitda": r["peer_ev_ebitda"],
            "ebitda_margin": round(r["_margin"], 3) if r["_margin"] is not None else None,
            "net_leverage_x": round(r["_lev"], 2) if r["_lev"] is not None else None,
            "fcf_conversion": round(r["_conv"], 2) if r["_conv"] is not None else None,
            "Q1_business_quality": r["Q1_business_quality"],
            "Q2_buyable_affordable": r["Q2_buyable_affordable"],
            "combined": r["combined"], "passes_both": r["passes_both"],
        })
    write_csv(out, "data", "processed", "company_scores.csv",
              fieldnames=list(out[0].keys()) if out else ["rank"])
    print(f"company_scores.csv: {len(out)} candidates screened (pool from {len(fund)} with data)")
    print("  top 12 by combined score (two-question):")
    for r in out[:12]:
        print(f"   {r['rank']:2d}. {r['code']:5} {str(r['name'])[:26]:26} {r['gics_group'][:26]:26} "
              f"EV/EBITDA {r['ev_ebitda']:>5}x (peer {r['peer_ev_ebitda']}) Q1={r['Q1_business_quality']} "
              f"Q2={r['Q2_buyable_affordable']} both={r['passes_both']}")
    # where does SIQ sit?
    siq = next((r for r in out if r["code"] == "SIQ"), None)
    if siq: print(f"  SIQ: rank {siq['rank']}, Q1={siq['Q1_business_quality']} Q2={siq['Q2_buyable_affordable']} "
                  f"EV/EBITDA {siq['ev_ebitda']}x (peer {siq['peer_ev_ebitda']}) -> {siq['passes_both']}")

    # select target
    chosen_code = a.target or (next((r["code"] for r in out if r["passes_both"] == "yes"), None)
                               or (out[0]["code"] if out else None))
    chosen = next((r for r in fund if r["code"] == chosen_code), None)
    if chosen:
        tf = [{"field": k, "value": chosen.get(k)} for k in
              ["code","asx_name","longName","gics_group","sector","industry","currentPrice","marketCap",
               "sharesOutstanding","totalRevenue","ebitda","ebitdaMargins","net_debt","totalDebt",
               "totalCash","freeCashflow","capex_est","enterpriseToEbitda","fiftyTwoWeekHigh",
               "fiftyTwoWeekLow","trailingPE","beta"]]
        write_csv(tf, "data", "processed", "target_financials.csv", fieldnames=["field", "value"])
        print(f"  selected target -> {chosen_code} ({chosen.get('asx_name')}) -> target_financials.csv")

if __name__ == "__main__":
    main()

"""Side-by-side LBO comparison of shortlisted targets, using the SAME logic as the Excel model
(30% premium; base exit = entry multiple / zero expansion; senior 3.5x + mezz 1.0x; 75% sweep).
Reads each candidate's REAL data from data/raw/fundamentals/<CODE>.json and the screen's peer
multiple from data/processed/company_scores.csv.

Run: python compare_targets.py EQT JIN TUA   (default: EQT JIN TUA)
Out: data/processed/target_comparison.csv
"""
import sys, json, csv, os

DEBT = dict(senior_x=3.5, mezz_x=1.0, senior_margin=0.04, mezz_rate=0.12, amort_pct=0.01,
            sweep_pct=0.75, min_cash=15.0, txn_fee=0.02, fin_fee=0.025, premium=0.30, hurdle=0.20,
            lev_cov=6.0)
BASE_RATE = 0.0431
SCEN = {"Base":(0.060,0.0000), "Upside":(0.080,0.0020), "Downside":(0.020,-0.0030), "Stress":(-0.020,-0.0060)}
RADD = {"Base":0.0,"Upside":0.0,"Downside":0.01,"Stress":0.02}

def num(x):
    try: return float(x)
    except (TypeError, ValueError): return None

def load(code):
    d = json.load(open(f"data/raw/fundamentals/{code}.json", encoding="utf-8"))
    rev = num(d.get("totalRevenue")); eb = num(d.get("ebitda")); cap = num(d.get("capex_est"))
    peer = None
    for r in csv.DictReader(open("data/processed/company_scores.csv", encoding="utf-8")):
        if r["code"] == code: peer = num(r["peer_ev_ebitda"]); break
    return dict(code=code, name=(d.get("asx_name") or d.get("longName") or code),
        sector=d.get("gics_group"), price=num(d.get("currentPrice")),
        shares=(num(d.get("sharesOutstanding")) or 0)/1e6, nd=(num(d.get("net_debt")) or 0)/1e6,
        eb=eb/1e6, rev=rev/1e6, margin=(eb/rev if rev else None),
        capex_pct=(abs(cap)/rev if (cap and rev) else 0.04), fcf=(num(d.get("freeCashflow")) or 0)/1e6,
        evx=num(d.get("enterpriseToEbitda")), peer=peer, beta=num(d.get("beta")),
        hi=num(d.get("fiftyTwoWeekHigh")), lo=num(d.get("fiftyTwoWeekLow")),
        mcap=(num(d.get("marketCap")) or 0)/1e6)

def lbo(t):
    p, d = DEBT["premium"], DEBT
    em = (t["price"]*(1+p)*t["shares"] + t["nd"]) / t["eb"]       # entry multiple (premium-incl)
    sen0 = d["senior_x"]*t["eb"]; mez0 = d["mezz_x"]*t["eb"]; newdebt = sen0+mez0
    oe = t["price"]*(1+p)*t["shares"]; ev = oe + t["nd"]
    uses = oe + t["nd"] + d["txn_fee"]*ev + d["fin_fee"]*newdebt + d["min_cash"]
    speq = uses - newdebt
    da_pct, nwc_pct, tax = 0.03, 0.03, 0.30
    def run(scn, prem=p, exit_mult=None):
        g, ms = SCEN[scn]; senr = BASE_RATE + d["senior_margin"] + RADD[scn]
        xm = exit_mult if exit_mult is not None else (em if scn=="Base" else
              em*1.10 if scn=="Upside" else em*0.80 if scn=="Downside" else em*0.65)
        rev=[t["rev"]]; eb=[t["eb"]]
        for k in range(1,6): r=t["rev"]*(1+g)**k; rev.append(r); eb.append(r*(t["margin"]+ms*k))
        so,mo,co=sen0,mez0,d["min_cash"]; lev=[(newdebt-d["min_cash"])/t["eb"]]; dscrs=[]
        for k in range(1,6):
            i=senr*so+d["mezz_rate"]*mo; ebit=eb[k]-rev[k]*da_pct; tx=max(0,tax*(ebit-i))
            cf=eb[k]-tx-rev[k]*t["capex_pct"]-nwc_pct*(rev[k]-rev[k-1]); cfp=cf-i
            mand=min(d["amort_pct"]*sen0,so); sw=d["sweep_pct"]*max(cfp-mand,0)
            ss=min(sw,so-mand); m2=min(sw-ss,mo); so=so-mand-ss; mo=mo-m2; co=co+(cfp-mand-ss-m2)
            lev.append((so+mo-co)/eb[k]); dscrs.append(cf/(i+mand))
        exeq=eb[5]*xm-(so+mo-co); moic=exeq/speq
        irr=(moic**(1/5)-1) if moic>0 else -1
        return dict(irr=irr,moic=moic,exeq=exeq,peak_lev=max(lev),min_dscr=min(dscrs),
                    ebitda_growth=em*(eb[5]-t["eb"]), debt_paydown=(newdebt-d["min_cash"])-(so+mo-co))
    res={s:run(s) for s in SCEN}
    # break-even premium (base): IRR=hurdle
    exeq_base=res["Base"]["exeq"]; tgt=exeq_base/((1+d["hurdle"])**5)
    A=t["shares"]*t["price"]*(1+d["txn_fee"]); const=t["nd"]*(1+d["txn_fee"])+d["fin_fee"]*newdebt+d["min_cash"]-newdebt
    be=(tgt-const)/A-1
    return dict(entry_mult=em, sponsor_eq=speq, entry_ev=ev, net_lev=(newdebt-d["min_cash"])/t["eb"],
                newdebt=newdebt, res=res, break_even=be)

def main():
    codes = sys.argv[1:] or ["EQT","JIN","TUA"]
    rows=[]
    for c in codes:
        t=load(c); m=lbo(t)
        verdict=("Conditional Proceed" if m["break_even"]>=DEBT["premium"]
                 else "Marginal (pay < %d%%)"%round(m["break_even"]*100) if m["break_even"]>0 else "Pass (too dear)")
        rows.append(dict(code=c, name=t["name"][:24], sector=(t["sector"] or "")[:22],
            mcap=round(t["mcap"]), margin=round(t["margin"]*100,1), fcf_conv=round(t["fcf"]/t["eb"]*100),
            beta=t["beta"], net_lev_now=round(t["nd"]/t["eb"],1), evx=t["evx"], peer=t["peer"],
            disc_peer=round((t["peer"]-t["evx"])/t["peer"]*100) if t["peer"] else None,
            px_vs_hi=round((t["price"]/t["hi"]-1)*100) if t["hi"] else None,
            entry_mult=round(m["entry_mult"],1), sponsor_eq=round(m["sponsor_eq"]),
            entry_lev=round(m["net_lev"],2),
            base_irr=round(m["res"]["Base"]["irr"]*100,1), base_moic=round(m["res"]["Base"]["moic"],2),
            down_irr=round(m["res"]["Downside"]["irr"]*100,1), stress_irr=round(m["res"]["Stress"]["irr"]*100,1),
            be_prem=round(m["break_even"]*100,1), peak_lev=round(m["res"]["Base"]["peak_lev"],2),
            min_dscr=round(m["res"]["Base"]["min_dscr"],2), verdict=verdict))
    cols=list(rows[0].keys())
    with open("data/processed/target_comparison.csv","w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=cols); w.writeheader(); w.writerows(rows)
    # print
    print(f"{'metric':22}"+"".join(f"{r['code']:>16}" for r in rows))
    def line(lbl,key,fmt="{}"):
        print(f"{lbl:22}"+"".join(f"{fmt.format(r[key]):>16}" for r in rows))
    line("Company","name"); line("Sector","sector"); line("Market cap A$m","mcap")
    line("EBITDA margin %","margin"); line("FCF conversion %","fcf_conv"); line("Beta","beta")
    line("Net lev now (x)","net_lev_now"); line("EV/EBITDA now","evx"); line("Peer EV/EBITDA","peer")
    line("Disc to peer %","disc_peer"); line("Price vs 52w-hi %","px_vs_hi")
    print("-"*22+"-"*16*len(rows))
    line("Entry mult (30%)","entry_mult"); line("Sponsor equity A$m","sponsor_eq"); line("Entry net lev x","entry_lev")
    line("Base IRR %","base_irr"); line("Base MOIC x","base_moic")
    line("Downside IRR %","down_irr"); line("Stress IRR %","stress_irr")
    line("Break-even prem %","be_prem"); line("Peak lev x","peak_lev"); line("Min DSCR x","min_dscr")
    line("VERDICT","verdict")
    print("\n-> data/processed/target_comparison.csv")

if __name__ == "__main__":
    main()

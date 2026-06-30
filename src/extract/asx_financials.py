"""Extract per-company fundamentals for the ASX universe via yfinance (free Yahoo data).

Cached, resumable, rate-limited. Each ticker -> data/raw/fundamentals/<CODE>.json (skipped if
already cached). A consolidated table is written to data/processed/fundamentals.csv from whatever
is cached, so transforms can run on partial coverage and a full pull can resume across runs.

Run:  python -m src.extract.asx_financials [--limit N] [--groups "A,B"] [--refresh] [--consolidate-only]
"""
from __future__ import annotations
import sys, time, json, argparse, warnings
warnings.filterwarnings("ignore")
from ..utils.io import load_config, read_csv, write_csv, write_json, read_json, path, ensure_dir
from ..utils.sources_log import log_source

FIELDS = ["longName","sector","industry","marketCap","sharesOutstanding","currentPrice",
          "regularMarketPrice","totalRevenue","ebitda","ebitdaMargins","operatingMargins",
          "grossMargins","totalDebt","totalCash","freeCashflow","operatingCashflow",
          "enterpriseValue","enterpriseToEbitda","trailingPE","beta",
          "fiftyTwoWeekHigh","fiftyTwoWeekLow"]

def pull_one(code: str, retries: int = 2):
    import yfinance as yf
    last = None
    for attempt in range(retries + 1):
        try:
            info = yf.Ticker(code + ".AX").info or {}
            rec = {k: info.get(k) for k in FIELDS}
            rec["code"] = code
            td, tc = rec.get("totalDebt"), rec.get("totalCash")
            rec["net_debt"] = (td - tc) if (td is not None and tc is not None) else None
            ocf, fcf = rec.get("operatingCashflow"), rec.get("freeCashflow")
            rec["capex_est"] = (ocf - fcf) if (ocf is not None and fcf is not None) else None
            return rec
        except Exception as e:
            last = e; time.sleep(0.5 * (attempt + 1))
    return {"code": code, "error": f"{type(last).__name__}: {last}"}

def consolidate() -> int:
    raw_dir = path("data", "raw", "fundamentals")
    import os
    rows = []
    if os.path.isdir(raw_dir):
        for fn in sorted(os.listdir(raw_dir)):
            if fn.endswith(".json"):
                rec = read_json("data", "raw", "fundamentals", fn)
                if rec and not rec.get("error"):
                    rows.append(rec)
    fields = ["code","asx_name","longName","sector","industry","gics_group","marketCap","sharesOutstanding",
              "currentPrice","totalRevenue","ebitda","ebitdaMargins","operatingMargins",
              "totalDebt","totalCash","net_debt","freeCashflow","operatingCashflow","capex_est",
              "enterpriseValue","enterpriseToEbitda","trailingPE","beta",
              "fiftyTwoWeekHigh","fiftyTwoWeekLow"]
    # attach GICS group from the universe
    gics = {r["code"]: r["gics_group"] for r in read_csv("data", "processed", "asx_universe.csv")}
    for r in rows:
        r["gics_group"] = gics.get(r["code"], "")
    write_csv(rows, "data", "processed", "fundamentals.csv", fieldnames=fields)
    return len(rows)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--groups", type=str, default=None, help="comma-separated GICS groups to restrict to")
    ap.add_argument("--refresh", action="store_true")
    ap.add_argument("--consolidate-only", action="store_true")
    a = ap.parse_args()

    if a.consolidate_only:
        n = consolidate(); print(f"consolidated {n} cached fundamentals -> data/processed/fundamentals.csv"); return

    cfg = load_config()["company_fundamentals"]
    rl = cfg.get("rate_limit_seconds", 0.15); retries = cfg.get("retries", 2)
    universe = read_csv("data", "processed", "asx_universe.csv")
    if not universe:
        print("Run src.extract.asx_listed first (no asx_universe.csv).", file=sys.stderr); sys.exit(2)
    if a.groups:
        keep = {g.strip() for g in a.groups.split(",")}
        universe = [u for u in universe if u["gics_group"] in keep]
    if a.limit:
        universe = universe[:a.limit]

    ensure_dir(path("data", "raw", "fundamentals"))
    done = ok = fail = 0; total = len(universe)
    for u in universe:
        code = u["code"]; jp = ("data", "raw", "fundamentals", f"{code}.json")
        if not a.refresh and read_json(*jp) is not None:
            done += 1; continue
        rec = pull_one(code, retries)
        rec["gics_group"] = u["gics_group"]; rec["asx_name"] = u["name"]
        write_json(rec, *jp)
        if rec.get("error"): fail += 1
        else: ok += 1
        done += 1
        if done % 50 == 0:
            print(f"  {done}/{total}  (new ok={ok} fail={fail})", flush=True)
        time.sleep(rl)
    n = consolidate()
    log_source("company_fundamentals", "yfinance (.AX)", n, f"ok={ok} fail={fail} of {total}")
    print(f"fundamentals: pulled new ok={ok} fail={fail}; consolidated {n} -> data/processed/fundamentals.csv")

if __name__ == "__main__":
    main()

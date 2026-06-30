"""Extract the RBA cash rate target (base-rate proxy for debt pricing).

Best-effort: fetch RBA F1.1, take the latest cash-rate-target value; else use the configured
fallback (clearly flagged). Writes data/processed/debt_terms.csv.
Run:  python -m src.extract.rba
"""
from __future__ import annotations
import sys, requests, datetime
from ..utils.io import load_config, write_csv, path, ensure_dir, today
from ..utils.sources_log import log_source

UA = {"User-Agent": "Mozilla/5.0 (research)"}

def fetch_cash_rate(cfg) -> tuple[float, str]:
    src = cfg["rba_cash_rate"]
    try:
        r = requests.get(src["url"], headers=UA, timeout=30); r.raise_for_status()
        raw = src["output_raw"].format(date=today())
        ensure_dir(path(*raw.split("/")[:-1]))
        with open(path(raw), "w", encoding="utf-8") as f: f.write(r.text)
        # find the last row with a numeric first-data column (cash rate target series)
        val = None
        for line in r.text.splitlines():
            parts = [p.strip() for p in line.split(",")]
            if len(parts) >= 2:
                try:
                    cand = float(parts[1])
                    if 0 <= cand <= 25: val = cand
                except ValueError:
                    pass
        if val is not None:
            log_source("rba_cash_rate", src["url"], 1, f"cash_rate={val}%")
            return val / 100.0, "RBA F1.1 (public)"
    except Exception as e:
        print(f"  RBA fetch failed: {type(e).__name__}: {e}", file=sys.stderr)
    return float(src.get("fallback_value", 0.04)), "FALLBACK (RBA unreachable) — flagged"

def main():
    cfg = load_config()
    rate, basis = fetch_cash_rate(cfg)
    rows = [
        {"item": "base_rate", "value": round(rate, 4), "basis": basis},
        {"item": "senior_margin", "value": 0.040, "basis": "TLB +300-450bps (public commentary)"},
        {"item": "mezz_rate_all_in", "value": 0.120, "basis": "Mezzanine 11-14% (public commentary)"},
    ]
    write_csv(rows, "data", "processed", "debt_terms.csv", fieldnames=["item", "value", "basis"])
    print(f"base rate = {rate*100:.2f}% ({basis}) -> data/processed/debt_terms.csv")

if __name__ == "__main__":
    main()

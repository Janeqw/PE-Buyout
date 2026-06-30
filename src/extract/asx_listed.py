"""Extract the full ASX-listed company directory (codes, names, GICS group, market cap).

Public, free source (ASX research directory). Discover-don't-assume: try the configured URL,
then a fallback, else exit with a manual-download instruction. Never fabricate.

Run:  python -m src.extract.asx_listed
Out:  data/raw/asx_listed_companies_<date>.csv   (raw, date-stamped)
      data/processed/asx_universe.csv            (normalised: code,name,gics_group,listing_date,market_cap)
"""
from __future__ import annotations
import sys, requests
from ..utils.io import load_config, parse_csv_text, write_csv, path, ensure_dir, today
from ..utils.sources_log import log_source

UA = {"User-Agent": "Mozilla/5.0 (research; ASX LBO screen)"}

def _to_float(x):
    if x is None: return None
    s = str(x).replace("$", "").replace(",", "").strip()
    try: return float(s)
    except ValueError: return None

def fetch_directory(cfg) -> list[dict]:
    src = cfg["asx_listed_companies"]
    for url in (src["url"], src.get("fallback_url")):
        if not url: continue
        try:
            r = requests.get(url, headers=UA, timeout=30)
            r.raise_for_status()
            # raw cache (date-stamped)
            raw = src["output_raw"].format(date=today())
            ensure_dir(path(*raw.split("/")[:-1]))
            with open(path(raw), "w", encoding="utf-8") as f:
                f.write(r.text)
            rows = parse_csv_text(r.text)
            if rows:
                log_source("asx_listed_companies", url, len(rows))
                return rows
        except Exception as e:
            print(f"  source failed ({url[:60]}...): {type(e).__name__}: {e}", file=sys.stderr)
    print("MANUAL DOWNLOAD NEEDED: save the ASX listed-companies CSV to "
          "data/raw/asx_listed_companies_<date>.csv and re-run.", file=sys.stderr)
    sys.exit(2)

def normalise(rows: list[dict]) -> list[dict]:
    out = []
    for r in rows:
        # markit format: "ASX code","Company name","GICs industry group","Listing date","Market Cap"
        code = (r.get("ASX code") or r.get("ASX Code") or r.get("Code") or "").strip()
        name = (r.get("Company name") or r.get("Company Name") or "").strip()
        gics = (r.get("GICs industry group") or r.get("GICS industry group") or "").strip()
        if not code:
            continue
        out.append({
            "code": code,
            "name": name,
            "gics_group": gics or "Not Applic",
            "listing_date": (r.get("Listing date") or "").strip(),
            "market_cap": _to_float(r.get("Market Cap")),
        })
    return out

def main():
    cfg = load_config()
    rows = fetch_directory(cfg)
    universe = normalise(rows)
    write_csv(universe, "data", "processed", "asx_universe.csv",
              fieldnames=["code", "name", "gics_group", "listing_date", "market_cap"])
    print(f"ASX universe: {len(universe)} companies -> data/processed/asx_universe.csv")

if __name__ == "__main__":
    main()

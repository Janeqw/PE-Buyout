"""Append a dated provenance line to data/processed/sources_log.csv for every fetch."""
from __future__ import annotations
import os, csv, datetime
from .io import path, ensure_dir

LOG = ("data", "processed", "sources_log.csv")

def log_source(name: str, url: str, rows: int, note: str = "") -> None:
    p = path(*LOG); ensure_dir(os.path.dirname(p))
    new = not os.path.exists(p)
    with open(p, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["fetched_at", "source", "url", "rows", "note"])
        w.writerow([datetime.datetime.now().isoformat(timespec="seconds"), name, url, rows, note])

"""Shared IO helpers: project paths, config, date-stamped raw cache, source logging."""
from __future__ import annotations
import os, json, csv, datetime, io as _io
import yaml

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

def path(*parts) -> str:
    return os.path.join(ROOT, *parts)

def ensure_dir(p: str) -> str:
    os.makedirs(p, exist_ok=True)
    return p

def today() -> str:
    return datetime.date.today().isoformat()

def load_config(name: str = "sources.yaml") -> dict:
    with open(path("config", name), "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def write_json(obj, *parts) -> str:
    p = path(*parts); ensure_dir(os.path.dirname(p))
    with open(p, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2, default=str)
    return p

def read_json(*parts):
    p = path(*parts)
    if not os.path.exists(p):
        return None
    with open(p, "r", encoding="utf-8") as f:
        return json.load(f)

def write_csv(rows: list[dict], *parts, fieldnames=None) -> str:
    p = path(*parts); ensure_dir(os.path.dirname(p))
    if not rows:
        open(p, "w").close(); return p
    fieldnames = fieldnames or list(rows[0].keys())
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k) for k in fieldnames})
    return p

def read_csv(*parts) -> list[dict]:
    p = path(*parts)
    if not os.path.exists(p):
        return []
    with open(p, "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def parse_csv_text(text: str) -> list[dict]:
    return list(csv.DictReader(_io.StringIO(text)))

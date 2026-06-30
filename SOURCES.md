# SOURCES

Source register for the data-driven ASX take-private LBO. **Company data is real and pulled by the
pipeline; LBO assumptions are illustrative.** Educational only — not investment advice, and not a claim
about any real transaction. EQT is independent and not in any announced deal.

## Pipeline data sources (public, free)

| # | Data | Source | Method | Output |
|---|---|---|---|---|
| 1 | ASX listed-company directory (1,838 cos: code, name, GICS group, market cap) | ASX research directory | HTTP CSV | `data/raw/asx_listed_companies_*.csv` → `data/processed/asx_universe.csv` |
| 2 | Per-company fundamentals (price, shares, revenue, EBITDA, margins, debt, cash, FCF, EV/EBITDA, sector, beta, 52-wk range) | Yahoo Finance (`.AX` tickers) | `yfinance` | `data/raw/fundamentals/<CODE>.json` → `data/processed/fundamentals.csv` |
| 3 | Base rate (cash-rate proxy for debt pricing) | Reserve Bank of Australia, table F1.1 | HTTP CSV | `data/processed/debt_terms.csv` (pulled: **4.31%**) |

Every fetch is logged to `data/processed/sources_log.csv`. Config: `config/sources.yaml`.
Full pull: **1,838 / 1,838 companies, 0 failures.**

## Selected target — EQT Holdings (Equity Trustees, ASX: EQT) — real figures used

| Item | Value | Source |
|---|---|---|
| Current share price | A$16.42 | Yahoo Finance via `yfinance`, ~30 Jun 2026 |
| 52-week range | A$14.70 – A$34.76 (~53% below high) | Yahoo Finance |
| Shares outstanding | 26.79m | Yahoo Finance |
| Market capitalisation | ~A$440m | derived |
| Revenue | A$193.0m | Yahoo Finance fundamentals |
| EBITDA | A$70.7m (36.6% margin) | Yahoo Finance fundamentals |
| Free cash flow / capex | A$46.9m / A$7.1m | Yahoo Finance cash flow |
| Net debt | **−A$71.5m (net cash)**; cash A$230m, debt A$159m | Yahoo Finance balance sheet |
| Beta | 0.11 | Yahoo Finance |
| Current EV/EBITDA | ~5.2× | derived |
| Peer anchor | ~7.5× (screen-pool median, Financial Services) | `data/processed/company_scores.csv` |

> **Reconcile before any real use.** Yahoo/`yfinance` is a free aggregator; figures should be reconciled to
> EQT's statutory accounts (the "EBITDA" definition and net-debt build can differ). The ~53% price decline
> is the #1 DD item — confirm it reflects a mispricing, not a structural earnings decline. (External
> analyst sentiment was Strong Buy with a ~A$37.74 target — to be tested, not relied upon.)

## Illustrative assumptions (modelling choices, in `config/assumptions.yaml`)

- Debt: senior 3.5× + mezzanine 1.0× EBITDA; 1% mandatory amortisation; 75% cash sweep; senior margin +400bps; mezz 12%.
- Scenarios: growth, margin step, exit multiple (base = entry multiple, zero expansion), rate add-on.
- Fees: transaction 2.0% of EV; financing 2.5% of new debt. Tax 30%. Hurdle 20%.

## Source links

- ASX listed-company directory — https://asx.api.markitdigital.com/asx-research/1.0/companies/directory/file
- Yahoo Finance (EQT) — https://finance.yahoo.com/quote/EQT.AX/
- RBA cash rate (F1.1) — https://www.rba.gov.au/statistics/tables/

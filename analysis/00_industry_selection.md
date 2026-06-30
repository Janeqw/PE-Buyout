# Stage 0 — Industry selection (from real ASX data)

**Illustrative / educational. Not investment advice.** Built by the data pipeline: the ASX listed-company
directory (1,838 companies) plus per-company fundamentals (Yahoo Finance via `yfinance`) are scored by
`src/transform/score_industries.py` → `data/processed/industry_scores.csv`. We *derive* the lane from data,
not assertion.

## How the screen works

Each GICS industry group is scored on eight LBO-suitability criteria. Four are **computed from the real
data** (profitability, EBITDA margin, FCF conversion, leverage headroom); four are **documented analyst
judgments** the data can't observe (recurring revenue, defensiveness, fragmentation/buy-and-build, trend,
disruption). Weights emphasise what carries debt: cash-flow stability and recurring revenue (×5), FCF
conversion (×4), defensiveness (×5).

## Result — all 26 sectors ranked (top and bottom)

| Rank | GICS industry group | Score | % of max | Mid-caps | Median margin | Median net lev |
|---|---|---:|---:|---:|---:|---:|
| 1 | **Insurance** | 137.0 | **83%** | 5 | 10.9% | net cash |
| 2 | **Commercial & Professional Services** | 133.8 | 81% | 6 | 5.0% | 1.3× |
| 3 | **Consumer Staples Distribution & Retail** | 124.4 | 75% | 2 | 4.7% | 4.6× |
| 4 | Consumer Services | 117.4 | 71% | 14 | 10.5% | 3.1× |
| 5 | Telecommunication Services | 117.4 | 71% | 5 | 12.8% | 2.3× |
| 6 | Utilities | 116.7 | 71% | 1 | 7.6% | 2.4× |
| 7 | Health Care Equipment & Services | 113.6 | 69% | 15 | — | 1.7× |
| 8 | Software & Services | 113.2 | 69% | 19 | — | net cash |
| … | … | … | … | … | … | … |
| 13 | Financial Services *(EQT's group)* | 104.1 | 63% | 27 | — | net cash |
| … | … | … | … | … | … | … |
| 22 | Banks | 83.8 | 51% | 6 | — | — |
| 23 | Pharmaceuticals, Biotech & Life Sciences | 76.8 | 47% | 9 | — | 0.4× |
| **25** | **Materials** | **67.3** | **41%** | 98 | — | net cash |
| **26** | **Energy** | **61.9** | **38%** | 16 | — | net cash |

*Full table: `data/processed/industry_scores.csv`.*

## What the data says

- **The defensive, recurring-revenue services lanes win** — Insurance, Commercial & Professional Services,
  Consumer Staples, Consumer Services, Telecom and Utilities fill the top six. These are the stable,
  cash-generative, debt-friendly economics an LBO needs.
- **The cyclical commodity sectors lose** — **Materials (781 listed) and Energy rank dead last (41%, 38%)**.
  This matters on the ASX, where resources dominate by count; the screen correctly rejects them because
  commodity-price volatility wrecks the cash-flow predictability that debt service requires.
- **Pharma/biotech and pre-profit tech score low** — binary or unprofitable cash flows, as expected.

## Carrying into Stage 1

The company screen ([01_company_screening.md](01_company_screening.md)) spans the **investable
recurring-services lanes** (the top groups plus the fee-based corners of Financial Services). A note on
granularity: GICS groups are coarse — the broad **Financial Services** bucket ranks mid (13th) because it
mixes lenders, diversified financials and unprofitable names, but its **trustee / fiduciary** niche
(recurring fees, asset-light, net cash) has top-tier LBO economics. The company screen confirms this at the
name level — which is how the selected target, **Equity Trustees (EQT)**, surfaces despite its parent GICS
group's middling average.

> Data is real (ASX directory + Yahoo Finance fundamentals, ~Jun 2026). The qualitative criteria are
> documented analyst judgments, labelled as such. Methodology demonstration, not investment advice.

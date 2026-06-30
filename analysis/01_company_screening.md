# Stage 1 — Company screening (from real ASX data)

**Illustrative / educational. Not investment advice.** Built by `src/transform/score_companies.py` from the
downloaded fundamentals of all 1,838 ASX-listed companies → `data/processed/company_scores.csv`. The screen
answers two questions and shows the split.

## The two questions

> **Q1 — Is it a good business to own?** (financial + business quality: EBITDA margin, FCF conversion, low
> existing leverage, scale)
> **Q2 — Can we actually buy it, and will the numbers work?** (valuation vs sector peers, mid-cap
> buyability, leverage headroom to add debt)

A target must pass **both** (each ≥ 55/100). **Candidate pool:** profitable, mid-cap (A$200m–5bn), in the
investable defensive/recurring-services lanes. **86 companies** met the pool filters; **14 passed both
questions.**

## The 14 that pass both (real data)

| # | Code | Company | Sector | EV/EBITDA | Peer | Q1 | Q2 | Note |
|---|---|---|---|---:|---:|---:|---:|---|
| 1 | OBL | Omni Bridgeway | Financial Services | 4.7× | 7.5× | 86 | 80 | **Excluded — litigation funding (lumpy cash flows)** |
| 2 | NXL | Nuix | Software & Services | 6.0× | 18.9× | 67 | 90 | Cheap, but troubled/volatile |
| 3 | TUA | Tuas | Telecom | 10.1× | 12.4× | 75 | 80 | Recurring, but capital-intensive |
| 4 | RPL | Regal Partners | Financial Services | 3.9× | 7.5× | 67 | 88 | Cheap, but AUM/performance-fee linked |
| 5 | WEB | Web Travel Group | Consumer Services | 7.6× | 11.7× | 68 | 87 | Travel — cyclical |
| **6** | **EQT** | **Equity Trustees** | **Financial Services** | **5.2×** | **7.5×** | **76** | **77** | **SELECTED — recurring, net cash, defensive** |
| 7 | HLO | Helloworld Travel | Consumer Services | 4.2× | 11.7× | 64 | 88 | Travel — cyclical |
| 8 | TWR | Tower | Insurance | 5.3× | 10.3× | 63 | 86 | Insurance — catastrophe risk |
| 9 | JIN | Jumbo Interactive | Consumer Services | 6.0× | 11.7× | 71 | 78 | Lottery SaaS — strong alternative |

*Full table: `data/processed/company_scores.csv`.*

## Selection — quant screen, then analyst overlay

The quant screen ranks **OBL (Omni Bridgeway)** top, but litigation funding has **lumpy, unpredictable cash
flows** (its FCF is dominated by one-off case settlements) — the opposite of what debt service needs. The
screen measures static metrics, not cash-flow *recurrence*; so an analyst overlay excludes OBL and the
market-linked fund managers (RPL) and cyclical travel names (WEB, HLO).

**The top *recurring-cash-flow* candidate is Equity Trustees (EQT).** It pairs the best business quality
(Q1 = 76) with a genuinely cheap, buyable price (Q2 = 77):

| Why EQT passes Q1 (good business) | Real figure |
|---|---|
| EBITDA margin | ~37% |
| FCF conversion | strong (FCF A$46.9m on A$70.7m EBITDA) |
| Existing leverage | **net cash** (−A$71.5m) — huge debt headroom |
| Recurring revenue | multi-decade trustee/fiduciary mandates |
| Beta | **0.11** — about as defensive as the ASX offers |

| Why EQT passes Q2 (buyable & affordable) | Real figure |
|---|---|
| EV/EBITDA vs peer | **5.2× vs ~7.5×** — undervalued |
| Depressed vs own history | **~53% below** the 52-wk high (A$34.76 → A$16.42) |
| Analyst view (to test, not rely on) | Strong Buy, ~A$37.74 target |
| Size | A$440m market cap — single-sponsor financeable |
| Entry at a 30% premium | **7.1×** — *still below* the ~7.5× peer |

## The two-question split in action — the foil

The screen's value is what it *rejects*. **SmartGroup (SIQ)** — an excellent business many would target —
ranks **23rd: Q1 = 70 (good business) but Q2 = 49 (fails)**, because it trades at **13.4× vs a 10.6× peer**
after a big run. Good business, wrong price. The split catches it automatically.

## Selection

**Equity Trustees (ASX: EQT) is selected** as the illustrative target: the top still-listed,
recurring-cash-flow, net-cash, defensive business available *cheap and depressed*. It carries into the
model ([../model/ASX_TakePrivate_LBO_v1.0.xlsx](../model/ASX_TakePrivate_LBO_v1.0.xlsx)) and IC memo
([../IC_MEMO.md](../IC_MEMO.md)), which conclude **Conditional Proceed** (20.3% IRR / 2.52× MOIC at a 30%
premium) — conditional on DD into the ~53% price decline. A head-to-head **3-way comparison** of EQT vs
**Jumbo Interactive (JIN)** vs **Tuas (TUA)** — confirming the pick — is in
[02_target_comparison.md](02_target_comparison.md).

> All figures are real public data (ASX directory + Yahoo Finance, ~Jun 2026). The analyst overlay
> (excluding lumpy/cyclical names) is documented above. Methodology demonstration, not investment advice.

# ASX Take-Private LBO — EQT Holdings (Equity Trustees), data-driven

> *An illustrative take-private LBO selected from a **real screen of all 1,838 ASX-listed companies**.
> A Python pipeline pulls the ASX directory and per-company fundamentals (Yahoo Finance via `yfinance`),
> scores an LBO-suitable industry, screens the listed candidates on two questions, and models the buyout in
> an institutional Excel model — debt capacity and covenant headroom analysed through a credit-risk lens.
> The data-driven target is **Equity Trustees (ASX: EQT)**; the verdict is **Conditional Proceed**.*

**Illustrative / educational. Not investment advice.** Built on EQT's **real** public financials with
**illustrative** LBO assumptions (debt terms, scenarios, fees). Not a recommendation or a claim about any
actual transaction. EQT is independent and not in any announced deal.

---

## The story: data → industry → company → leverage → returns

| Stage | Question | Output (from real data) |
|---|---|---|
| **Pipeline** | Pull the data | `src/extract/*` → **1,838 ASX companies** + fundamentals → `data/raw/`, `data/processed/` |
| **0 · Industry** | Which sector carries LBO debt? | Insurance / Commercial & Professional Services / Consumer Staples top; **Materials & Energy bottom** — [analysis/00_industry_selection.md](analysis/00_industry_selection.md) |
| **1 · Company** | Good business *and* a buyable deal? | Two-question screen → **14 pass both** → **Equity Trustees (EQT)** — [analysis/01_company_screening.md](analysis/01_company_screening.md) |
| **1b · Shortlist** | EQT vs the alternatives? | 3-way LBO comparison (EQT / JIN / TUA) → EQT picked — [analysis/02_target_comparison.md](analysis/02_target_comparison.md) |
| **2 · Model** | How much debt, what return? | Formula-driven Excel LBO on EQT's real data — [model/ASX_TakePrivate_LBO_v1.0.xlsx](model/ASX_TakePrivate_LBO_v1.0.xlsx) |
| **3 · Memo** | Proceed or pass? | **Conditional Proceed** — [IC_MEMO.md](IC_MEMO.md) |

## Headline result (base case — ties to the model)

| Metric | Value |
|---|---|
| Sponsor IRR (5-yr) | **20.3%** |
| MOIC | **2.52×** |
| Entry EV/EBITDA (after a 30% premium) | **7.1×** (vs ~7.5× peer) |
| Pre-bid EV/EBITDA | 5.2× (~53% below the 52-wk high) |
| Break-even premium (IRR = 20%) | **30.6%** |
| Entry net leverage | 4.29× (funded from a net-cash start) |
| **Verdict** | **Conditional Proceed** |

**Returns attribution (the IRR-bridge sentence):** *Of the 2.52× MOIC / 20.3% IRR, roughly half comes from
EBITDA growth (+A$169m) and half from debt paydown (+A$173m), with **zero multiple expansion** (exit at the
7.1× entry multiple) — the return is earned operationally, not from a re-rating.*

## The angle: an LBO is a credit question

EQT starts with **net cash**, so the model sizes leverage with discipline and stresses it. Peak leverage is
**4.29× in every scenario** (strong recurring FCF deleverages it quickly; no covenant breach even in
stress). Debt capacity is ample — the swing factor is the **entry price**.

| Scenario | Exit multiple | IRR | MOIC | Peak leverage | Min DSCR |
|---|---:|---:|---:|---:|---:|
| Base | 7.1× | 20.3% | 2.52× | 4.29× | 1.75× |
| Downside | 5.7× | 3.2% | 1.17× | 4.29× | 1.59× |
| Stress | 4.6× | −23.9% | 0.25× | 4.29× | 1.45× |

## The data pipeline

```bash
make install      # pip install -r requirements.txt
make extract      # ASX directory (1,838 cos) + RBA cash rate + all-company fundamentals (resumable)
make screen       # Stage 0 industry + Stage 1 company screens -> data/processed/*.csv
make model        # (re)build the Excel LBO on the selected target's real data
make verify       # headless recalculation self-check (master check = OK, zero errors)
make all          # extract -> screen -> model -> verify
```

- **Sources (public, free):** ASX listed-company directory; Yahoo Finance fundamentals via `yfinance`
  (`.AX` tickers); RBA cash rate. Config in [config/sources.yaml](config/sources.yaml).
- **Honest engineering:** cached + date-stamped raw (`data/raw/`, gitignored), **resumable** (skips
  already-pulled tickers), rate-limited, graceful failure, every fetch logged. Full pull: **1,838/1,838,
  0 failures.**
- The selected target's real figures flow into the Excel model automatically (`build_lbo.py` reads
  `data/processed/target_financials.csv`); the verdict text is computed from the model's own numbers.

## The Excel model

A single formula-driven workbook (15 tabs) built to the **financial-modelling** and **private-equity-LBO**
house rules: `CHOOSE` scenario switch, **corkscrew debt tranches with a `MIN()` cash sweep** (opening-balance
interest, no circularity), credit metrics, returns, value-creation bridge, IRR-vs-premium sensitivity, and a
**checks framework rolling up to a master check**.

- **Verified:** 13 checks → **master check = OK**; **zero formula errors** across all four scenarios;
  cross-checked against an independent Python recalculation. Recalculates on open.

## Limitations (stated honestly)

- **Fundamentals are from a free aggregator** (Yahoo/`yfinance`) — reconcile to statutory accounts before
  any real use; some small-caps have partial coverage.
- **The screen scores static metrics** — it can't see cash-flow *recurrence*, so an analyst overlay excludes
  lumpy/cyclical names (e.g. litigation funder OBL); documented in Stage 1.
- **EQT's ~53% price decline** is the #1 DD item — the verdict is *conditional* on it being a mispricing,
  not a structural decline.
- **Illustrative LBO assumptions** (debt, scenarios, fees) on real financials; a full balancing balance
  sheet, management rollover and pricing grid are scoped out (model Cover "TO COMPLETE").

## Disclaimer

Educational portfolio artefact using public data and an illustrative LBO of a real, independent listed
company. **Not investment advice** and **not a recommendation**. Forward-looking figures are projections,
not promises.

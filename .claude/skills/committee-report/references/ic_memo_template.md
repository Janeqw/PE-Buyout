# IC Memo — Full Template & Exhibits

Load this when drafting. Fill each section from the model outputs and diligence. **Keep the section order**; delete sections that don't apply to the deal type. Replace every `[…]` and italic prompt with real content. Keep prose tight; use the tables.

> **Formatting rule (applies everywhere below):** whenever content is a *set of items* — risks, conditions, drivers, assumptions, steps — write it as a **list, one item per line**, with a **bold label**, a dash, then the explanation. Never collapse a list into a sentence using "(1)… (2)… (3)…" or semicolons. The committee must be able to scan it.

---

## TEMPLATE A — Full IC memo

---

# Investment Committee Memo — [Target Name]

**Prepared by:** [name / team] **Date:** [date] **Stage:** [Screen / First IC / Final IC]
**Deal type:** [Buyout / Private credit / VC / Real estate / Infrastructure / Fund commitment]
*[If illustrative: "Illustrative memo — educational/portfolio use, not investment advice."]*

---

## 1. Executive Summary & Recommendation

*One short block. A busy partner must be able to decide here. Include: what the deal is, the amount, the headline returns, the top 3 risks, and the verdict.*

- **The deal:** [acquire X% of / lend $Ym to] [Target], a [one-line description], for [price / commitment].
- **Headline returns:** [IRR]% IRR / [MOIC]× MOIC over [hold] years *(or for credit: [yield]% yield, [DSCR]× DSCR, [LVR]% LVR)*.
- **Why it works (thesis in one line):** […]
- **Top 3 risks** *(as a list — never run together in a sentence)*:
  - **[Risk 1 label]** — […]
  - **[Risk 2 label]** — […]
  - **[Risk 3 label]** — […]
  - *(each mitigated in §9)*
- **Recommendation:** **[PROCEED / PASS / CONDITIONAL PROCEED]**
  - *(if conditional, list each condition on its own line:)*
  - **[Condition 1]** — […]
  - **[Condition 2]** — […]

> **Returns attribution (the credibility line):** *"Of the projected [MOIC]× / [IRR]%, roughly [A]% comes from [EBITDA growth], [B]% from [debt paydown], [C]% from [entry discount], assuming zero multiple expansion — so the deal works even if the market doesn't cooperate."*

---

## 2. Investment Thesis

*2–4 crisp sentences. The core reasons this makes money. This is the most important paragraph — make it specific and defensible.*

---

## 3. Company / Asset Overview

*What it does, how it makes money, brief history, ownership, management. Ground the reader. For credit: borrower profile and purpose of the loan.*

| | |
|---|---|
| Business | […] |
| How it earns | […] |
| Scale (revenue / EBITDA) | […] |
| Ownership / management | […] |

---

## 4. Industry & Market

*Is this a good market to be in? Size, growth rate, drivers, competition, regulatory backdrop, and where the target sits. Use the industry screen if one exists.*

- **Market size & growth:** […]
- **Key drivers:** […]
- **Competitive position / moat:** […]
- **Why now:** […]

---

## 5. Financial Performance

*Historic results (3–5 years, to show the trend, not just the best year) + forecast. Comment on earnings quality — is the profit real and cash-backed?*

| $m | Y-3 | Y-2 | Y-1 | LTM | Forecast Y+1 |
|---|---|---|---|---|---|
| Revenue | | | | | |
| EBITDA | | | | | |
| EBITDA margin | | | | | |
| FCF conversion | | | | | |

*Earnings-quality note: [add-backs scrutinised? cash conversion? customer concentration?]*

---

## 6. Valuation & Deal Structure

*What we pay and how it's financed. Entry price/multiple vs comps; for a take-private, the premium and resulting entry multiple; Sources & Uses; key terms.*

- **Entry:** [entry multiple]× EBITDA = [entry EV]; *(take-private: offer = share price × (1+[premium]%))*
- **vs comps:** sector median [x]× — [premium/discount], i.e. [undervaluation note]
- **Structure:** see Sources & Uses (Exhibit 1)
- **Key terms:** […]

---

## 7. Returns Analysis

*What we make and where it comes from. Base vs downside. For credit: yield, coverage, and loss-given-default under stress.*

| Metric | Base case | Downside | Stress |
|---|---|---|---|
| IRR | | | |
| MOIC | | | |
| *(credit: DSCR / coverage)* | | | |

*Attribution: restate the value/EBITDA bridge — how much from growth, paydown, multiple, entry discount. Must tie to the model.*

---

## 8. Value Creation Plan *(equity deals)*

*The active plan to grow value over the hold — operational improvements, growth initiatives, add-ons. Specific levers, not platitudes.*

- […] → expected impact […]

---

## 9. Risks & Mitigants

*Every key risk gets a mitigant. Include the stress case. This is where credibility is won.*

| Risk | Severity | Mitigant |
|---|---|---|
| […] | H/M/L | […] |
| […] | H/M/L | […] |
| […] | H/M/L | […] |

*Stress case: [what happens to returns/coverage if the main risk hits — and why it's survivable].*

---

## 10. Exit *(equity)* / Repayment *(credit)*

*Who buys this in [3–5] years and why (strategic buyers, secondary PE, IPO) — or for credit, the repayment source and refinancing path. Name the exit multiple assumption.*

---

## 11. Recommendation & Conditions

*Restate the verdict. List conditions if Conditional. State the approval/commitment sought.*

- **Recommendation:** [PROCEED / PASS / CONDITIONAL]
- **Conditions (if any):** […]
- **Approval sought:** [amount, authority]

---

## Exhibits

### Exhibit 1 — Sources & Uses
| Sources | $m | Uses | $m |
|---|---|---|---|
| Senior debt | | Purchase equity | |
| Mezzanine | | Refinance existing debt | |
| Sponsor equity | | Transaction fees | |
| **Total sources** | | **Total uses** | |

*(Sources must equal Uses.)*

### Exhibit 2 — Returns Sensitivity
*Two-way table, e.g. IRR across entry multiple × exit multiple (or × leverage, or × premium for a take-private).*

| IRR | Exit 7× | Exit 8× | Exit 9× |
|---|---|---|---|
| **Entry 7×** | | | |
| **Entry 8×** | | | |
| **Entry 9×** | | | |

### Exhibit 3 — Value / EBITDA Bridge
*Decompose the equity gain: entry equity → + EBITDA growth → + debt paydown → ± multiple change → + entry discount → exit equity. Must reconcile to the returns.*

### Exhibit 4 — Methodology, data sources & verification
*The traceability exhibit — lets a reviewer check the whole chain (data → method → maths). Keep it tight.*

- **Model:** numbers tie to the formula-driven model `[file]` (reproduced by `[script/pipeline]`); the model is self-checking (master check reconciles; Sources = Uses; bridge ties to returns).
- **Methods used:** [e.g. XIRR on dated cash flows; First-Chicago probability-weighting (30/50/20); build-up discount rate].
- **Key assumptions & basis:** [success rate — basis; exit price — basis; growth — basis; discount rate — basis]. Each is a blue input and can be re-run.
- **Data sources:** logged in `SOURCES.md` with source + date. Independently sourced figures are distinguished from third-party claims under verification.
- **Reproducibility:** results regenerate from `[model / make all]`.

### Exhibit 5 — Glossary (one line each)
*Define the metrics used; one line, no lecture.*
- **MOIC** = total distributions to investors ÷ capital invested.
- **IRR** = annualised return (Excel XIRR) on the dated cash flows.
- **DSCR** = cash available for debt service ÷ debt service. *(add others used: LVR, TVPI/DPI, cap rate, etc.)*

---

## TEMPLATE B — One-page screen (early stage)

*For an initial "should we even look at this?" screen. One page, four blocks.*

**[Target] — Quick Screen**

- **What it is:** [one line]
- **Why interesting (thesis):** [1–2 lines]
- **Indicative returns:** [rough IRR/MOIC or yield], at [entry assumption]
- **Top risks:** [2–3 bullets]
- **Recommendation:** [Pursue / Pass] — [one-line reason]

---

## Length guide by stage

| Stage | Length | Purpose |
|---|---|---|
| Quick screen | ~1 page | Decide whether to pursue |
| First / preliminary IC | 2–5 pages | Thesis + early view, pre-diligence |
| Final IC | A few tight pages + exhibits | Full recommendation, post-diligence |

Keep it tight at every stage. Padding signals weak thinking; if it can't be said briefly, the thinking isn't finished.

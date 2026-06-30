# LBO PLAN — ASX Take-Private Leveraged Buyout (public data)

**A build specification for Claude Code.** This builds a complete, reproducible LBO portfolio project: select an LBO-suitable **industry**, screen for a suitable **company** within it, and model an *illustrative* take-private leveraged buyout of that ASX-listed target — using only free public data, with the debt-capacity and covenant analysis (the credit-risk core of an LBO) as the centrepiece.

It has a deliberate split, matching the other plans:
- **Data engineering → Python.** A pipeline pulls public ASX financials, recent take-private comps, and debt-market reference rates.
- **Financial modelling → Excel.** A formula-driven LBO model built using the `financial-modelling` skill (house rules) and the `xlsx` skill (toolchain).

> **Read this whole file before writing any code.** Build in four stages: **Stage 0 — industry selection**, **Stage 1 — company screening**, **Stage 2 — the Excel LBO model**, **Stage 3 — outputs**. Stages 0 and 1 are the analytical front-end the model rests on; do them properly before touching the model.

---

## 1. Goal

Demonstrate the full PE buyout workflow on public data: **why this industry → why this company → how much debt it can sustain → what the sponsor earns.** The headline skill is **applying credit-risk discipline (debt capacity, coverage, covenants) to size the leverage and stress the downside** — the part most candidates get wrong by being too optimistic.

Output a complete, recruiter-facing project: an industry-selection analysis, a company-screening scorecard, and an institutional Excel LBO model producing the sponsor's IRR and MOIC under base and downside cases.

**Audience:** recruiters in private equity, credit risk, and leveraged finance. **The differentiator:** an LBO is fundamentally a credit question — *how much debt can this business service through a cycle?* — and that is exactly the modeller's specialty.

---

## 2. Critical constraints (do not violate)

- **Illustrative take-private.** Using a real ASX-listed company's *public* financials for an educational LBO is standard practice, but label the exercise **illustrative** throughout. It is a modelling demonstration, **not** a recommendation, a forecast, or a claim about any actual deal.
- **Public, free data only.** ASX/company filings, public comps, public reference rates. No paid databases; no private/confidential data.
- **Not investment advice.** Disclaimer in README, on the model Cover, and in outputs. The company screen is a *methodology demonstration*, not stock tips.
- **Conservative, defensible numbers.** Where private due-diligence detail is unavailable (normalised EBITDA, off-balance-sheet items), state the assumption and present a range. Never overstate.
- **Reproducibility.** `make all` regenerates data and refreshes model inputs from a fresh clone.
- **Source honesty.** Every input traces to a source + date in `SOURCES.md`.

---

## 3. Repository structure to create

```
asx-take-private-lbo/
├── README.md                        # the story: industry → company → leverage → returns
├── lbo_plan.md                      # this file
├── Makefile
├── requirements.txt
├── .gitignore                       # ignore data/raw/ and Excel lock files
├── SOURCES.md
│
├── config/
│   ├── sources.yaml                 # data sources: name, URL, format, method
│   ├── industry_criteria.yaml       # LBO industry-screen criteria + weights
│   ├── company_criteria.yaml        # LBO company-screen: 4 groups (financial, business, availability, deal-feasibility/valuation) + weights
│   └── assumptions.yaml             # entry/exit multiples, debt structure, hold period, fees
│
├── src/                             # PYTHON: data engineering only
│   ├── extract/
│   │   ├── industry_data.py         # sector financials/trends (RBA, ABS, AEMO where relevant, trade data)
│   │   ├── takeprivate_comps.py     # recent AU take-private / LBO deals → entry/exit multiples
│   │   ├── asx_financials.py        # candidate company financials from public filings
│   │   ├── debt_rates.py            # reference rates + typical LBO margins (public)
│   │   └── rba.py                   # base rate / bond yield
│   ├── transform/
│   │   ├── score_industries.py      # industry screen → scored table (Stage 0)
│   │   ├── score_companies.py       # company screen → scored table (Stage 1)
│   │   └── build_comps.py           # entry/exit multiple set from comps
│   ├── refresh_model_inputs.py      # writes selected company + comps into the Excel Inputs tab (values only)
│   └── utils/
│       ├── io.py
│       └── sources_log.py
│
├── data/
│   ├── raw/                         # gitignored
│   └── processed/                   # committed CSVs
│       ├── industry_scores.csv      # Stage 0 output
│       ├── company_scores.csv       # Stage 1 output
│       ├── target_financials.csv    # chosen company's public financials
│       ├── comps.csv                # entry/exit multiples
│       └── debt_terms.csv           # tranche pricing/leverage assumptions
│
├── model/
│   └── ASX_TakePrivate_LBO_v1.0.xlsx   # THE LBO model (formula-driven, via skills)
│
├── analysis/
│   ├── 00_industry_selection.md     # which industries, how chosen (Stage 0 write-up)
│   ├── 01_company_screening.md      # how the target was selected (Stage 1 write-up)
│   └── 02_ic_memo.md                # one-page Investment Committee memo (incl. IRR bridge)
│
├── notebooks/
│   ├── 00_industry_selection.ipynb
│   └── 01_company_screening.ipynb
│
├── outputs/
│   ├── dashboard.pdf
│   └── figures/
│
└── tests/
    └── test_lbo_data.py
```

---

## 4. Tech stack

**Python (data engineering only):** `pandas`, `numpy`, `requests`, `beautifulsoup4`, `lxml`, `pyyaml`, `pdfplumber`/`openpyxl` (parsing + inputs refresh), `playwright` *only if* needed. `jupyter`, `matplotlib` for notebooks. `pytest`.

**Excel (the LBO model):** a single formula-driven `.xlsx`, **built using the `financial-modelling` skill and the `xlsx` skill — read both before building.** The skill supplies the house rules (zones, timeline, scenario switch, colour code, corkscrews, checks); this plan supplies the LBO-specific structure.

**Orchestration:** a plain **Makefile**.

---

# STAGE 0 — Industry selection (which industries, and how to choose)

This is the analytical foundation. **Build a repeatable industry screen, score candidate industries against it, and pick the winner with evidence.** Don't assert an industry — *derive* it.

## 5.1 What makes an industry LBO-suitable

An LBO loads debt onto the target, so the business must service that debt through a cycle. The industry must therefore have **stable, predictable, cash-generative economics**. Encode these criteria in `config/industry_criteria.yaml`, each scored 1–5 with a weight:

| Criterion | Why it matters for leverage | Weight (default) |
|---|---|---|
| **Cash-flow stability / predictability** | Debt service needs reliable cash | High |
| **Recession resistance (defensiveness)** | Survive the downside without breaching covenants | High |
| **Low capital intensity (high FCF conversion)** | Cash goes to debt paydown, not capex | High |
| **Recurring / contracted revenue** | Visibility supports leverage | High |
| **Tangible asset backing (collateral)** | Lowers debt cost; security for lenders | Medium |
| **Fragmentation (buy-and-build potential)** | Adds a value-creation lever | Medium |
| **Favourable long-term trend** | Growth without cyclicality | Medium |
| **Low disruption / regulatory risk** | Protects the exit | Medium |

## 5.2 Target industries (the shortlist to score)

Score these LBO-friendly Australian sectors — all defensive, cash-generative, services-led:

| Industry | Why it fits | Real precedent |
|---|---|---|
| **Healthcare & veterinary services** | Defensive, recurring, demographic tailwind | Adamantem's bid for Apiam Animal Health (vet) |
| **Insurance broking / financial services distribution** | Recurring commissions, asset-light, sticky | EQT's ~A$5.2bn proposal for AUB Group (broking) |
| **Essential business services** (facilities mgmt, waste, testing/inspection/certification) | Contracted, recurring, recession-resistant | — |
| **Consumer staples** (food, beverage, household essentials) | Demand is non-discretionary | — |
| **Education / childcare** | Recurring, government-supported demand | — |
| **Established industrials / logistics** | Stable demand, asset-backed | — |

> The two real 2025–26 take-privates above (insurance broking, vet services) **validate the defensive-services thesis** — they're exactly the kind of stable, recurring-revenue businesses sponsors are targeting on the ASX right now. Use them as evidence in the write-up.

## 5.3 Industries to AVOID (and say why)

| Avoid | Why it's a poor LBO fit |
|---|---|
| **Mining / resources** | Commodity-price volatility wrecks cash-flow predictability (and it dominates the ASX, so name it explicitly) |
| **Early-stage tech / high-growth** | No stable cash flow to service debt |
| **Biotech / pharma R&D** | Binary, pre-revenue |
| **Cyclical discretionary** (construction, discretionary retail) | Cash flows collapse in downturns |
| **Capital-intensive growth** | Cash needed for reinvestment, not debt paydown |

## 5.4 What `score_industries.py` builds
Pull public sector data (RBA/ABS trends, public sector reports, comps activity), score each candidate industry against the weighted criteria, and output `industry_scores.csv` (industry × criterion → weighted total, ranked). The top-scoring industry is carried into Stage 1. `analysis/00_industry_selection.md` explains the screen, the scores, and the choice — in plain English, with tables.

---

# STAGE 1 — Company screening (how to choose the company)

Within the selected industry, **build a company screen, score the listed candidates, and select one illustrative target.** Same discipline: derive, don't assert.

## 6.1 The company-screen criteria (`config/company_criteria.yaml`)

A company can be a great business to *own* yet still be a poor *deal* — because it's unavailable, or only buyable at a price that kills the returns. So the screen answers **two separate questions**, in **four weighted groups**:

> **Q1 — Is it a good business to own?** (Groups A + B) **Q2 — Can we actually buy it, and will the numbers work?** (Groups C + D)

A target must pass *both*. Group D (deal feasibility & valuation) is the layer that turns a "good business" list into a real "buyable, affordable deal" list.

### Group A — Financial criteria (can it carry debt?)
| Criterion | Test |
|---|---|
| **Stable / growing EBITDA** | 3–5yr history, low volatility |
| **Strong EBITDA margin** | Above sector median |
| **High FCF conversion** | Low capex ÷ EBITDA |
| **Low existing leverage** | Net debt/EBITDA leaves room to add debt |
| **Interest-coverage headroom** | EBITDA comfortably covers a higher post-LBO interest bill |
| **Tangible asset base** | Collateral for senior lenders |

### Group B — Business-quality criteria (is the cash flow durable?)
| Criterion | Test |
|---|---|
| **Recurring revenue / retention** | Contracted or sticky revenue |
| **Customer diversification** | No heavy concentration |
| **Not key-person dependent** | Survives management change |
| **Clean, quality reporting** | Reliable public financials |
| **Defensible market position** | Moat / share |

### Group C — Availability (can we even buy it?)
| Criterion | Test |
|---|---|
| **Listed, sensible size** | ASX-listed; mid-cap sweet spot (buyable with realistic debt + equity, not needing a mega-consortium) |
| **Ownership openness** | Dispersed register; **no controlling/blocking shareholder** who can veto a deal |
| **Board/shareholder receptiveness** | Underperformance, activist pressure, or frustrated holders → more likely to sell |
| **Clean takeover path** | No major FIRB/ACCC/sector blocker to a take-private |

### Group D — Deal feasibility & valuation (will the numbers work after the premium?)
This is the new layer. A take-private must offer shareholders a **premium** over the market price to win their votes — typically **~20–40%**. That premium is a *cost* that must be earned back, so a target that is **undervalued** (cheap vs its true worth) is ideal: you can pay an attractive premium to the market price *and still* enter at a low multiple.

| Criterion | Test (public data) | Why it matters |
|---|---|---|
| **Undervaluation vs comps** | EV/EBITDA or P/E **below** sector peers | Lets you pay a premium and still enter cheaply |
| **Undervaluation vs intrinsic** | Below a simple DCF / asset value | Margin of safety on entry |
| **Depressed vs own history** | Trading well below multi-year highs without a fundamental reason | Possible mispricing to exploit |
| **Premium headroom** | The premium needed to win still leaves returns intact | Smaller required premium = better deal |
| **Low multiple + strong fundamentals** | The tell-tale combination | The classic PE opportunity |

> **The core logic:** Entry price = current share price **× (1 + premium)**. Undervaluation is what makes the premium *affordable* — it keeps shareholders happy (they get a premium) while keeping your **entry multiple** low (the single biggest driver of LBO returns).

## 6.2 What `score_companies.py` builds
From public ASX filings and market data for the listed companies in the chosen industry, compute each metric across all four groups, score against the weighted criteria, and output `company_scores.csv` (company × criterion → weighted total, ranked). The output must show the **two-question split** (business-quality score vs deal-feasibility score) so a company that is a good business but a poor deal — or vice versa — is visible, not hidden in a single blended number.

Also compute and store, for each candidate: **current EV/EBITDA and P/E**, **sector-median multiples** (the undervaluation gap), **current share price vs 52-week range**, and a **first-pass implied entry multiple at an assumed premium** (e.g. 25%). These feed the model and `comps.csv`.

Select the **top-ranked company that passes both questions as the illustrative target**; pull its detailed public financials into `target_financials.csv`. `analysis/01_company_screening.md` explains the screen, the two-question split, the undervaluation evidence, and the choice.

> **Labelling:** the selected company is the *illustrative practice target* for a modelling exercise — state this clearly. The screen demonstrates methodology, not a buy recommendation, and "undervalued" is a relative-valuation observation, not advice.

---

# STAGE 2 — The Excel LBO model (the modelling showcase)

**Read `financial-modelling` and `xlsx` SKILL.md before building. Follow the financial-modelling house rules for all conventions.** This plan specifies the LBO-specific structure. Build with **test data first** (round numbers) to verify mechanics, then wire the real target financials.

## 7.1 Decision brief (paste on Cover)
- **Decision:** could a sponsor take [illustrative target] private via an LBO, at what premium, and what equity return results?
- **Outputs:** sponsor IRR & MOIC; the maximum sustainable leverage; covenant headroom through the hold; **the maximum premium the sponsor can offer shareholders while still hitting its target return**.
- **Detail/horizon:** annual, 5-year hold, AUD, $m.
- **The credit core:** the central question is *how much debt this business can service through a cycle* — sized with credit discipline, stressed in a downside.
- **The price core:** a take-private must pay shareholders a **premium** over the market price; that premium is a cost that must be earned back, so entry price (and any undervaluation) drives the return as much as the debt does.
- **Out of scope:** private DD detail (normalised EBITDA, synergies beyond a modest assumption), tax structuring nuance.

## 7.2 Workbook tab inventory (apply the skill's conventions)

| # | Tab | Purpose |
|---|---|---|
| 1 | **Cover** | Decision brief, version, master check, disclaimer, "illustrative" label |
| 2 | **Contents** | Hyperlinks |
| 3 | **Change Log** | Version history |
| 4 | **Inputs** | Target financials, entry/exit multiples, debt terms, fees — each with source/date |
| 5 | **Timeline** | Year 0 (entry) → Year 5 (exit), period flags |
| 6 | **Scenarios** | Base / Downside / Stress (+ optional Upside) via CHOOSE switch + live-case row |
| 7 | **Entry (Sources & Uses)** | **Offer price = share price × (1 + premium)**; purchase equity value + existing net debt = entry EV; entry multiple; debt raised; equity plugged; transaction fees |
| 8 | **Operating_Model** | Revenue → EBITDA → EBIT → FCF forecast (from public financials) |
| 9 | **Debt_Schedule** | The centrepiece — senior + mezzanine tranches: opening → interest → mandatory amort → **cash sweep** → closing (corkscrews) |
| 10 | **Credit_Metrics** | Leverage (net debt/EBITDA), interest coverage, DSCR, covenant headroom each year ← *the credit core* |
| 11 | **Returns** | Exit equity value (exit multiple × exit EBITDA − net debt); sponsor **IRR & MOIC**; value-creation bridge (deleveraging vs EBITDA growth vs multiple vs entry discount) |
| 12 | **Sensitivity** | Data tables: **IRR vs premium offered** (the headline); entry multiple × leverage; exit multiple × EBITDA growth; tornado |
| 13 | **Checks** | Integrity checks + master check |
| 14 | **Dashboard** | One-page IC summary: entry multiple vs comps (undervaluation), premium offered & **break-even premium**, leverage, returns, covenant headroom, downside, conclusion |
| 15 | **Sources / Glossary** | Source list + definitions |

## 7.3 Entry & Premium — the price core (the new layer)
A take-private can't buy at the market price; it must offer shareholders a **premium** to win the vote (typically ~20–40%). Build the entry as:

```
offer_price_per_share = current_share_price × (1 + premium)
purchase_equity_value = offer_price_per_share × shares_outstanding
entry_EV              = purchase_equity_value + existing_net_debt
entry_multiple        = entry_EV ÷ entry_EBITDA      ← the key return driver
```

Make **`premium` a blue input** on its own, driven by the live scenario. Also surface the **undervaluation context** on the Inputs/Entry tab (clearly sourced): the target's current EV/EBITDA vs the sector median, and its price vs its 52-week range — so the model *shows* whether the premium is being paid into a cheap entry or an expensive one.

> **The insight to make visible:** if the company is undervalued, you can pay shareholders an attractive premium to the *market* price and *still* enter at a low multiple versus peers. The model should let the reader see both at once — the premium offered, and the resulting entry multiple against comps.

## 7.4 Debt_Schedule & Credit_Metrics — the credit core (where your angle shines)
Build the debt schedule as corkscrews per tranche (opening + drawdown − repayment = closing), with interest on the average or opening balance, **mandatory amortisation**, and a **cash-flow sweep** that applies surplus FCF to debt paydown. Then build the credit metrics:
- **Leverage:** net debt ÷ EBITDA each year (must trend down)
- **Interest coverage:** EBITDA ÷ interest
- **DSCR:** cash available ÷ debt service
- **Covenant headroom:** distance to assumed covenant thresholds

> Reference public market levels in the Inputs (clearly sourced): first-lien term loans currently price roughly in the **base rate + ~300–450 bps** range and mezzanine around **11–14%**; current conditions favour **smaller debt loads / higher equity** than the 2019 norm. The interesting modelling question — and your differentiator — is *how much leverage the business can actually sustain today without breaching covenants in the downside case*.

## 7.5 Returns
Exit at Year 5: exit EBITDA × exit multiple = exit EV; less exit net debt = exit equity value. Compute sponsor **IRR and MOIC** on the equity. Add a **value-creation bridge** decomposing the return into deleveraging, EBITDA growth, multiple change, and any **entry discount captured** (buying below intrinsic/comps) — the classic PE attribution, plus the undervaluation lever.

## 7.6 Maximum affordable premium — the headline sensitivity (your IC-grade output)
This is the deliverable that proves you think like an investor, not just an analyst. Because the premium is a cost, there is a **maximum premium** the sponsor can offer while still hitting its target return. Build it two ways:

1. **A one-way data table: IRR (and MOIC) vs premium offered** — e.g. premium from 0% to 50% in 5% steps, showing where IRR crosses the target hurdle.
   > Output reads like: *"At a 20% premium the deal returns 22% IRR; at 35% it returns 14% and no longer clears the hurdle."*
2. **A `GoalSeek`-style solved figure (or a clearly-labelled formula): the break-even premium** at which IRR = target hurdle — the single number "we can pay up to X% and still make our return."

Place the IRR-vs-premium table prominently on the Sensitivity tab and surface the break-even premium on the Dashboard. This directly answers the real-world question — *can we offer enough to win the vote and still make money?* — and ties the whole undervaluation thesis together: a cheaper entry buys more premium headroom.

## 7.7 Scenarios, sensitivity, checks
- **Scenarios** via the switch: Base / Downside / Stress (lower growth, margin compression, no multiple expansion, higher rates).
- **Sensitivity:** the **IRR-vs-premium** table (headline) plus two-way data tables on the other value drivers (entry multiple × leverage; exit multiple × EBITDA growth).
- **Checks** (per the skill, built alongside): Sources = Uses at entry; **offer price ≥ current share price** (premium ≥ 0); debt corkscrews tie; leverage ≥ 0; coverage > 0; no covenant breach in base; downside ≤ base ≤ upside for IRR; break-even premium computes without error; no error cells. Master check on Cover.

## 7.8 How inputs reach the model
- **Preferred:** Power Query from `data/processed/*.csv` into Inputs staging tables.
- **Fallback:** `refresh_model_inputs.py` writes processed-CSV **values** into named blue input cells only — never into formulas.

---

# STAGE 3 — Outputs & narrative

- `notebooks/00_industry_selection.ipynb` and `01_company_screening.ipynb` — the scored screens with charts.
- `outputs/dashboard.pdf` — exported model Dashboard.

## 9.1 `analysis/02_ic_memo.md` — the one-page Investment Committee memo
Write a concise, plain-English IC memo — the document a partner reads to vote yes/no. It is the narrative capstone that ties Stages 0–2 together. Structure (one short paragraph or tight bullet block each):

| Section | What goes in it | Drawn from |
|---|---|---|
| 1. **Investment thesis** | Why this deal, in 2–3 crisp sentences | Whole project |
| 2. **Company overview** | What it does, how it makes money | Stage 1 |
| 3. **Industry** | Why this sector is LBO-suitable | Stage 0 |
| 4. **Valuation & entry** | Entry multiple vs comps, the undervaluation, the premium offered | Model: Entry |
| 5. **Leverage & credit** | Debt structure, leverage, covenant headroom through the hold + downside | Model: Debt/Credit |
| 6. **Returns** | IRR & MOIC, base vs downside, the break-even premium | Model: Returns/Sensitivity |
| 7. **Risks & mitigants** | What could go wrong and why it's survivable | Stage 0/1 + downside case |
| 8. **Recommendation** | The clear verdict (illustrative) | Judgement |

Rules for the memo (per the guide's Module 9): **lead with the thesis and recommendation**; be specific not vague; **show the downside**; make the numbers tie to the model; plain English throughout.

## 9.2 The IRR-bridge paragraph (must appear in the memo AND the README)
Generate, from the model's value-creation bridge, a single plain-English sentence attributing the return to the levers — the line an investment committee most wants to read. Template Claude Code fills from the model outputs:

> *"Of the projected [X]× MOIC / [Y]% IRR, roughly [A]% comes from EBITDA growth (the operational plan), [B]% from debt paydown, and [C]% from the entry discount captured by buying below comps — and the base case assumes **zero multiple expansion**, so the deal works even if the market doesn't cooperate."*

This sentence signals discipline (the Module 1 rule: exit multiple = entry multiple in the base case) and must be **consistent with the model's bridge numbers**. Place it prominently in both `02_ic_memo.md` and the README.

## 9.3 `README.md`
Opens with:
  > *"An illustrative take-private LBO of an ASX-listed company, built on free public data. The project derives an LBO-suitable industry from a weighted screen, selects a target via a company scorecard, and models the buyout in an institutional Excel model — with debt capacity and covenant headroom analysed through a credit-risk lens to size the leverage and stress the downside."*
Then: how to run, sources, methodology (industry screen → company screen → LBO), the returns range, **the IRR-bridge sentence**, a link to the IC memo, limitations, and the not-investment-advice disclaimer.

---

## 8. Data pipeline (Phase A) — design rules
- **Config-driven** — all URLs in `config/sources.yaml`; no hardcoded URLs.
- **Discover, don't assume** — try configured URL → else scrape the landing page → else exit with a clear manual-download instruction. **Never fabricate data.**
- **Cache raw**, date-stamped; idempotent. **Log every source** to `SOURCES.md`. **Rate-limit & identify**; honour `robots.txt`.
- **Comps note:** rich deal databases are paid; entry/exit multiples rely on publicly reported take-private deals and require human curation. State this in README and `comps.csv`.

---

## 9. Configuration
- `config/industry_criteria.yaml` — criteria + weights for the industry screen.
- `config/company_criteria.yaml` — four criteria groups (financial, business-quality, availability, deal-feasibility & valuation) + weights for the company screen.
- `config/assumptions.yaml` — entry/exit multiples, **assumed premium and target-return hurdle (for the break-even-premium solve)**, debt structure (tranche sizes, margins, amortisation, cash-sweep %), hold period, fees, scenario assumption sets.
- `config/sources.yaml` — per source: `name`, `url`, `landing_page`, `format`, `method`, `output_path`, `description`.

---

## 10. Testing (`tests/test_lbo_data.py`)
- Each processed CSV exists and is non-empty after `make all`.
- `industry_scores.csv` and `company_scores.csv` rank correctly and weights sum as configured.
- `target_financials.csv` has the required line items, all positive where expected.
- `comps.csv` has positive entry/exit multiples.
- `SOURCES.md` has an entry per source.
- (Model integrity checks live on the Excel Checks tab; master check must read `OK`.)

---

## 11. Makefile targets
```
make install     # pip install; playwright install if used
make extract     # run src/extract/* → data/raw + processed CSVs
make screen      # score_industries + score_companies → ranked CSVs (Stage 0 + 1)
make transform   # build comps, target financials, debt terms
make refresh     # push inputs into the Excel model (or document Power Query refresh)
make report      # export dashboard.pdf + figures
make test        # pytest
make all         # extract → screen → transform → refresh → report
make clean       # remove data/raw and outputs
```

---

## 12. Engineering & ethical rules
- Config-driven; no hardcoded URLs; idempotent, cached, date-stamped extraction; graceful failure with manual-download instructions — never fabricate data.
- Honour `robots.txt`, terms of use, rate limits; prefer official downloads/APIs over scraping.
- `.gitignore` excludes `data/raw/` and Excel lock files; **commit** `data/processed/` CSVs and the `.xlsx`.
- The Excel model obeys the `financial-modelling` skill's house rules; flag any conflict rather than silently overriding.
- Illustrative target labelled throughout; screens are methodology demonstrations, not recommendations; not-investment-advice disclaimer in README, on Cover, and in outputs.

---

## 13. Build order (task checklist for Claude Code)
- [ ] **A1.** Scaffold repo, `requirements.txt`, `.gitignore`, `Makefile`, config files.
- [ ] **A2.** Build `src/utils/` (download/cache/date-stamp + sources-log writer).
- [ ] **A3.** Build extractors (`rba` → `debt_rates` → `industry_data` → `takeprivate_comps` → `asx_financials`) with verify-then-fallback. Test each.
- [ ] **S0.** Build `score_industries.py` → `industry_scores.csv`; write `analysis/00_industry_selection.md`. **Pick the industry.**
- [ ] **S1.** Build `score_companies.py` (four groups, incl. undervaluation/availability) → `company_scores.csv` with the **two-question split**; pull `target_financials.csv`; write `analysis/01_company_screening.md`. **Pick the illustrative target that passes both questions.**
- [ ] **A4.** Build `build_comps.py` → `comps.csv` (incl. sector-median multiples for the undervaluation gap), `debt_terms.csv`. Confirm `SOURCES.md`.
- [ ] **B0.** Read `financial-modelling` and `xlsx` SKILL.md.
- [ ] **B1.** Build the Excel skeleton (all tabs, Cover decision brief, Contents) with **test data**.
- [ ] **B2.** Build Timeline, Scenarios (switch + live row), Inputs (incl. **premium** input + undervaluation context).
- [ ] **B3.** Build Entry (Sources & Uses with **offer price = share price × (1+premium)** → entry EV → entry multiple vs comps), Operating_Model.
- [ ] **B4.** Build Debt_Schedule (corkscrews + cash sweep), Credit_Metrics (leverage/coverage/DSCR/covenants).
- [ ] **B5.** Build Returns (IRR/MOIC + value-creation bridge), **Sensitivity (IRR-vs-premium table + break-even premium)**, Checks (+ master), Dashboard, Sources/Glossary.
- [ ] **B6.** Wire real inputs (Power Query or `refresh_model_inputs.py`); confirm recalculation and all checks `OK`.
- [ ] **C1.** Build notebooks `00` and `01`.
- [ ] **C2.** Export `outputs/dashboard.pdf`.
- [ ] **C3.** Write `analysis/02_ic_memo.md` (incl. the IRR-bridge sentence, tied to the model's value-creation bridge).
- [ ] **C4.** Write `README.md` (incl. the IRR-bridge sentence + link to the IC memo).
- [ ] **T1.** Write `tests/test_lbo_data.py`; `make test` passes.
- [ ] **T2.** Run `make all` from a fresh clone; confirm reproducibility and that the model recalculates with all checks `OK`.

---

## 14. Definition of done
- `make all` runs end-to-end from a fresh clone: data extracted, industry + company screened, model inputs refreshed, dashboard exported.
- **Stage 0** produces a scored industry selection with a written rationale; **Stage 1** produces a four-group company score with the **two-question split** (good business vs buyable/affordable deal), the undervaluation evidence, and one illustrative target that passes both.
- The Excel model is built to the `financial-modelling` skill's house rules; **master check reads `OK`**; Sources = Uses; offer price ≥ share price; debt corkscrews tie; no error cells; scenario switch works in all positions; downside ≤ base ≤ upside.
- The model sizes **sustainable leverage** and shows **covenant headroom** through the hold (the credit core), prices the **entry premium** against an undervaluation context, and outputs sponsor **IRR & MOIC**, a value-creation bridge, and the **maximum affordable / break-even premium**.
- `SOURCES.md` traces every input to a source + date.
- A one-page **IC memo** (`02_ic_memo.md`) leads with the thesis and recommendation, shows the downside, and includes the **IRR-bridge sentence** — with bridge numbers that tie to the model.
- README tells the industry → company → leverage → returns story, names the standards followed, includes the IRR-bridge sentence, and states limitations + disclaimer.
- The illustrative target is unambiguously labelled; screens are framed as methodology, not recommendations.

---

*This plan builds an educational portfolio artefact using public data and an illustrative take-private target. It is not investment advice and is not a recommendation regarding any company or security. All extraction must respect source terms of use, robots.txt, and rate limits, and prefer official downloads/APIs over scraping. The Excel model follows recognised financial-modelling best practice via the financial-modelling skill, for demonstration purposes.*

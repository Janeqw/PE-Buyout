---
name: private-equity-lbo-model
description: Build the correct rough STRUCTURE of a private-equity / LBO Excel model — transaction (sources & uses), integrated operating forecast, the debt stack with a cash sweep, exit and returns (IRR / MOIC), a value-creation bridge, and a checks framework — for the user to finish by hand. Trigger ANY time the user asks to build, scaffold, set up, structure or start a "private equity model", "PE model", "LBO model", "leveraged buyout", "buyout model", "sponsor model", "sources and uses", "debt stack", "cash sweep", "value creation bridge", "entry / exit multiple", "sponsor returns", "IRR / MOIC", "management rollover", "growth equity model", or any buyout / financial-sponsor transaction model. For a 3-statement, DCF, project-finance, credit or PE-fund (carry/waterfall) model, use the general financial-modelling skill instead. For an early-stage / startup valuation driven by ownership and an exit (cap table, pre/post-money, dilution), use the vc-valuation-model skill instead.
---

# Private Equity / LBO Model — Structure Scaffolder

**Job:** build the correct STRUCTURE and correct formulas/links of a leveraged-buyout model — transaction block, integrated operating forecast, debt stack with cash sweep, exit and sponsor returns, value-creation bridge, and checks. The user finishes the detailed build by hand.

**You build the skeleton, not the finished model.** Use clearly-labelled placeholder inputs where real data isn't given. Build with simple test data so the structure is verifiable. Flag every place the user must complete detail.

An LBO answers one question: **does this deal hit the sponsor's target equity IRR (typically 20–25%+) and MOIC (≈2.0–3.0x) over a 5–7 year hold?** Everything below serves that question. This skill inherits the consensus core (separate inputs/calcs/outputs, one timeline, consistent rows, no nested IFs, build checks as you go) and adds the PE-specific structure.

---

## 1. The PE-specific non-negotiables (on top of the core 12 rules)

| # | Rule | In practice |
|---|---|---|
| P1 | **Design output-first** | Sketch the IC returns page (IRR, MOIC, leverage, sensitivities) FIRST, then build only the schedules needed to feed it. |
| P2 | **Sources = Uses must tie at entry** | The transaction block balances to the cent. Hard check. |
| P3 | **Statements are links only** | The 3-statement engine feeds the debt schedule; the IS contains no calculations. |
| P4 | **One corkscrew per debt tranche** | Senior, 2nd lien, mezzanine, PIK, revolver — each its own opening + draw − repay = closing. |
| P5 | **Cash sweep, not a passive plug** | Surplus cash repays debt in priority order via `MIN()` — it actively deleverages to lift IRR. |
| P6 | **Kill circularity by default** | Interest on the **opening** balance. Only use average-balance + circuit breaker if the deal demands it. |
| P7 | **Returns come from entry & exit equity cash flows** | Sponsor equity out at close, distributions during hold, equity proceeds at exit. IRR + MOIC always shown together. |
| P8 | **Value-creation bridge** | Decompose the equity gain into EBITDA growth, multiple expansion, debt paydown, cash generation. |

---

## 2. Mandatory tab inventory (LBO)

Build left → right; collapse for a quick model, expand for an institutional one. (Stacked-on-one-sheet, CFI/Macabacus style, is also valid — see §8.)

| # | Tab | Purpose | Colour |
|---|---|---|---|
| 1 | **Cover** | Deal name, version, units, scenario tag, master check, headline IRR/MOIC | Black |
| 2 | **Contents** | Hyperlinks to every sheet | Grey |
| 3 | **Inputs** | All assumptions, once, with source / owner / date / unit | Blue |
| 4 | **Timeline** | Dates, flags, counters — built ONCE; entry date = period 0 | Light blue |
| 5 | **Scenarios** | Base / Upside / Downside / Stress + switch + live-case row | Purple |
| 6 | **Transaction (S&U)** | Entry valuation + Sources & Uses + pro-forma Day-1 balance sheet | Orange |
| 7 | **Calc_Revenue** | Volume × price build | White |
| 8 | **Calc_Costs** | Variable + fixed | White |
| 9 | **Calc_Capex_Deprec** | Capex + depreciation waterfall (PP&E corkscrew) | White |
| 10 | **Calc_WorkingCapital** | AR / inventory / AP on days | White |
| 11 | **Calc_Debt** | One corkscrew per tranche + interest + **cash sweep** | White |
| 12 | **Calc_Tax** | Taxable income (mind interest deductibility), losses c/f, tax | White |
| 13 | **Statements** | IS → CFS → BS (links only) | White |
| 14 | **Exit_Returns** | Exit valuation, equity bridge, IRR & MOIC (gross + net) | Light green |
| 15 | **Value_Creation_Bridge** | EBITDA growth / multiple expansion / debt paydown / cash gen | Light green |
| 16 | **Sensitivity** | Data tables: entry × exit multiple, leverage × exit, etc. | Yellow |
| 17 | **Checks** | All integrity checks + master check | Red |
| 18 | **Dashboard** | One-page IC summary | Green |

**Optional add-ons (flag for the user):** `Mgmt_Equity` (rollover + option pool dilution), `Returns_Waterfall` (preferred vs common equity split), `PPA` (purchase-price allocation / goodwill / asset step-up), `Covenants` (leverage & coverage headroom, pricing grid).

---

## 3. Phase 1 — Transaction block (Entry + Sources & Uses)

The "Transaction" tab. Build it first; it sets Day-1 net debt and the equity cheque.

**Entry valuation:**
```
Entry EV   = Entry LTM EBITDA × Entry multiple
Entry equity (purchase) = Entry EV − net debt assumed/refinanced
```

**Sources & Uses** (must balance — P2):

| USES | SOURCES |
|---|---|
| Purchase of equity (Entry EV) | Revolver (usually 0 at close) |
| Refinance existing debt | Senior debt (Term Loan A/B) |
| Transaction fees (advisory, legal) | 2nd lien / high-yield bonds |
| Financing fees (capitalised, amortised) | Mezzanine / PIK |
| Minimum cash to balance sheet | Management rollover equity |
| | **Sponsor equity = Uses − all other sources (the plug)** |

**Rules:** sponsor equity is the balancing plug *at entry only*. Size debt tranches off leverage inputs (e.g. Senior = 3.0× EBITDA, Total = 5.5× EBITDA). Capitalise financing fees and amortise over the debt life. Build a **Sources = Uses check** here.

**Day-1 pro-forma balance sheet:** restate the opening BS for the transaction (new debt, new goodwill if doing PPA, fees, min cash). This is period 0 of the model.

---

## 4. Phase 2 — Operating forecast (integrated 3-statement)

Standard 3-statement engine. Each schedule = ENTER → CALCULATE → EXIT, one result row per calc block.

| Schedule | Exit line → |
|---|---|
| Revenue (volume × price) | IS revenue |
| Costs (variable + fixed) → EBITDA | IS |
| Capex + depreciation waterfall (PP&E corkscrew) | IS deprec; BS PP&E; CFS capex |
| Working capital (days) | CFS Δ NWC; BS balances |
| Tax (mind interest-deductibility cap) | IS tax; BS deferred tax |

Build IS → CFS → BS as **links** (P3). Net income → top of CFS and → retained earnings corkscrew. CFS closing cash → BS cash. The BS must balance before you wire the debt sweep. **Verify the BS balances with test data first.**

---

## 5. Phase 3 — Debt stack & cash sweep (the hard part)

The "Calc_Debt" tab. This is where LBOs are won or lost.

**Each tranche = a corkscrew** (P4):
```
Opening + Drawdowns − Mandatory amortisation − Cash-sweep repayment = Closing
Interest = rate × OPENING balance        (P6 — kills circularity)
```
PIK tranches: interest accrues to the balance instead of being paid in cash (`Closing = Opening × (1 + PIK rate)`).

**Cash available for sweep** (one block, in priority order):
```
  CFADS (cash flow available for debt service)
  − Mandatory amortisation (contractual)
  − Minimum cash balance to retain
  = Cash available to sweep
```

**Cash sweep — a sequence of `MIN()` down the stack** (P5). Surplus repays the most senior debt first, then the next, before any reaches equity:
```
Senior sweep   = MIN( cash available,            senior opening − mandatory amort )
Cash left      = cash available − senior sweep
2nd-lien sweep = MIN( cash left,                 2nd-lien opening )
Cash left      = cash left − 2nd-lien sweep
… and so on down the stack; any residual → cash / equity
```

**Revolver** sits alongside as the *liquidity* plug (covers a shortfall): `Draw/(repay) = −MIN(shortfall, available limit)`. The revolver keeps the model solvent; the sweep deleverages it — different jobs.

**Flag the user to finish:** sweep percentage (often 50%/75%, not always 100%), leverage-based pricing grid (margin steps with Net Debt/EBITDA), excess-cash-flow definition, covenant tests. Scaffold a single sweep at 100% first; mark where to refine.

---

## 6. Phase 4 — Exit & returns

The "Exit_Returns" tab.

```
Exit EV     = Exit LTM EBITDA × Exit multiple
Exit equity = Exit EV − exit net debt
```

**Sponsor equity cash flows** across the hold:
- Period 0: − sponsor equity invested (from Sources & Uses)
- Hold years: + any dividends / distributions
- Exit year: + sponsor share of exit equity (after management/option dilution)

**Metrics (P7) — show together:**
- **IRR** = `XIRR(equity cash flows, dates)` — annualised, time-weighted. Target 20–25%+.
- **MOIC** = total cash returned ÷ total invested. Ignores timing; shows absolute scale.
- Show **gross** (deal) and, if a fund layer exists, **net** (after fees & carry).
- Tabulate IRR/MOIC by exit year so the user sees the effect of hold length.

**Why the sweep matters for returns:** faster debt paydown → lower net debt at exit → higher exit equity → higher IRR. Make that linkage live in the model.

---

## 7. Value-creation bridge (P8)

The "Value_Creation_Bridge" tab. Decompose the equity gain from entry to exit into four reconciling components:

| Component | Roughly |
|---|---|
| **EBITDA growth** | (Exit EBITDA − Entry EBITDA) × entry multiple |
| **Multiple expansion** | Exit EBITDA × (exit multiple − entry multiple) |
| **Debt paydown** | reduction in net debt over the hold |
| **Cash generation** | cumulative free cash / dividends not already counted |

**Check:** the four components must sum to (exit equity − entry equity). Build that reconciliation as a check. This is the output IC reads to see *where the return came from* — financial engineering vs operating growth.

---

## 8. Architecture & craft notes

- **Stacked vs hub-and-spoke:** PE/IB convention favours **stacking** schedules vertically on a shared horizontal timeline (vertical audit arrows, fewer cross-tab links). The tab list in §2 is the hub-and-spoke version; you may stack the `Calc_*` blocks onto fewer sheets if the user prefers — keep perfect period alignment either way.
- **Simplified single-sheet pattern (valid for a quick/teaching model):** a lightweight LBO can live on one sheet as: *deal cost & financing inputs → growth assumptions → a pre-LBO vs after-LBO income statement side by side → cash-flow-to-equity → terminal value of equity/firm*. The defining solvency test in this style is **cash flow to equity must stay positive every year** under the chosen debt/repayment schedule — if it goes negative, the leverage is too aggressive and the schedule must change. Use this pattern when the user wants a fast structural model, not a full integrated three-statement build; flag clearly that tranches, cash sweep and a balancing balance sheet are collapsed.
- **Circularity (P6):** default to opening-balance interest. If the house style needs average-balance interest, add an explicit on/off **circuit breaker** input and document it on Cover — never just leave iterative calc on.
- **No nested IFs, no long formulas:** sweep logic is a *sequence of one-step `MIN()` rows*, not one giant nested formula. Decompose.
- **Sensitivity machine:** two-way data tables — entry multiple × exit multiple (on IRR), and leverage × exit multiple. Tornado on the key drivers.

---

## 9. Checks framework (LBO)

Each returns OK/ERROR; master check on Cover and echoed in every freeze pane.

**Core:** BS balances (A − L − E = 0) • CFS closing cash = BS cash • each debt corkscrew ties (open + moves = close) • retained-earnings corkscrew ties • no error cells • every input sourced.

**LBO-specific:**
- [ ] **Sources = Uses** at entry (to the cent)
- [ ] **Debt never goes negative** (sweep can't repay more than the balance)
- [ ] **Minimum cash maintained** every period (revolver covers shortfalls)
- [ ] **Revolver within limit**
- [ ] **Exit equity = exit EV − exit net debt**
- [ ] **Value-creation bridge reconciles** (4 components = exit equity − entry equity)
- [ ] **MOIC = distributions ÷ invested**; **IRR sign-consistent** (one outflow then inflows)
- [ ] **Leverage sane** (opening Net Debt/EBITDA within deal range; covenant headroom ≥ 0 if modelled)

---

## 10. Build sequence

1. Cover, Contents, Inputs, Timeline (entry = period 0), Scenarios
2. **Transaction block** — entry EV, Sources & Uses, Sources = Uses check, Day-1 pro-forma BS
3. Operating forecast — Revenue → Costs → EBITDA → Capex/Deprec → Working capital → Tax
4. Statements — IS → CFS → BS; **confirm BS balances on test data before wiring debt**
5. Debt stack — corkscrew per tranche → interest (opening balance) → cash sweep `MIN()` chain → revolver
6. Exit & returns — exit EV, equity bridge, IRR (`XIRR`) + MOIC by exit year
7. Value-creation bridge + reconciliation check
8. Sensitivity data tables
9. Checks; master check on Cover
10. Dashboard — deal name, scenario, entry/exit assumptions, IRR, MOIC, leverage, downside, bridge

**Test data first:** simple round numbers (Entry EBITDA 100, multiple 10×, leverage 5×) so you can verify the transaction ties, the BS balances and the sweep behaves before real data hides bugs.

---

## 11. Placeholders & handover — REQUIRED

1. **Placeholder inputs** clearly labelled and yellow-shaded (e.g. `Exit multiple [PLACEHOLDER — confirm]`).
2. **"TO COMPLETE" list on Cover:** every place needing real data, deeper detail, or judgement.
3. **Flag depth deliberately left out**, e.g.: "Debt: single senior tranche + revolver scaffolded — add 2nd lien / mezz / PIK here"; "Sweep: 100% single-tier — add sweep % and pricing grid"; "Management equity: not modelled — add rollover + option pool dilution"; "PPA/goodwill: not modelled — add if asset step-up matters for tax/D&A".
4. **State assumptions up front** in one short paragraph: model type, standards followed, what's placeholder vs real.
5. **Verify before handover:** Sources = Uses ties; BS balances every scenario; debt never negative; min cash held; IRR/MOIC compute; bridge reconciles; no nested IFs or long formulas anywhere; test data gives predictable outputs. Confirm this scan passed in your summary.

Hand over a correct skeleton with live links and formulas — plus a clear map of what's left to finish.

---

## 12. Talk to the user in plain English

Lead with a one-paragraph plain-English summary, then structured detail under headings, tables for comparisons, checklists for steps. Define any term on first use (e.g. "CFADS = cash flow available for debt service"). Point the user to the matching section of the **Training Manual** to finish each schedule.

---

## Appendix — where PE sits vs neighbouring asset classes

| Model | Focus | Distinctive vs LBO |
|---|---|---|
| **LBO / buyout** | Sponsor equity return via leverage + operating growth | Cash sweep, exit multiple, IRR/MOIC |
| **Growth equity** | Return mainly from revenue growth, less leverage | Lighter debt, longer runway, value from growth not engineering |
| **Project finance** | Coverage ratios on an SPV | More structurally complex; debt *sculpting* to a target DSCR/LLCR, not a sweep to an exit |
| **Private credit** | Lender's view of the same borrower | Borrower-level forecast but prioritises covenant headroom & collateral, not exit returns |
| **PE fund** | LP/GP economics over a portfolio | Adds capital calls, distributions, carry waterfall, TVPI/DPI — see the general skill |

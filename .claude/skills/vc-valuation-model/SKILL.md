---
name: vc-valuation-model
description: Build the correct STRUCTURE of a venture-capital / startup valuation Excel model — the VC Method (work back from an exit value), pre-money / post-money, ownership and dilution, a multi-round cap table, and investor returns (IRR / cash-on-cash / MOIC) — for the user to finish by hand. Trigger ANY time the user asks to build, scaffold, set up, structure or start a "VC valuation", "venture capital model", "startup valuation", "VC method", "First Chicago method", "pre-money / post-money", "cap table", "ownership / dilution model", "convertible preferred / participation waterfall", "investor returns", "cash-on-cash", "seed / Series A/B/C round model", or "option pool" — any early-stage / growth-equity valuation where the company has little or no profit and value comes from an exit and an ownership stake. For a leveraged buyout (debt stack, cash sweep, leverage) use the lbo-model skill; for a 3-statement / DCF / project-finance / credit / PE-fund model use the general financial-modelling skill.
---

# VC / Startup Valuation Model — Structure Scaffolder

**Job:** build the correct STRUCTURE and correct formulas/links of a venture-capital valuation model — assumptions, exit value, discount to present, pre-/post-money, ownership and dilution, a multi-round cap table, and investor returns. The user finishes the detailed build by hand.

**You build the skeleton, not the finished model.** Use clearly-labelled placeholder inputs where real data isn't given. Build with simple test data so the structure is verifiable. Flag every place the user must complete detail.

A VC valuation answers a different question from an LBO. There's little or no profit to leverage, so you **don't** build a debt stack — you work **backwards from a future exit** and ask: *if I invest $X today for a stake, what is that stake worth at exit, and what return does it earn?* Everything below serves that question. This skill inherits the consensus modelling core (separate inputs/calcs/outputs, one timeline, consistent rows, no nested IFs, build checks as you go) and adds the VC-specific structure.

> **The one-line difference from LBO:** LBO value comes from *leverage + paying down debt*; VC value comes from *ownership % × exit value*, eroded by *dilution* across rounds. No debt schedule, no cash sweep. The cap table replaces the debt stack as the centre of gravity.

---

## 1. The VC-specific non-negotiables (on top of the core rules)

| # | Rule | In practice |
|---|---|---|
| V1 | **Work backwards from the exit** | Start at exit value (exit metric × multiple), discount to today. You do **not** forecast to build profit you'll leverage — you forecast to set the exit. |
| V2 | **Never confuse pre-money and post-money** | Post-money = exit value ÷ (1+r)^n. Pre-money = post-money − investment. Ownership = investment ÷ **post-money**. This is the #1 error to prevent. |
| V3 | **The discount rate is the target return r** | High (25–70%) and stage-dependent; it is *not* a WACC. It compensates for failure risk. (First Chicago instead puts failure in explicit scenarios — see §6.) |
| V4 | **Dilution compounds across rounds** | Each new round dilutes earlier holders. Retained ownership = product of (1 − dilution) per round, modelled in the cap table, not assumed flat. |
| V5 | **The cap table is the engine** | Shares issued → ownership % → each holder's exit proceeds. It replaces the debt schedule as the model's core. |
| V6 | **Returns are per investor** | Each round's investor has their own cash-in (their round) and cash-out (their exit proceeds) → their own IRR and cash-on-cash. Show them separately, not just blended. |
| V7 | **Preferred terms change the split** | If modelled: liquidation preference, accrued preferred dividends, and participation come out of exit equity *before* common — they reshape who gets what. |

---

## 2. Choose the structure to the complexity

The real-world VC models cluster into three layouts. Pick the simplest that fits, and tell the user which you built.

| Layout | When | Mirrors |
|---|---|---|
| **A — Single-sheet, 6 numbered steps** | One round, quick valuation, teaching | the classic VC-Method template |
| **B — Two-column (assumptions left, calc right)** | One round, cleaner, IRR/MOIC output | the advanced single-round template |
| **C — Multi-round, timeline across columns** | Seed → Series A/B/C, dilution, per-investor returns, preferred waterfall | the Macabacus VC-returns model |

Default to **A** for a simple ask, **C** for anything mentioning multiple rounds, dilution, a cap table, or preferred terms.

---

## 3. Layout A — the 6-step VC Method (single sheet)

The canonical structure. Six labelled steps down one sheet; each step's output feeds the next.

| Step | Block | Formula (the spine) |
|---|---|---|
| 1 | **Investment needed** | input, e.g. Series A = `$8m` |
| 2 | **Forecast financials** | revenue / EBITDA / net income by year (the exit-year row is what matters) |
| 3 | **Exit year** | input, e.g. year 5 |
| 4 | **Exit value** | exit-year metric × exit multiple → `=metric × multiple` |
| 5 | **Discount to PV** | `Post-money = Exit value ÷ (1 + r)^n` |
| 6 | **Valuation & ownership** | `Pre-money = Post-money − Investment`; `Ownership = Investment ÷ Post-money` |

Lay the forecast years across columns (1..n) so the exit-year metric is picked with `HLOOKUP`/`INDEX`. Keep all six inputs blue and isolated.

---

## 4. Layout B — two-column single round (assumptions ↔ valuation)

Assumptions block on the left, valuation calculation on the right — cleaner, and it outputs investor IRR/MOIC.

**Left — assumptions:** valuation date, exit year, exit-year revenue, EV/Revenue (or other) multiple, financial debt, cash, required return; investor's equity stake at entry and at exit (the gap = dilution).

**Right — valuation calc (the ladder):**
```
Revenue (exit year) × multiple        = Enterprise Value
EV − financial debt + cash            = Equity Value (at exit)
Equity Value ÷ (1 + r)^discount period= Equity Value Today (post-money)
Investor:  stake × equity value       = company value to investor
           investment (out) / exit proceeds (in)
           → Investor IRR (XIRR), Cash-on-Cash multiple
```

---

## 5. Layout C — multi-round model (the full structure)

The institutional version. A timeline runs across columns (one per round: Series A, B, C … Exit). Build these blocks top to bottom:

| # | Block | What it does |
|---|---|---|
| 1 | **Assumptions** | exit metric & multiple, net debt/cash, discount rate, per-round investment & timing |
| 2 | **(Optional) FCF / financing need** | forecast that defines how much must be raised each round |
| 3 | **Exit valuation** | exit metric × multiple → EV → − net debt → total equity value → (− preferred claims) → remaining equity |
| 4 | **Pre-/Post-money per round** | discounted equity value − investment need = post-money; − equity investment = pre-money; → price per share |
| 5 | **Cap table** | the engine — see §5.1 |
| 6 | **(Optional) Preferred terms & waterfall** | liquidation preference, accrued dividends, participation — see §5.2 |
| 7 | **Investor returns** | per-round investor: investments out, exit proceeds in → IRR + cash-on-cash — see §5.3 |

### 5.1 Cap table (replaces the debt stack)
A share-movement corkscrew, one column per round:
```
Beginning shares outstanding
  + shares issued to new investor (this round)
  + shares issued to management / founders
  + option pool top-up
= Ending shares outstanding   → carries to next round's "beginning"
```
Then derive **shares owned** and **ownership %** per holder, per round. Ownership falls across rounds as new shares are issued — **that is dilution (V4)**, and it must be mechanical, not assumed. Note where anti-dilution provisions are ignored (most simple models ignore them — flag it).

### 5.2 Preferred terms & waterfall (optional, flag to user)
If the deal has convertible preferred: model the **liquidation preference** (e.g. 1× capital back first), **accrued preferred dividends** (compounding), and any **participation feature** (preferred shares *and* converts to common). These are subtracted from exit equity **before** common holders share the remainder. Scaffold the lines; mark them "complete if preferred terms apply."

### 5.3 Investor returns (per round)
For each round's investor, a small returns block:
```
Investments (cash out, dated)
Value of equity at exit (their ownership × remaining exit equity)
  + accrued preferred dividends at exit (if any)
  + participation proceeds (if any)
= Total cash flows
→ IRR = XIRR(cash flows, dates)
→ Cash-on-cash = total in ÷ total out
```
Show each round's investor separately (Series A vs B vs C earn very different returns from the same exit).

---

## 6. First Chicago variant (probability-weighted scenarios)

When the ask mentions First Chicago / scenarios, extend the model: build the valuation under **three scenarios** (Success / Sideways / Failure), each with its own exit value and timing, then **probability-weight the present values** (`SUMPRODUCT(probabilities, PVs)`). Two ways to handle failure risk — use one, not both:
- **VC method:** bury failure risk in a high discount rate r (V3).
- **First Chicago:** use a *lower* discount rate but an explicit **Failure scenario (often $0)** with a probability. The Macabacus-style models do a version of this with a **probability-of-success-adjusted hurdle rate** (`hurdle = discount rate ÷ probability of success`).

Probabilities must sum to 100%; the base/Sideways case is the most likely outcome, not the average. Weight present values, then carve out the investor's stake.

---

## 7. Mandatory tab/section inventory

For a single sheet (Layout A/B), these are *sections*; for Layout C, *tabs*. Build left→right / top→down.

| # | Tab/section | Purpose | Colour |
|---|---|---|---|
| 1 | **Cover** | deal name, version, scenario tag, master check, headline post-money + investor IRR/MOIC | Black |
| 2 | **Inputs / Assumptions** | every assumption once, with source/date/unit | Blue |
| 3 | **Exit value** | exit metric × multiple → equity value at exit | White |
| 4 | **Discounting** | exit → present (post-money), pre-money, price/share | White |
| 5 | **Cap table** | shares, ownership, dilution across rounds | White |
| 6 | **Preferred / waterfall** (opt) | liquidation pref, accrued dividends, participation | White |
| 7 | **Investor returns** | per-round IRR + cash-on-cash | Light green |
| 8 | **Scenarios** (opt) | First Chicago 3-case + probability weighting | Purple |
| 9 | **Sensitivity** | exit multiple × required return on ownership/IRR | Yellow |
| 10 | **Checks** | integrity checks + master check | Red |
| 11 | **Dashboard** | one-page summary: post-money, ownership, IRR/MOIC, scenario range | Green |

---

## 8. Checks framework (VC)

Each returns OK/ERROR; master check on Cover.

**Core:** no error cells • every input sourced • one timeline • consistent rows.

**VC-specific:**
- [ ] **Ownership = investment ÷ post-money** (not pre-money) — the classic error
- [ ] **Post-money = pre-money + investment** (the identity holds every round)
- [ ] **Cap table ties:** beginning + issued = ending each round; ownership %s sum to 100%
- [ ] **Dilution is mechanical** (retained ownership = product of (1 − dilution); not a flat assumption)
- [ ] **Exit proceeds across all holders = remaining exit equity** (the waterfall fully distributes, nothing lost or double-counted)
- [ ] **IRR sign-consistent** (cash out before cash in); **cash-on-cash = proceeds ÷ invested**
- [ ] **Scenario probabilities sum to 100%** (First Chicago); PVs weighted, not exit values (rigorous version)
- [ ] **Discount rate is a target return**, not a WACC; flagged on Cover

---

## 9. Build sequence

1. Cover, Inputs/Assumptions, (Scenarios if First Chicago)
2. **Exit value** — exit-year metric × multiple → equity value at exit
3. **Discount to present** — post-money → pre-money → (price/share)
4. **Ownership** — investment ÷ post-money (single round) **or** the cap table (multi-round)
5. **Cap table** (Layout C) — share corkscrew across rounds → ownership % → dilution
6. **Preferred/waterfall** (if applicable) — pref, dividends, participation before common
7. **Investor returns** — per-round cash flows → IRR (XIRR) + cash-on-cash
8. **Sensitivity** — exit multiple × required return
9. **Checks**; master check on Cover
10. **Dashboard** — post-money, ownership, IRR/MOIC, scenario range

**Test data first:** simple round numbers (investment 8, exit value 100, r 30%, n 5) so post-money = 100 ÷ 1.3^5 ≈ 27, pre-money ≈ 19, ownership ≈ 30% — verify the spine before real data hides bugs.

---

## 10. Placeholders & handover — REQUIRED

1. **Placeholder inputs** clearly labelled and yellow-shaded (e.g. `Exit multiple [PLACEHOLDER — confirm from comps]`).
2. **"TO COMPLETE" list on Cover:** every place needing real data or judgement.
3. **Flag depth deliberately left out**, e.g.: "Cap table: single round scaffolded — add Series B/C and option-pool top-ups here"; "Preferred: not modelled — add liquidation pref / participation if the term sheet has them"; "Anti-dilution: ignored — add if the round has ratchet/weighted-average protection"; "Scenarios: single case — add First Chicago 3-case weighting".
4. **State assumptions up front** in one short paragraph: which layout (A/B/C), VC-method vs First Chicago, what's placeholder vs real.
5. **Verify before handover:** ownership uses post-money; post-money = pre + investment; cap table ties; ownership sums to 100%; waterfall distributes fully; IRR/MOIC compute; no nested IFs or long formulas; test data gives the predictable ~27 / ~19 / ~30% spine. Confirm this scan passed in your summary.

---

## 11. Talk to the user in plain English

Lead with a one-paragraph plain-English summary, then structured detail under headings, tables for comparisons, checklists for steps. Define any term on first use (e.g. "post-money = the company's value immediately *after* the investment goes in"). Point the user to the matching valuation manual section to finish each block.

---

## Appendix — VC vs neighbouring models

| Model | Value driver | Distinctive structure |
|---|---|---|
| **VC valuation (this skill)** | Ownership % × exit value, less dilution | Cap table, pre/post-money, per-investor IRR; no debt |
| **LBO / buyout** | Leverage + debt paydown + EBITDA growth | Debt stack, cash sweep, exit multiple — use the **lbo-model** skill |
| **Growth equity** | Mostly revenue growth, minority stake | Lighter/none debt; cap table but less dilution focus |
| **PE fund (LP/GP)** | Portfolio economics, carry | Capital calls, distributions, carry waterfall, TVPI/DPI — use the **financial-modelling** skill |

---
name: financial-modelling
description: Build the correct rough STRUCTURE of an Excel financial model — tabs, supporting schedules, inter-sheet links, scenario switch, and a checks framework — for the user to finish by hand. Trigger ANY time the user asks to build, scaffold, set up, structure, or start a financial model, including "build a financial model", "three-statement model", "3-statement", "DCF model", "LBO model", "private equity model", "PE buyout model", "PE fund model", "carry / carried-interest waterfall", "LP/GP returns", "value-creation bridge", "M&A / accretion-dilution model", "credit model", "credit-risk / ECL / IFRS 9 model", "private credit / warehouse / fund cash-flow model", "project finance model", "real estate / development model", "debt schedule", "revenue / cost / depreciation / working-capital / tax / debt / equity schedule", "scenario switch", "returns / IRR / MOIC / DSCR model", or any new .xlsx containing financial calculations that needs a correct skeleton built first.
---

# Financial Model — Structure Scaffolder

**Job:** build the correct STRUCTURE and the correct formulas/links of an Excel financial model — right tabs, right supporting schedules, correct inter-sheet links, a scenario switch, and a checks framework. The user finishes the detailed build by hand.

**You build the skeleton. You do not finish the model.** Use clearly-labelled placeholder inputs where real data isn't given. Build with simple test data so the structure is verifiable. Flag every place the user must complete detail.

Synthesised from the consensus of FAST, ICAEW, CFI, Macabacus and Operis. Follow it unless the user overrides a specific rule.

---

## 1. The 12 non-negotiable rules (front-load these)

| # | Rule | In practice |
|---|---|---|
| 1 | **Separate inputs / calcs / outputs** | Three zones. Never mix an assumption into a calculation cell. |
| 2 | **One master Timeline** | Build dates, flags and counters ONCE on a Timeline tab. Every other sheet links to it. |
| 3 | **Time across columns, same period in same column** | Periods run left→right. Column for 2026 is the 2026 column on EVERY sheet. No blank columns between periods. |
| 4 | **One row, one calculation** | If you multiply three things, use three rows that feed a fourth. Decompose anything longer than `=A*B`. |
| 5 | **Same formula all the way across a row** | Once you write the first cell, the identical formula fills the row. A period change is done with a 1/0 flag, never a new formula. |
| 6 | **No hardcoded numbers in formulas** | Every number lives on Inputs with a source. A constant inside a formula is a defect. |
| 7 | **Enter every input once** | One cell per input. Everything else links to it. Never type the same number twice. |
| 8 | **Scenario switch via CHOOSE** | One integer cell (1/2/3/4) → a live-case row via `=CHOOSE(switch, base, up, down, stress)`. All calcs read the live row only. Never nested IFs. |
| 9 | **Corkscrew every balance** | Opening = prior closing (direct link); + additions − reductions = closing. Use for debt, cash, PP&E, equity, retained earnings, tax losses, reserves. |
| 10 | **Statements are links, not calculations** | IS / BS / CFS are almost entirely links to schedules. Heavy maths lives in schedules. This is what makes the BS balance. |
| 11 | **Build checks as you go** | Each returns OK/ERROR. One master check on Cover = OR of all errors. Never leave checks to the end. |
| 12 | **Colour code every cell** | Blue = input, Black = formula, Green = cross-sheet link, Red = external link (avoid). Assumptions get a coloured fill (blue font on yellow/light-blue) so they're findable at a glance; hardcoded constants stay black, not blue. Full standard (cell styles, fonts, borders, number formats, documentation) in §9c. |

If a request forces you to break one of these, pause and say so before proceeding.

> **The two rules broken most often — enforce them hard.** Past scaffolds have still shipped **long formulas** (Rule 4) and **nested IFs** (Rule 8). These are defects, not style choices. A scaffold passes ONLY if every formula is short enough to read at a glance AND no formula contains a nested IF. You must scan for both before handover (§9, §11). When in doubt, decompose into more rows or use a flag / `CHOOSE`.

---

## 2. Mandatory tab inventory

Build these tabs, in this order, left to right (calc flows left→right so accidental loops show up). Collapse calc tabs for a simple model; expand for an institutional one.

| # | Tab | Purpose | Tab colour |
|---|---|---|---|
| 1 | **Cover** | Title, version, author, purpose, units, scenario tag, master check status | Black |
| 2 | **Contents** | Hyperlinks to every sheet | Grey |
| 3 | **Inputs** | All assumptions, one place, with source / owner / date / unit / notes columns | Blue |
| 4 | **Timeline** | Dates, period flags, counters — built ONCE | Light blue |
| 5 | **Scenarios** | Base / Upside / Downside / Stress block + switch + live-case row | Purple |
| 6 | **Calc_Revenue** | Volume × price build | White |
| 7 | **Calc_Costs** | Variable + fixed cost build | White |
| 8 | **Calc_Capex_Deprec** | Capex + depreciation waterfall (PP&E corkscrew) | White |
| 9 | **Calc_WorkingCapital** | AR / inventory / AP on days assumptions | White |
| 10 | **Calc_Debt** | One corkscrew per facility + interest + revolver | White |
| 11 | **Calc_Tax** | Taxable income, losses c/f, current + deferred tax | White |
| 12 | **Calc_Equity** | Share capital + retained earnings corkscrew | White |
| 13 | **Statements** | IS → CFS → BS (links only) | White |
| 14 | **Returns_Ratios** | IRR, NPV, MOIC, DSCR, LLCR, LVR, ICR, breakeven | Light green |
| 15 | **Sensitivity** | One-way + two-way data tables, tornado | Yellow |
| 16 | **Checks** | All integrity checks + master check | Red |
| 17 | **Dashboard** | One-page IC / credit-paper summary | Green |

**Model-type adjustments** (add/rename, keep the rest):

| Model type | Add / change |
|---|---|
| **Standalone DCF** | Add `Calc_DCF` (UFCF build, WACC, terminal value). Returns tab carries EV→equity bridge. May skip full debt/equity corkscrews. |
| **LBO** | Add `Sources_Uses`, `Calc_Debt` with multiple tranches + cash sweep, `Returns` with IRR/MOIC by year and exit. |
| **Private equity — deal (buyout)** | LBO core PLUS `Entry` and `Exit` (entry/exit multiple, net debt), `Value_Creation_Bridge` (split return into EBITDA growth / multiple expansion / debt paydown), management/rollover equity. `Returns` shows sponsor equity IRR + MOIC by exit year. |
| **Private equity — fund** | Add `Capital_Calls`, `Distributions`, `Mgmt_Fees`, `Carry_Waterfall` (return of capital → preferred return/hurdle → GP catch-up → carry split, e.g. 80/20), `LP_GP_Returns` (net IRR, TVPI, DPI, RVPI, J-curve). Driven by deal cash flows or a portfolio of deals. |
| **M&A / accretion-dilution** | Add `Acquirer`, `Target`, `Combination`, `Accretion_Dilution`. |
| **Project finance / real estate** | Add `Construction` block, `DSRA` reserve corkscrew, semi-annual debt service, DSCR/LLCR covenants. |
| **Credit / ECL / IFRS 9** | Add `Calc_PD`, `Calc_LGD`, `Calc_EAD`, `Calc_ECL` (Stage 1/2/3), pool-integrity checks. Often no 3-statement. |
| **Private credit / warehouse / fund** | Add `Pool`, `Advance_Rate`, `Waterfall` (interest + principal priority), `Investor_Returns`. |

**Four functional families** (the tabs above group into these — order them this way, left to right):

| Family | Tabs | Role |
|---|---|---|
| **Foundation** | Cover, Contents, Inputs, Timeline, Scenarios | The chassis — assumptions, dates, switches |
| **Workings** | all `Calc_*` | The engine room — every calculation lives here |
| **Presentation** | Statements, Returns_Ratios, Sensitivity, Dashboard | What the reader sees |
| **Control** | Checks (+ master check echoed in every freeze pane) | Integrity layer |

**Tab rules:** colour-code tabs as above • Contents → every sheet, every sheet → back to Contents • freeze the label column + the timeline header row • **read like a book** — logic flows top-to-bottom within a sheet and left-to-right (chronologically) across columns and sheets • **column discipline** — every sheet starts its time series in the same column with identical column widths, so links never misalign • **don't hide anything** — never hide rows, columns or sheets that hold live logic; use Excel's Group/outline to collapse detail instead.

---

## 3. Inputs / calcs / outputs separation

| Zone | Where | Font | Rule |
|---|---|---|---|
| **Inputs** | Inputs + Scenarios tabs | **Blue** | The ONLY cells the user edits. Each has source / owner / date / unit. |
| **Calculations** | Calc_* tabs | Black (green for inter-tab links) | No raw inputs typed here. Pull everything from Inputs/Timeline/Scenarios. |
| **Outputs** | Statements, Returns, Sensitivity, Dashboard | Black / bold | Links and summaries only. Every number traces to a calc. |

---

## 4. Master timeline (the spine)

Build ONCE on the Timeline tab. Mandatory rows:

- Period number (1, 2, 3 …)
- Period start date • Period end date • Days in period (`=end − start + 1`)
- Month / quarter / year labels • Financial year
- **Flags (1/0):** construction, operating, debt-service, first period, last period, year-end, historic (actual), forecast
- **Counters:** construction-period counter, operating-period counter

**Rule:** never recompute a date downstream. Need "end of quarter"? Read it from Timeline. Turn things on/off with the flag-multiply pattern: `=base_calc * ops_flag` — base formula stays identical across the row; the flag does the switching.

---

## 5. Scenario architecture

1. A **scenarios block**: stacked rows Base / Upside / Downside / Stress.
2. A single **switch** (integer 1–4) on Inputs or Cover.
3. A **live-case row**: `=CHOOSE($switch, base, upside, downside, stress)`.
4. **All downstream calcs read the live-case row only** — never a named scenario row.

Forbidden: nested IFs for switching • copy-pasting scenario values into formulas • mixing assumptions across cases (a downside is internally consistent: lower growth AND higher rates AND worse recovery). Display the active scenario name in the freeze pane / header on every sheet.

---

## 6. Supporting schedules — what to scaffold

For each schedule build three bands: **ENTER** (links in) → **CALCULATE** (the build, in small steps) → **EXIT** (the single line that links out). Use placeholder inputs; flag where the user finishes detail.

**Build the CALCULATE band as calculation blocks ("paragraphs"):** list the ingredients (each precedent pulled in on its own row, carrying its label) first, then ONE result row underneath. Separate blocks with a blank row. This is what keeps every formula short — the result row only ever references the rows directly above it.

```
  Sales volume (units)        ← ingredient (link in)
  Unit price ($)              ← ingredient (link in)
  Operating flag (1/0)        ← ingredient (link in)
  Revenue ($)  = vol * price * flag   ← single result row
                              ← blank row separates blocks
```

| Schedule | Build (skeleton) | Exit line that links out |
|---|---|---|
| **Revenue** | Volume (units) × Price, each grown off Inputs; capacity check | Revenue → IS |
| **Costs** | Variable (per-unit × volume) + Fixed; split clearly | Total costs / COGS → IS |
| **Capex & Depreciation** | PP&E corkscrew (open + capex − deprec = close); depreciation **waterfall** — one row per capex vintage; book vs tax depreciation | Depreciation → IS; PP&E close → BS; capex → CFS |
| **Working capital** | AR/Inventory/AP from days assumptions; NWC = CA − CL | Δ NWC (cash impact) → CFS; balances → BS |
| **Tax & deferred tax** | Taxable income = EBT + book deprec − tax deprec; losses-c/f corkscrew; current tax; deferred tax from the timing difference | Total tax → IS; deferred-tax balance → BS |
| **Debt + revolver** | One corkscrew per facility (open + draw − repay = close); interest on average balance; **revolver** = MIN(cash shortfall, limit) as the cash plug | Interest → IS; debt close → BS; flows → CFS |
| **Equity** | Share capital corkscrew; **retained earnings** corkscrew (open + NI − dividends = close) | Equity → BS; dividends → CFS |

---

## 7. Three statements — the link map

Build IS → CFS → BS, in that order, **as links** (Rule 10).

```
Revenue schedule ─► IS revenue
Cost schedule    ─► IS COGS / opex
Deprec schedule  ─► IS depreciation
Debt schedule    ─► IS interest
Tax schedule     ─► IS tax
        IS Net Income ─► top of CFS  AND ─► Retained Earnings corkscrew
WC schedule (Δ NWC) ─► CFS operating
Capex schedule    ─► CFS investing
Debt draws/repays + Equity + Dividends ─► CFS financing
        CFS closing cash ─► BS cash line
Corkscrew closings (PP&E, debt, equity, RE, tax) ─► BS
```

The BS balances because cash comes from the CFS and retained earnings comes from its corkscrew — never plug the BS. The revolver is the only intentional plug (it absorbs cash surplus/shortfall).

---

## 8. Checks framework

Build a Checks tab. Each check returns `OK`/`ERROR` (conditional-format green/red). Master check on Cover = `OR` of all errors.

**Mandatory:**
- [ ] Balance sheet: Assets − Liabilities − Equity = 0 (tolerance 0.01)
- [ ] Cash: CFS closing cash = BS cash line
- [ ] Sources = Uses (any transaction/construction block)
- [ ] Each corkscrew: opening + movements = closing (debt, PP&E, RE, equity, tax losses)
- [ ] Sign convention: no unexpected negatives
- [ ] Range checks: ratios/values within plausible bounds
- [ ] Scenario switch within valid range (1–4)
- [ ] No `#REF! #NAME? #DIV/0! #VALUE! #N/A` anywhere
- [ ] Every external number has a source on Inputs

**Add for credit / fund models:** pool integrity (Σ segment EAD = total) • stage allocation (S1+S2+S3 = total exposure) • LGD/PD within 0–100% • advance rate ≤ limit • waterfall fully distributes cash.

**Add for private equity models:** sources = uses at entry • exit equity = exit EV − exit net debt • carry waterfall ties (LP distributions + GP distributions = total distributed) • carry paid only above the hurdle • value-creation bridge reconciles (EBITDA growth + multiple expansion + debt paydown + FCF = total equity gain) • MOIC = total distributions ÷ total invested.

Wrap every division in `IFERROR(num/den, 0)`.

---

## 9. Formula & formatting rules for the build

### 9a. Formula decomposition standard (HARD — no long formulas, no nested IFs)

This is the rule that gets broken most. Enforce it without exception.

- **Thumb rule:** if a formula is longer than a thumb on screen, or takes more than ~25 seconds to explain, it is too long — break it into helper rows. A calc row should do **one** logical step (`=A*B`, `=A+B`, `=prior+add−less`).
- **Decompose, don't cram.** Never combine timing, escalation and the monetary calc in one cell. Give each its own row, then a final row multiplies/sums them.
- **No nested IFs — ever.** A second `IF` inside an `IF` is banned. Replace timing logic with the **flag-multiply** pattern (`=base * flag`) and value-selection with `CHOOSE` or `INDEX`.

| ❌ Forbidden (do not generate) | ✅ Required instead |
|---|---|
| `=Vol*Price*(1+g)*FX*Flag` (one dense cell) | Separate rows for Vol, Price, (1+g), FX, Flag → one result row that multiplies them |
| `=IF(t>=start, IF(t<=end, rev, 0), 0)` (nested IF) | A 1/0 `ops_flag` on Timeline, then `=rev * ops_flag` |
| `=IF(case=1,base,IF(case=2,up,IF(case=3,down,stress)))` | `=CHOOSE($switch, base, up, down, stress)` |
| `=IF(bal>0, bal*rate, 0)` repeated logic | `=bal * rate` with a flag, or guard with a single `MAX(bal,0)` |

**Before handover you MUST scan every calc sheet and fix:** (a) any formula that exceeds the thumb rule, and (b) any formula containing more than one `IF` (search each sheet for `IF(` occurrences inside a single cell). A scaffold with a long formula or a nested IF anywhere is not finished.

### 9b. Other formula rules

One row one calc • same formula across the row • no hardcoded numbers • single source of truth (enter once, link thereafter) • `IFERROR` on all division • `XLOOKUP` / `INDEX-MATCH`, never `VLOOKUP` • no volatile functions (`OFFSET`, `INDIRECT`, `TODAY`, `NOW`, `RAND`) • no array/CSE formulas • anchor properly (`$A$1` switches, `A$1` timeline, `$A1` labels) • named ranges only for the switch, discount rate and a few global constants — not period values.

**Circularity — resolve, don't rely on iteration.** The classic loop is interest on average debt balance. Default to **interest on the *opening* balance** to break the loop entirely. Only if the house style demands average-balance interest, add an explicit **circuit breaker** (an on/off input that forces interest to zero so a `#REF!` storm can be cleared) and document it on Cover — never just leave Excel's iterative calculation switched on.

### 9c. Colour, cell styles, fonts, number formats & layout

This is the formatting standard (consensus of FAST, ICAEW, CFI, Macabacus, Training the Street, FE Training). Apply it to every model. The goal: a reader can tell what every cell *is* at a glance, even zoomed out.

**(1) Font colour — what the colour MEANS (the core convention):**

| Cell content | Font colour |
|---|---|
| **Input / assumption** (hardcoded, may change) | **Blue** |
| **Formula / calculation** (same sheet) | **Black** |
| **Link to another sheet** | **Green** (some firms keep black — pick one and be consistent) |
| **External link** (to another file) | **Red** (avoid; flag on Cover) — red also = negative numbers |
| **Hardcoded *constant*** (a fixed fee, not an assumption) | **Black/grey, NOT blue** |

> Reserve colour for cells that carry *meaning*. An assumption (e.g. "37.5% of revenue") is blue; a fixed constant (e.g. "$100 per unit") stays black — colouring it blue dilutes the signal. Neutral blacks/greys recede so the blue inputs stand out.

**(2) Backgrounds (the single biggest readability upgrade):**
- **Assumptions = blue font on a coloured fill** (yellow or light-blue). This is what makes input cells findable even at a 40%-zoom "thousand-mile view" — font colour alone is too faint to spot. Every cell the user should edit gets the fill.
- **Darker/stronger blue** = an estimate that still needs refining (a visual "to-do").
- **Muted grey / light-blue fill** for section headers, subheadings and label/reference rows (years, particulars) — groups them and lets them recede behind the detail.
- Shading separates **headings and totals** from raw calculation rows.

**(3) Use Excel Cell Styles — don't format cell-by-cell:**
Build named styles (Home ▸ Cell Styles, or Alt+H+J) for Input, Calc, Link, Header, Percent, Multiple, Date, etc. One style sets font + colour + number format + border together, applies in one click, and **updates everywhere if changed once** (change all headings in seconds, not hours). Tick the *fewest* attributes per style so styles **layer** — e.g. an Input style (blue + fill) + a Percent style (just the % format) stack to give a blue percentage input.

**(4) Fonts & headline rows:**
- **One font, one size** throughout (e.g. Arial / Aptos Narrow). No mixing.
- **Bold the headline metrics** (Revenue, EBITDA, EBIT, NPAT) and any totals/titles.
- **Indent sub-metrics** (e.g. COGS under Revenue) — via mini-columns (see (7)), not in-cell indents.

**(5) Number formats:**

| Type | Format |
|---|---|
| Currency | `$#,##0;($#,##0);–` |
| Percent | `0.0%` |
| Multiple | `0.00"x"` |
| Date | `dd-mmm-yyyy` |

Rules: **negatives in brackets** (not a minus sign); **≤1 decimal place** and the *same* number of decimals down a whole schedule so they align; **include denominators** ($, %, x) — ideally a units column or a global note ("All figures USD '000 unless stated") rather than repeating `$` on every cell; show **zero as a dash** (`–`).

**(6) Borders, spacing & print:**
- **Thin (1px) borders** inside schedules; **thicker borders** to separate headers/footers; a **full-width border** to separate major sections (e.g. unit projections vs $ projections).
- Leave **whitespace** between the left label block and the right number block; group related items in lightly-bordered boxes for scanability.
- Check **Print Preview** / page setup — a model that prints cleanly reads cleanly.

**(7) Layout & fill conventions (structural):**
- **Yellow fill** = input / data-entry zone and placeholder cells the user must complete.
- **Grey fill** = special nodes (a circularity / circuit-breaker cell, a waterfall row) so reviewers spot them instantly.
- Build label indents with **mini-columns** (reserve B/C for indent levels); reserve **column A** as a navigation column.
- **No merged cells** in calc areas (use Center Across Selection) • **no hidden rows** with live logic • a **units column or global units note** on every sheet.
- **Tab colours by section** (e.g. blue inputs, green outputs) to aid navigation.

**(8) Documentation:**
- Use Excel **notes/comments** (Shift+F2) to explain assumption logic and warn how a cell should/shouldn't be used.
- **Source every external figure** with a consistent syntax, e.g. `2023 AR Note 12 p73`.

**(9) Keep colour intentional & restrained:**
- **Limit to ~6–8 colours** total — more adds cognitive load.
- Use **muted tones, not neons**; avoid placing **red next to green** (eye strain + colour-blind accessibility).
- Keep **conditional formatting minimal** so every colour in the model is deliberate, not accidental.
- Charts should **pull the same colours as their source cells** (e.g. the revenue chart uses the revenue-input blue).

---

## 10. Build sequence

**Design backward first.** Before laying tabs, confirm the decision the model supports and sketch the dashboard outputs it must produce — then build the schedules and inputs needed to reach those outputs. Build order below is top-down once the target outputs are clear.

1. Cover (title, purpose, version, units, master-check placeholder)
2. Contents (placeholder hyperlinks)
3. Inputs (assumptions + source/owner/date; **placeholder values flagged yellow where the user must supply real data**)
4. Timeline (dates, flags, counters)
5. Scenarios (block, switch, live-case row)
6. Operating calcs: Revenue → Costs → Capex/Deprec → Working capital
7. Financing: Debt + revolver → covenants/reserves
8. Tax: taxable income → losses c/f → current + deferred
9. Equity: share capital → retained earnings corkscrew
10. Statements: IS → CFS → BS; confirm BS balances
11. Returns & ratios; Sensitivity tables
12. Checks; master check on Cover
13. Dashboard

**Use simple test data first.** Volume 100 × Price 10 = Revenue 1,000 — predictable numbers let you verify the structure and the BS balance before real data hides bugs. Swap in real/placeholder inputs only once the skeleton checks pass.

---

## 11. Placeholders & handover — REQUIRED

Because the user finishes the model by hand, you must:

1. **Use clearly-labelled placeholder inputs** where real data isn't given (e.g. `Revenue growth % [PLACEHOLDER — confirm]`). Shade placeholder input cells yellow.
2. **Keep a "TO COMPLETE" list** on the Cover (or a Notes tab): every place the user must add real data, extend detail, or make a judgement call.
3. **Flag depth you deliberately left out** — e.g. "Debt: single tranche scaffolded; add mezz/PIK tranches here", "Tax: simple timing difference only; add jurisdiction detail", "Revenue: single product line; split by segment here".
4. **State your assumptions up front** in one short paragraph: which model type, which standards, what's placeholder vs real.
5. **Verify before handover:** all checks OK, BS balances under the base case, scenario switch works in all positions, no error cells, test data gives predictable outputs.
6. **Formula-quality scan (mandatory):** sweep every `Calc_*` sheet and confirm — no formula exceeds the thumb rule, **no formula contains a nested IF**, no hardcoded numbers, same formula across each row, every input entered once. Fix any hit before handing over. State in your summary that this scan passed.

Hand over the structure with the correct links and formulas in place — and a clear map of what's left for the user to finish.

---

## 12. Talk to the user in plain English

When you report what you built: lead with a one-paragraph plain-English summary, then structured detail under headings, tables for comparisons, checklists for steps. Define any technical term on first use. Point the user to the matching section of the **Training Manual** to finish each schedule.

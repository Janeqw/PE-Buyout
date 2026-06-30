---
name: committee-report
description: "House rules and structure for a professional investment committee report — also called a committee memo, IC memo, investment memo, or investment paper (interchangeable; this project's file is IC_MEMO.md). The buyer's balanced internal recommendation ending in a Proceed / Pass / Conditional verdict. ALWAYS use for ANY work on such a document — not only writing one, but also editing, restructuring, reformatting, shortening, consolidating or merging reports into one, or a readability pass on an existing memo. Trigger even when it sounds like a plain file chore — e.g. 'consolidate these reports', 'make IC_MEMO.md readable', 'shorten this' — because those edits must STILL follow the house rules (lead with the verdict, tables/charts/lists over prose, short sentences, say each fact once, show the downside). Also trigger when the write-up is messy, too long, or hard to read. Covers LBO, private credit, VC, real estate, infrastructure, fund (LP) and direct-equity deals. When in doubt, USE THIS SKILL."
---

# Investment Committee Report — House Rulebook

This is the operating rulebook for writing a professional investment committee report (also called a **committee memo**, IC memo, or investment paper — the names are interchangeable; in this project the file is `IC_MEMO.md`): the formal written recommendation a deal team puts to the senior partners (the investment committee) to approve or decline an investment. The structure here is the consensus standard across private equity, private credit, venture capital, real estate, and infrastructure practice. Follow it unless the user explicitly overrides a specific rule.

**These rules apply to edits, not just new drafts.** Whether you are writing a memo from scratch or *editing, consolidating, merging several reports into one, restructuring, reformatting, shortening, or doing a readability pass* on an existing one, the house rules below still hold. An edit must never leave the memo with the verdict buried, walls of long prose, or lists hidden inside paragraphs — if you find any of those, fix them as part of the edit.

**A note on how to talk to the user:** explain what you've built in plain English — short sentences, clear headings, tables, checklists. Define any jargon on the spot. Save the technical depth for the memo itself.

---

## What a committee report is (and is not)

An investment committee report is the single document that captures everything the firm knows about a potential investment, so a committee can vote yes or no. Two things must be true at once:

- It is an **analytical** document — rigorous, with numbers that tie.
- It is a **persuasion** document — it makes a clear recommendation.

**The golden balance: analysis first, persuasion second.** The best memos prioritise analytical rigour over salesmanship. IC members are experienced investors who will probe every assumption. A memo that minimises risks or glosses over weaknesses loses credibility fast.

> It is **not** an Information Memorandum / offering document (that's the *seller's* sales brochure). The IC memo is the *buyer's* internal, balanced assessment. Never write it like marketing.

---

## What to do the moment this skill triggers

1. **Identify the deal type** — buyout (LBO), private credit/loan, VC/growth, real estate, infrastructure, fund commitment (LP), or co-investment. The backbone is the same; emphasis shifts (see "Deal-type emphasis" below).
2. **Identify the stage** — is this a quick screen (1 page), a first/preliminary IC (thesis + early view), or a final IC (full memo with completed diligence)? Match the depth to the stage; don't write a 30-page final memo for a screen.
3. **Locate the numbers.** An IC memo presents the output of a financial model. If a model or model outputs exist, use them and keep every figure consistent with them. If they don't exist yet and are needed, say so — and if a model must be built, use the **financial-modelling** skill (and the **xlsx** skill for the file). This memo skill writes the *paper*; the modelling skill builds the *numbers*.
4. **Default output format.** A professional memo is a **Word (.docx)** document — use the **docx** skill to produce it. For a GitHub/portfolio README or a quick draft, **Markdown** is fine. Ask if unsure; default to .docx for anything described as a "deal paper", "IC memo", or "for committee".
5. **State up front, in one line,** what you're producing and any assumption you're making (deal type, stage, length target, what the numbers are sourced from).

---

## The 10 Golden Rules (non-negotiable)

1. **Lead with the recommendation.** The committee decides whether to keep reading in 60–90 seconds. The first half-page must state the deal, the headline returns, the top risks, and the recommendation. Never bury the verdict at the end.
2. **State a clear recommendation in standard form:** **Proceed / Pass / Conditional Proceed** — and if Conditional, list the specific conditions.
3. **Show the downside.** A one-sided memo isn't trusted. Every key risk gets a **mitigant**, and the analysis includes a **downside / stress case**, not just the base case. Do not minimise risks.
4. **Make every number tie to the model.** If the memo says 21% IRR, the model says 21% IRR, and the returns-attribution story explains *where* it comes from. Inconsistent numbers destroy credibility instantly.
5. **Be specific, not vague.** "Revenue grows 8% because of the X contract and Y expansion," never "strong growth expected." Specificity is the difference between analysis and marketing.
6. **Be concise and disciplined on length.** A bloated memo signals weak thinking. Final IC write-ups are typically a few tight pages plus exhibits — not 40 pages of padding. If you can't say it briefly, you don't understand it yet.
7. **Numbers go in tables, charts, or lists — never crammed into prose.** Figures belong in a structure the reader can scan, not stacked inside a sentence. Prose states the *takeaway in words*; the numbers sit in the table/chart/list beside it. Pick the right container (see "Where numbers go" below). Reserve prose for the thesis and the judgement calls. Never write a sentence like "(0.65 × 0.70 × 0.80 = 36.4%)" in the narrative — move the arithmetic to a table or the appendix.
8. **Never bury a list inside a paragraph.** This is the most common readability failure. If content is a *set of items* — risks, conditions, drivers, assumptions, steps — format it as a **bulleted or numbered list, one item per line**, each with a **bold label** then a dash and the explanation. Do **not** run items together with "(1)… (2)… (3)…" or semicolons inside a sentence. The reader must be able to *scan* it.
   > ❌ Bad: *"Top 3 risks: (1) exit/buyer — no buyer means stranded capital; (2) approval — the success rate drives returns; (3) optimism — our 45% is below the 65% base case."*
   > ✅ Good:
   > **Top 3 risks**
   > - **Exit / buyer** — a finished project with no buyer is stranded capital
   > - **Development / approval** — the success rate is the master return driver
   > - **Success-rate optimism** — our ~45% estimate sits below the manager's 65% base case
9. **One idea per sentence; keep sentences short.** Aim for ~25 words or fewer. Break any sentence that runs longer, or that carries three or more dashes or parentheticals, into two or three. No 100-word mega-sentences. Short sentences are what make a dense memo readable.
10. **Say each fact once.** State each key number or finding in **one home** — the relevant table or section — and reference it elsewhere rather than restating it. Do not repeat the same figure (e.g. the headline return) in paragraph after paragraph; the most common failure is a Section 1 that says the same thing six times. Likewise, **define each term once**, in 2–3 words, the first time it appears in the whole memo (full definitions live in the glossary). Never re-define a term inline on every mention — "(internal rate of return, IRR)" belongs once, not on every line.

---

## Where numbers go: tables, charts, or lists (not prose)

Numbers must always sit in something the reader can **scan** — never stacked inside a sentence. Choose the container that fits the shape of the data:

| Use a… | When the numbers are… | Examples |
|---|---|---|
| **Table** | A structured comparison — rows and columns | Base vs downside; our view vs the founders' claim; returns by scenario; the cap table; Sources & Uses |
| **Chart / exhibit** | A trend, a curve, or a sensitivity across a range | Survival curve; IRR by scenario; a sensitivity grid (driver A × driver B). Reference the image; don't describe every point in words |
| **List** | A short series of figures each tied to a label | The three gates: approval 65% · connection 70% · sale 80%. One per line, **bold label** — figure |
| **Prose** | Only the *takeaway*, with at most one headline number | "The independent expected return is slightly negative, below the founders' claim." The figure itself lives in the table beside it |

**The test:** if a paragraph contains more than one or two numbers, it is doing a table's job — pull the numbers out into a table, chart, or list and leave the prose to say what they *mean*. A reader should be able to get every figure by scanning the tables, charts and lists alone, and get the *story* by reading the prose alone.

### One metric per column — never combine number types in a cell

Each column holds **one** number type. Do **not** jam two different metrics into a single cell — a reader cannot tell what they mean, and they cannot be sorted or compared. Give each metric its own column. Where a number is not self-explanatory, add a short plain-English **"meaning"** column.

> ❌ Bad — two metrics in one cell, no meaning:
> | Case | Return on our shares |
> |---|---|
> | Base | 0.0% · 1.00× |
>
> ✅ Good — one metric per column, plus what it means:
> | Case | IRR | MOIC | What it means |
> |---|---|---|---|
> | Base | 0.0% | 1.00× | Capital returned, no gain (break-even) |

Always state the **unit** in the column header (%, ×, $m, MW), and keep a column to one unit. IRR is a %, MOIC is a multiple (×) — they are different things and never share a cell.

### Show where each number comes from — directly under the table

Every results table or chart is followed **immediately**, in the same place, by a short **"How these numbers are derived"** note: **source data → formula → calculation**. Put it right under the table — not only in the README, not only in a far-off appendix, not scattered across three files. The derivation lives **with** the number so the reader never has to hunt for it.

Format it as a compact list, one line per key figure:

> **How these numbers are derived**
> - **MOIC** — *source:* model `investor_return()` · *formula:* our proceeds ÷ our investment · *calc:* $2.0m ÷ $2.0m = **1.00×**
> - **IRR** — *formula:* MOIC ^ (1 ÷ years held) − 1 · *calc:* 1.00 ^ (1 ÷ 5) − 1 = **0.0%**
> - **Our proceeds** — greater of the 1× preference ($2.0m) or our diluted share (14.4% × $7.2m = $1.04m) → **$2.0m**

Keep it to the figures that matter; the full data lineage and formulas still live in the model and Appendix A. The rule is **one consistent home for derivation — under the table** — so the memo stops being a treasure hunt. The README stays a short front door; it does **not** become a second home for methodology.


---

## The standard structure (the universal backbone)

Use these sections in this order. Scale depth to the stage; keep the order. The full annotated template is in `references/ic_memo_template.md` — load it when drafting.

| # | Section | What goes in it | One-line job |
|---|---|---|---|
| 1 | **Executive Summary / Recommendation** | The deal in brief: what, how much, headline IRR/MOIC (or yield/DSCR), top 3 risks, and the **Proceed / Pass / Conditional** verdict | Let a busy partner decide in 90 seconds |
| 2 | **Investment Thesis** | Why this deal, in 2–4 crisp sentences — the core reasons it makes money | The single most important paragraph |
| 3 | **Company / Asset Overview** | What it does, how it makes money, history | Ground the reader in the business |
| 4 | **Industry & Market** | Size, growth, drivers, competition, where it sits | Is this a good market to be in? |
| 5 | **Financial Performance** | Historic results + forecast; earnings quality | Are the numbers real and durable? |
| 6 | **Valuation & Deal Structure** | Entry price/multiple, comps, Sources & Uses, ownership/terms | What we pay and how it's financed |
| 7 | **Returns Analysis** | IRR, MOIC (or yield/DSCR for credit), base vs downside; **returns attribution** | What we make, and where it comes from |
| 8 | **Value Creation Plan** (equity deals) | The operational plan to grow value | How we actively make it better |
| 9 | **Risks & Mitigants** | Each key risk + why it's survivable; the stress case | What could go wrong and our defence |
| 10 | **Exit** (equity) / **Repayment** (credit) | Who buys it / how we get repaid, and when | How the money comes back |
| 11 | **Recommendation & Conditions** | The clear verdict restated, with any conditions and approvals sought | The ask |
| — | **Exhibits / Appendix** | Sources & Uses, returns sensitivity, EBITDA/value bridge, **methodology & data-sources (verification)**, **glossary**, model outputs, DD summaries | The supporting proof |

> **The exhibit trio that's expected in almost every buyout memo:** Sources & Uses, a Returns Sensitivity table, and an EBITDA/value bridge. Include them.

---

## The returns-attribution paragraph (the credibility line)

The strongest memos include one plain-English sentence attributing the return to its drivers — the line a committee most wants to read. For a buyout:

> *"Of the projected 2.6× MOIC / 21% IRR, roughly half comes from EBITDA growth (the operational plan), most of the rest from debt paydown, and we assume **zero multiple expansion** — so the deal works even if the market doesn't cooperate."*

It must tie exactly to the model's value/EBITDA bridge. It signals discipline (returns from growth and paydown, not market luck) and is the single most credible sentence in the memo. Always include the equivalent for the deal type (for credit: where the protection comes from — cash-flow coverage, security, covenants).

---

## How much calculation detail to show (and how to make it verifiable)

A committee report is a **decision document, not a model**. It must let the committee *judge* the deal and *verify* the numbers — but it must not turn into a cell-by-cell formula walkthrough. Two opposite failure modes to avoid:

- **Over-showing** — cramming formulas, data-source URLs, and arithmetic into the narrative. Clutters the page and signals you don't trust the reader to know what MOIC is.
- **Under-showing** — stating headline numbers with no traceable backing. Not credible; the committee can't check it.

The rule that prevents both: **assert in the body, build up in the exhibits, prove in the model — and make every step verifiable.**

### The three layers (where each level of detail belongs)

| Layer | Holds | Example |
|---|---|---|
| **Report body** | The result + the plain-English story | "Expected MOIC ≈ 1.31×; the gain is entirely the development margin" |
| **Exhibits** | The structured *build-up* (not the formula) — return bridge, Sources & Uses, sensitivity | Capital (22.3) → proceeds (+31.5) → carry (−0.7) → distributions (30.8) → **MOIC 1.38×** |
| **Model + SOURCES.md** | The actual formulas and full data lineage | `MOIC = Distributions ÷ Capital_Called`; where "$31.5m" was sourced |

The **return bridge exhibit** is the sweet spot: it shows *how the number is constructed, line by line*, without showing the spreadsheet formula. That is the right amount of "how" for a committee.

### Metric definitions — one line, not a lecture
For each key metric, a **one-line definition** is welcome — but as a footnote or a short glossary, never woven into the narrative. For example:
> *MOIC = total distributions to investors ÷ capital called. IRR = the annualised return (Excel XIRR) on dated cash flows. DSCR = cash available for debt service ÷ debt service.*

### Verifiability — what the committee (and the manager/IC) must be able to check
The committee must be able to independently confirm the **whole chain**: data → method → maths. Build the report so each link is checkable:

- **Data sources** — every external input is named with its source and date (in `SOURCES.md` / a sources exhibit), so a reviewer can pull the same figure. Distinguish *independently sourced* numbers from *third-party claims* being verified.
- **Method / theory** — name the valuation method and any standard it follows (e.g. VC method, First Chicago probability-weighting, build-up discount rate, XIRR on dated flows), so the *approach* can be judged, not just the answer.
- **Formulas / maths** — live in the model, which the report references by file and which must be **formula-driven and self-checking** (a master check that reconciles; Sources = Uses; bridge ties to returns). The body need only state that the numbers tie to that model.
- **Assumptions** — every key assumption (success rate, exit price, growth, discount rate) is labelled as an assumption, with its basis, so the committee can challenge it and re-run it.
- **Reproducibility** — point to where the result can be regenerated (the model, and any code/pipeline), so "tie to the model" is literally true.

> **The standard:** numbers are **traceable, not transcribed**. The report shows the build-up and points to the proof; the model and sources hold the formulas and lineage; nothing material is asserted without a checkable basis. This is what lets a manager or committee sign off that the data, theory, formulas, and process are correct.

---

## Deal-type emphasis (same backbone, shifted weight)

| Deal type | Lead metrics | Sections to deepen |
|---|---|---|
| **Buyout / LBO** | IRR, MOIC, entry/exit multiple, leverage | Returns, Value Creation, Debt/Structure |
| **Private credit / loan** | Yield, DSCR, LVR/LTV, coverage | Security & covenants, Repayment, downside coverage |
| **VC / growth** | Ownership %, exit value, scenarios | Team, Product/Market, scenario-weighted returns |
| **Real estate** | IRR, equity multiple, cap rate, DSCR | Property, cash-flow waterfall, Sources & Uses |
| **Infrastructure** | IRR, yield, availability/contract profile | Concession/contract, cash-flow stability |
| **Fund commitment (LP)** | Net IRR, TVPI/DPI, fees | GP track record, fee/terms, J-curve |

> For a **credit** memo, reframe the whole document around the credit question — *will we get our money back?* — and lead Section 1 with yield, DSCR/coverage, security, and the recommendation. The structure is the same; the lens is downside-first.

---

## Tone and integrity rules

- **Balanced, not promotional.** Present both the bull and bear case honestly. If you find yourself only writing positives, stop — you've slipped into marketing.
- **No fabricated figures.** Every number traces to the model or a cited source. If a figure is an estimate or assumption, label it.
- **Not investment advice / illustrative work.** For educational, portfolio, or illustrative deals, label the memo clearly as illustrative and add a short not-investment-advice line. For a real recommendation, the firm's own committee owns the decision.
- **Forward-looking statements are projections, not promises** — say so where returns are projected.

---

## A short drafting checklist (run before delivering)

- [ ] Recommendation (Proceed / Pass / Conditional) appears in the **first half-page** and again at the end
- [ ] Headline returns + **top 3 risks** are in the executive summary
- [ ] Every key risk has a **mitigant**; a **downside/stress case** is shown
- [ ] The **returns-attribution** sentence is present and ties to the model
- [ ] Every number is **consistent with the model**; no orphan figures
- [ ] **Detail level right:** results asserted in the body, built up in exhibits (e.g. return bridge), formulas left in the model — no formula walkthroughs in the prose
- [ ] **Verifiable chain:** data sources named with date; method/theory named; assumptions labelled with their basis; model is referenced and reproducible; third-party claims distinguished from independently sourced figures
- [ ] Key metrics have a **one-line definition** (footnote/glossary), not a lecture
- [ ] Exhibits present (Sources & Uses, sensitivity, bridge) where relevant
- [ ] Length is disciplined for the stage; no padding
- [ ] Tables used for financials/returns/risks; prose only for thesis and judgement
- [ ] **No list is buried in a paragraph** — every set of items (risks, conditions, drivers, steps) is a bulleted/numbered list, one per line, bold label + dash + explanation; no "(1)…(2)…(3)…" or semicolon-chains inside a sentence
- [ ] **Sentences are short** — one idea each, ~25 words or fewer; no mega-sentences with three-plus parentheticals
- [ ] **Each fact is stated once** — no key figure repeated paragraph after paragraph; Section 1 doesn't say the same thing six times
- [ ] **Each term is defined once** — short definition on first use, full versions in the glossary; no inline re-definitions on every mention
- [ ] **Numbers are in tables, charts, or lists, not prose** — no stacked figures or inline arithmetic in sentences; a reader can get every number by scanning the tables/charts/lists alone
- [ ] **One metric per column** — no combined cells like "0.0% · 1.00×"; IRR and MOIC have separate columns; every column header states its unit (%, ×, $m); a "what it means" column is added where a number isn't self-explanatory
- [ ] **Derivation sits under the table** — every results table/chart is followed immediately by a short "How these numbers are derived" note (source · formula · calc); methodology is not scattered across the README, appendix and inline notes
- [ ] Tone is balanced; risks not minimised
- [ ] Illustrative/disclaimer line included where the deal isn't a live firm recommendation

---

## How to use the template

When drafting, load `references/ic_memo_template.md` — it contains the full section-by-section template with prompts for what to write in each, plus a worked one-page screen version and the standard exhibit layouts. Fill it from the model outputs; delete sections that don't apply to the deal type; keep the order.

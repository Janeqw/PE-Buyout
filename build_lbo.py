"""Build ASX_TakePrivate_LBO_v1.0.xlsx — formula-driven illustrative LBO model.
Follows the financial-modelling + private-equity-lbo-model house rules:
inputs/calcs/outputs separation, one timeline, CHOOSE scenario switch,
corkscrew debt tranches with a MIN() cash sweep, opening-balance interest
(no circularity), checks framework with a master check, full colour code.
Mirrors the verified shadow model exactly."""

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, NamedStyle
from openpyxl.workbook.properties import CalcProperties
from openpyxl.utils import get_column_letter
from openpyxl.comments import Comment
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "model", "ASX_TakePrivate_LBO_v1.0.xlsx")

# ---- palette ----
BLUE   = "0000FF"   # inputs
BLACK  = "000000"   # calcs
GREEN  = "008000"   # cross-sheet links
RED    = "C00000"
WHITE  = "FFFFFF"
NAVY   = "1F3864"   # header band
GREYHD = "D9D9D9"   # section/header fill
INFILL = "FFF2CC"   # input fill (light amber)
PLACE  = "FFE699"   # placeholder (stronger amber)
LIVE   = "E2EFDA"   # live-case / output fill
CHKG   = "C6EFCE"   # check ok bg
CHKR   = "FFC7CE"   # check err bg
GREYLT = "F2F2F2"

FN = "Arial"
thin = Side(style="thin", color="BFBFBF")
med  = Side(style="medium", color="808080")
B_all  = Border(left=thin, right=thin, top=thin, bottom=thin)
B_btm  = Border(bottom=med)
B_top  = Border(top=med)

# number formats
F_M   = '#,##0.0;(#,##0.0);"–"'        # $m, 1dp
F_M0  = '#,##0;(#,##0);"–"'
F_PX  = '0.0%'
F_PX2 = '0.00%'
F_X   = '0.00"x"'
F_X1  = '0.0"x"'
F_PR  = '$0.00'                         # per-share price
F_NUM = '#,##0.0'
F_INT = '0'

wb = Workbook()
wb.calculation = CalcProperties(calcId=0, fullCalcOnLoad=True)

REF = {}   # semantic name -> "'Sheet'!$C$R"
def xref(sheet, addr):           # build absolute cross-sheet ref
    return f"'{sheet}'!{addr}"

COLT = {0:'D',1:'E',2:'F',3:'G',4:'H',5:'I'}   # Year 0..5 time columns

def C(ws, addr, val=None, *, font=BLACK, bold=False, italic=False, size=9,
      fill=None, fmt=None, align=None, border=None, wrap=False, comment=None):
    cell = ws[addr]
    if val is not None:
        cell.value = val
    cell.font = Font(name=FN, size=size, bold=bold, italic=italic, color=font)
    if fill:
        cell.fill = PatternFill("solid", fgColor=fill)
    if fmt:
        cell.number_format = fmt
    al = {}
    if align: al['horizontal'] = align
    if wrap: al['wrap_text'] = True
    al['vertical'] = 'center'
    cell.alignment = Alignment(**al)
    if border:
        cell.border = border
    if comment:
        cm = Comment(comment, "Model"); cm.width=260; cm.height=120
        cell.comment = cm
    return cell

def title(ws, addr, text, span=9):
    c = C(ws, addr, text, font=WHITE, bold=True, size=13, fill=NAVY)
    r = ws[addr].row; col = ws[addr].column
    for i in range(1, span):
        cc = ws.cell(row=r, column=col+i); cc.fill = PatternFill("solid", fgColor=NAVY)
    ws.row_dimensions[r].height = 20

def section(ws, addr, text, span=9):
    c = C(ws, addr, text, bold=True, size=10, fill=GREYHD)
    r = ws[addr].row; col = ws[addr].column
    for i in range(1, span):
        cc = ws.cell(row=r, column=col+i); cc.fill = PatternFill("solid", fgColor=GREYHD)

def yearhdr(ws, row, label_at='B', label='', y0label="Year 0\n(Entry)"):
    C(ws, f'{label_at}{row}', label, bold=True, size=9, fill=GREYHD)
    C(ws, f'C{row}', 'Unit', bold=True, italic=True, size=8, fill=GREYHD, align='center')
    labels = [y0label,"Year 1","Year 2","Year 3","Year 4","Year 5\n(Exit)"]
    for t in range(6):
        C(ws, f'{COLT[t]}{row}', labels[t], bold=True, size=9, fill=GREYHD,
          align='center', wrap=True)
    ws.row_dimensions[row].height = 28

def setcols(ws, widths):
    for col, w in widths.items():
        ws.column_dimensions[col].width = w

def freeze(ws, cell):
    ws.freeze_panes = cell

def navlink(ws, addr="A1"):
    C(ws, addr, "« Contents", font=GREEN, size=8, italic=True)
    ws[addr].hyperlink = "#Contents!A1"

# ============================================================= TARGET (data-driven)
# Read the selected target's REAL figures from the pipeline output; fall back to SmartGroup.
import csv as _csv
DEBT = dict(senior_x=3.5, mezz_x=1.0, senior_margin=0.04, mezz_rate=0.12, amort_pct=0.01,
            sweep_pct=0.75, min_cash=15.0, revolver=30.0, txn_fee=0.02, fin_fee=0.025,
            premium=0.30, hurdle=0.20, lev_cov=6.0, dscr_cov=1.0)
_BASE = os.path.dirname(os.path.abspath(__file__))
def _num(x):
    try: return float(x)
    except (TypeError, ValueError): return None
def _read_dt():
    p = os.path.join(_BASE, "data", "processed", "debt_terms.csv")
    if os.path.exists(p):
        for r in _csv.DictReader(open(p, encoding="utf-8")):
            if r.get("item") == "base_rate": return _num(r["value"]) or 0.0431
    return 0.0431
def load_target():
    rate = _read_dt()
    tfp = os.path.join(_BASE, "data", "processed", "target_financials.csv")
    if not os.path.exists(tfp):                      # fallback: SmartGroup (real figures)
        t = dict(name="SmartGroup Corporation", code="SIQ",
                 industry="Salary packaging & novated leasing", share_price=12.70, shares=131.64,
                 existing_nd=47.8, entry_ebitda=126.5, rev_y0=329.3, sector_mult=8.5,
                 current_ev_ebitda=13.6, wk_high=12.80, wk_low=7.22, capex_pct=0.041,
                 da_pct=0.026, nwc_pct=0.020, tax_rate=0.30, base_rate=rate, src="SmartGroup FY2025 (fallback)")
    else:
        d = {r["field"]: r["value"] for r in _csv.DictReader(open(tfp, encoding="utf-8"))}
        rev = _num(d.get("totalRevenue")) or 0.0; eb = _num(d.get("ebitda")) or 0.0
        cur = _num(d.get("enterpriseToEbitda")) or 0.0; capex = _num(d.get("capex_est"))
        peer = None
        csp = os.path.join(_BASE, "data", "processed", "company_scores.csv")
        if os.path.exists(csp):
            for r in _csv.DictReader(open(csp, encoding="utf-8")):
                if r.get("code") == d.get("code"): peer = _num(r.get("peer_ev_ebitda")); break
        nm = (d.get("asx_name") or d.get("longName") or d.get("code") or "Target").title()
        t = dict(name=nm, code=d.get("code") or "?", industry=d.get("industry") or d.get("gics_group") or "",
                 share_price=_num(d.get("currentPrice")), shares=(_num(d.get("sharesOutstanding")) or 0)/1e6,
                 existing_nd=(_num(d.get("net_debt")) or 0)/1e6, entry_ebitda=eb/1e6, rev_y0=rev/1e6,
                 sector_mult=(peer or cur or 10.0), current_ev_ebitda=(cur or 10.0),
                 wk_high=_num(d.get("fiftyTwoWeekHigh")), wk_low=_num(d.get("fiftyTwoWeekLow")),
                 capex_pct=round(abs(capex)/rev, 3) if (capex and rev) else 0.04,
                 da_pct=0.03, nwc_pct=0.03, tax_rate=0.30, base_rate=rate,
                 src=f"{d.get('code')} — yfinance/ASX (pipeline)")
    # base case = exit at the ENTRY multiple (premium-inclusive) -> zero multiple expansion (LBO standard).
    # downside/stress apply compression; upside a modest re-rating.
    em = (t["share_price"]*(1+DEBT["premium"])*t["shares"] + t["existing_nd"]) / t["entry_ebitda"]
    t["entry_mult_base"] = em
    t["exit_base"]=round(em,1); t["exit_up"]=round(em*1.10,1)
    t["exit_down"]=round(em*0.80,1); t["exit_stress"]=round(em*0.65,1)
    return t
def compute_outputs(t, d):
    sp,sh,prem,nd0 = t["share_price"],t["shares"],d["premium"],t["existing_nd"]
    eb0,rev0 = t["entry_ebitda"],t["rev_y0"]; emarg = eb0/rev0
    sen0=d["senior_x"]*eb0; mez0=d["mezz_x"]*eb0; newdebt=sen0+mez0
    mincash=d["min_cash"]; txnp,finp=d["txn_fee"],d["fin_fee"]
    senr=t["base_rate"]+d["senior_margin"]; mezr=d["mezz_rate"]; g,xm=0.06,t["exit_base"]
    def sponsor_eq(p):
        oe=sp*(1+p)*sh; return oe+nd0+txnp*(oe+nd0)+finp*newdebt+mincash-newdebt
    rev=[rev0]; eb=[eb0]
    for k in range(1,6): r=rev0*(1+g)**k; rev.append(r); eb.append(r*emarg)
    so,mo,co=sen0,mez0,mincash
    for k in range(1,6):
        i=senr*so+mezr*mo; ebit=eb[k]-rev[k]*t["da_pct"]; tax=max(0,t["tax_rate"]*(ebit-i))
        cf=eb[k]-tax-rev[k]*t["capex_pct"]-t["nwc_pct"]*(rev[k]-rev[k-1]); cfp=cf-i
        mand=min(d["amort_pct"]*sen0,so); sw=d["sweep_pct"]*max(cfp-mand,0)
        ss=min(sw,so-mand); ms2=min(sw-ss,mo); so=so-mand-ss; mo=mo-ms2; co=co+(cfp-mand-ss-ms2)
    exnd=so+mo-co; exeq=eb[5]*xm-exnd; speq=sponsor_eq(prem)
    moic=exeq/speq; irr=moic**(1/5)-1
    tgt_sp=exeq/((1+d["hurdle"])**5); A=sh*sp*(1+txnp)
    const=nd0*(1+txnp)+finp*newdebt+mincash-newdebt; be=(tgt_sp-const)/A-1
    return dict(irr=irr, moic=moic, break_even=be, entry_mult=(sp*(1+prem)*sh+nd0)/eb0)
TGT = load_target()
RES = compute_outputs(TGT, DEBT)
_p = DEBT["premium"]
VERDICT = ("Conditional Proceed" if RES["break_even"] >= _p
           else "Conditional — disciplined entry only" if RES["break_even"] > 0
           else "Pass at the prevailing price")

# ============================================================= COVER
cv = wb.active; cv.title = "Cover"
cv.sheet_view.showGridLines = False
setcols(cv, {'A':2,'B':30,'C':20,'D':20,'E':18,'F':18,'G':16,'H':16,'I':16,'J':2})
title(cv, 'B2', f"{TGT['name']} (ASX: {TGT['code']}) — Illustrative Take-Private LBO", span=8)
C(cv,'B3',f"Illustrative LBO built on {TGT['code']}'s real public financials · {TGT['industry']}", italic=True, size=10)
C(cv,'B5',"Version", bold=True); C(cv,'C5',"v1.0")
C(cv,'B6',"Currency / units", bold=True); C(cv,'C6',"AUD, A$ millions (per-share in A$)")
C(cv,'B7',"Horizon", bold=True); C(cv,'C7',"5-year hold; annual periods; Year 0 = entry")
C(cv,'B8',"Author", bold=True); C(cv,'C8',"Portfolio build (financial-modelling + lbo-model skills)")
C(cv,'B9',"Active scenario", bold=True)
REF['active_name'] = xref('Cover','$C$9')

section(cv,'B11',"Decision brief", span=8)
brief = [
 ("Decision",f"Could a sponsor take {TGT['name']} (ASX: {TGT['code']}) private via an LBO at its current price, at what premium, and what equity return results?"),
 ("Credit core","How much debt can this business service through a cycle? Leverage is sized with credit discipline and stressed in a downside / stress case."),
 ("Price core","A take-private must pay shareholders a premium over market. That premium is a cost; entry price (and any undervaluation) drives returns as much as the debt does."),
 ("Headline outputs","Sponsor IRR & MOIC; sustainable leverage & covenant headroom; the maximum (break-even) premium the sponsor can offer and still hit its return hurdle."),
 ("Out of scope","Private DD detail (normalised EBITDA, synergies), full balancing balance sheet, tax-structuring nuance, management rollover. See TO COMPLETE list."),
]
r=12
for k,v in brief:
    C(cv,f'B{r}',k,bold=True,size=9,align='left')
    C(cv,f'C{r}',v,size=9,wrap=True,align='left')
    cv.merge_cells(f'C{r}:I{r}'); cv.row_dimensions[r].height=30; r+=1

section(cv,'B18',"Headline results — active scenario", span=8)
C(cv,'B19',"Sponsor IRR (5-yr)",bold=True); REF['cover_irr']='$C$19'
C(cv,'B20',"MOIC",bold=True)
C(cv,'B21',"Entry EV / EBITDA",bold=True)
C(cv,'B22',"Offer premium to market",bold=True)
C(cv,'B23',"Break-even premium (IRR = hurdle)",bold=True)
C(cv,'B24',"Entry leverage (Net debt / EBITDA)",bold=True)
C(cv,'B25',"Min. DSCR over hold",bold=True)
# filled after other sheets exist (placeholders now, patched at end)

section(cv,'B27',"Master check", span=8)
C(cv,'B28',"MODEL STATUS",bold=True,size=11)
REF['cover_master']='$C$28'

section(cv,'B30',"TO COMPLETE (handover)", span=8)
todo = [
 "Replace illustrative placeholder inputs (blue, amber-filled) with audited figures from the target's public filings — see Inputs tab source column.",
 "Add a full balancing balance sheet & cash flow statement if a 3-statement view is required (this build is a focused FCF/returns LBO).",
 "Debt: senior term loan + mezzanine + revolver scaffolded — add 2nd-lien / PIK tranches and a leverage-based pricing grid if needed.",
 "Cash sweep is single-tier at 75% — refine sweep %, excess-cash-flow definition and covenant step-downs.",
 "Tax: single 30% rate with loss floor — add NOL carry-forward, thin-cap / interest-deductibility limits.",
 "Management rollover & option-pool dilution: not modelled — add if relevant.",
 "Two-way leverage sensitivities: populate via Excel Data Table where flagged on the Sensitivity tab.",
]
r=31
for t in todo:
    C(cv,f'B{r}',"•",align='center',size=9); C(cv,f'C{r}',t,size=9,wrap=True,align='left')
    cv.merge_cells(f'C{r}:I{r}'); cv.row_dimensions[r].height=26; r+=1

section(cv,f'B{r+1}',"Disclaimer", span=8); r+=2
C(cv,f'B{r}',(f"ILLUSTRATIVE — EDUCATIONAL ONLY. Built on {TGT['name']}'s real public financials (via yfinance) but with "
 "illustrative LBO assumptions (debt terms, scenarios, fees). A modelling demonstration, NOT a recommendation, forecast, or claim "
 f"about any actual or contemplated transaction, and NOT investment advice. {TGT['code']} is independent and not in any announced deal."),
 italic=True,size=8,wrap=True,align='left',font=RED)
cv.merge_cells(f'B{r}:I{r}'); cv.row_dimensions[r].height=44
freeze(cv,'A2')

# ============================================================= CONTENTS
ct = wb.create_sheet("Contents"); ct.sheet_view.showGridLines=False
setcols(ct,{'A':2,'B':6,'C':34,'D':70})
title(ct,'B2',"Contents",span=3)
tabs = [("1","Cover","Decision brief, headline results, master check, disclaimer"),
 ("2","Contents","This page"),
 ("3","Change Log","Version history"),
 ("4","Inputs","All assumptions, once, with source / date / unit"),
 ("5","Timeline","Year 0 (entry) → Year 5 (exit); period flags & counters"),
 ("6","Scenarios","Base / Upside / Downside / Stress + CHOOSE switch + live row"),
 ("7","Entry","Offer price = share price × (1+premium) → Sources & Uses → entry multiple"),
 ("8","Operating_Model","Revenue → EBITDA → EBIT → capex / working capital (FCF build)"),
 ("9","Debt_Schedule","Senior + mezzanine corkscrews, opening-balance interest, cash sweep"),
 ("10","Credit_Metrics","Leverage, interest cover, DSCR, covenant headroom — the credit core"),
 ("11","Returns","Exit, sponsor IRR & MOIC, value-creation bridge"),
 ("12","Sensitivity","IRR vs premium (headline), premium × exit multiple, break-even premium"),
 ("13","Checks","Integrity checks + master check"),
 ("14","Dashboard","One-page IC summary"),
 ("15","Sources","Source list, glossary, definitions")]
r=4; C(ct,'B3',"#",bold=True,fill=GREYHD);C(ct,'C3',"Tab",bold=True,fill=GREYHD);C(ct,'D3',"Purpose",bold=True,fill=GREYHD)
for n,t,d in tabs:
    C(ct,f'B{r}',n,align='center'); cell=C(ct,f'C{r}',t,font=GREEN); cell.hyperlink=f"#'{t}'!A1"
    C(ct,f'D{r}',d,size=9,align='left'); r+=1
freeze(ct,'A2')

# ============================================================= CHANGE LOG
cl = wb.create_sheet("Change Log"); cl.sheet_view.showGridLines=False
setcols(cl,{'A':2,'B':12,'C':10,'D':22,'E':60})
title(cl,'B2',"Change Log",span=4); navlink(cl)
for col,h in zip("BCDE",["Version","Date","Author","Note"]):
    C(cl,f'{col}3',h,bold=True,fill=GREYHD)
C(cl,'B4',"v1.0"); C(cl,'C4',"2026"); C(cl,'D4',"Portfolio build")
C(cl,'E4',"Initial skeleton: all tabs, test→illustrative inputs, scenario switch, debt sweep, returns, sensitivities, checks.",size=9,align='left')
freeze(cl,'A2')

# ============================================================= INPUTS
ip = wb.create_sheet("Inputs"); ip.sheet_view.showGridLines=False
setcols(ip,{'A':2,'B':34,'C':10,'D':14,'E':10,'F':52})
title(ip,'B2',"Inputs — all assumptions entered once",span=5); navlink(ip)
C(ip,'B3',("All blue, amber-filled cells are inputs (the only cells to edit). Values are ILLUSTRATIVE placeholders "
 "representative of a mid-cap ASX vet-services target — replace with audited public figures."),italic=True,size=8,wrap=True,align='left')
ip.merge_cells('B3:F3'); ip.row_dimensions[3].height=26
for col,h in zip("BCDEF",["Assumption","Unit","Value","","Source / basis (illustrative)"]):
    C(ip,f'{col}4',h,bold=True,fill=GREYHD)

def inp(row, name, unit, value, fmt, source, key, place=False):
    C(ip,f'B{row}',name,size=9,align='left')
    C(ip,f'C{row}',unit,size=8,italic=True,align='center')
    C(ip,f'D{row}',value,font=BLUE,bold=True,fill=(PLACE if place else INFILL),fmt=fmt,align='center',border=B_all)
    C(ip,f'F{row}',source,size=8,italic=True,align='left',wrap=True)
    REF[key]=xref('Inputs',f'$D${row}')
    return row+1

r=5
section(ip,'B5',"A. Market & target (entry snapshot)",span=5); r=6
_SRC=f"{TGT['code']} · yfinance/ASX (pipeline)"
r=inp(r,"Current share price","A$",round(TGT['share_price'],2),F_PR,_SRC,"share_price")
r=inp(r,"Shares outstanding","m",round(TGT['shares'],2),F_M0,_SRC,"shares")
r=inp(r,"Existing net debt","A$m",round(TGT['existing_nd'],1),F_M,_SRC,"existing_nd")
r=inp(r,"Entry LTM EBITDA","A$m",round(TGT['entry_ebitda'],1),F_M,_SRC,"entry_ebitda")
r=inp(r,"Entry LTM revenue","A$m",round(TGT['rev_y0'],1),F_M,_SRC,"rev_y0")
r=inp(r,"Sector median EV/EBITDA","x",round(TGT['sector_mult'],1),F_X1,"Peer median (screen pool)","sector_mult")
r=inp(r,"52-week high (share price)","A$",round(TGT['wk_high'],2),F_PR,_SRC,"wk_high")
r=inp(r,"52-week low (share price)","A$",round(TGT['wk_low'],2),F_PR,_SRC,"wk_low")
sec1_end=r
r+=1
section(ip,f'B{r}',"B. The premium (price core)",span=5); r+=1
r=inp(r,"Offer premium to market","%",0.30,F_PX,"Assumed control premium (typ. 20–40%)","premium")
r+=1
section(ip,f'B{r}',"C. Operating drivers (Year-0 anchors)",span=5); r+=1
r=inp(r,"Capex (% of revenue)","%",TGT['capex_pct'],F_PX,f"{TGT['code']} FCF-derived (pipeline)","capex_pct")
r=inp(r,"Depreciation & amort (% rev)","%",TGT['da_pct'],F_PX,"Illustrative (asset-light)","da_pct")
r=inp(r,"Net working capital (% rev)","%",TGT['nwc_pct'],F_PX,"Illustrative","nwc_pct")
r=inp(r,"Corporate tax rate","%",0.30,F_PX,"Australian company tax","tax_rate")
r+=1
section(ip,f'B{r}',"D. Debt structure & pricing",span=5); r+=1
r=inp(r,"Senior leverage (× EBITDA)","x",3.50,F_X1,"TLB sizing (recurring revenue)","senior_x")
r=inp(r,"Mezzanine leverage (× EBITDA)","x",1.00,F_X1,"Mezz sizing (illustrative)","mezz_x")
r=inp(r,"Base rate (BBSW proxy)","%",round(TGT['base_rate'],4),F_PX,"RBA F1.1 cash rate (pipeline)","base_rate")
r=inp(r,"Senior margin (over base)","%",0.040,F_PX,"First-lien TLB +300–450bps (public)","senior_margin")
r=inp(r,"Mezzanine rate (all-in)","%",0.120,F_PX,"Mezzanine ~11–14% (public)","mezz_rate")
r=inp(r,"Senior mandatory amort (% orig/yr)","%",0.010,F_PX,"Institutional TLB ~1%","amort_pct")
r=inp(r,"Cash sweep (% of surplus)","%",0.75,F_PX,"Excess-cash-flow sweep (illustrative)","sweep_pct")
r=inp(r,"Minimum cash retained","A$m",15.0,F_M,"Operating liquidity buffer","min_cash")
r=inp(r,"Revolver limit","A$m",30.0,F_M,"Undrawn at close (liquidity backstop)","revolver_limit")
r+=1
section(ip,f'B{r}',"E. Fees",span=5); r+=1
r=inp(r,"Transaction fees (% entry EV)","%",0.020,F_PX,"Advisory + legal (illustrative)","txn_fee_pct")
r=inp(r,"Financing fees (% new debt)","%",0.025,F_PX,"Arrangement / OID (illustrative)","fin_fee_pct")
r+=1
section(ip,f'B{r}',"F. Returns & covenants",span=5); r+=1
r=inp(r,"Target return hurdle (IRR)","%",0.20,F_PX,"Sponsor equity hurdle","hurdle")
r=inp(r,"Leverage covenant (Net debt/EBITDA)","x",6.00,F_X1,"Maintenance covenant (illustrative)","lev_cov")
r=inp(r,"DSCR covenant (min)","x",1.00,F_X1,"Min debt-service coverage (illustrative)","dscr_cov")
# derived: entry EBITDA margin
r+=1
C(ip,f'B{r}',"Entry EBITDA margin (derived)",size=9,align='left',italic=True)
C(ip,f'C{r}',"%",size=8,italic=True,align='center')
C(ip,f'D{r}',f"={REF['entry_ebitda']}/{REF['rev_y0']}",fmt=F_PX,align='center')
REF['entry_margin']=xref('Inputs',f'$D${r}')
freeze(ip,'A4')

# ============================================================= TIMELINE
tl = wb.create_sheet("Timeline"); tl.sheet_view.showGridLines=False
setcols(tl,{'A':2,'B':26,'C':8,'D':12,'E':12,'F':12,'G':12,'H':12,'I':12})
title(tl,'B2',"Timeline — built once; every sheet links here",span=8); navlink(tl)
yearhdr(tl,4,label='Period')
C(tl,'B5',"Period number",align='left')
for t in range(6): C(tl,f'{COLT[t]}5',t,fmt=F_INT,align='center')
C(tl,'B6',"Period label",align='left')
for t in range(6): C(tl,f'{COLT[t]}6',("Entry" if t==0 else f"Year {t}"),align='center',size=8)
C(tl,'B7',"Operating-year flag (1/0)",align='left')
for t in range(6): C(tl,f'{COLT[t]}7',(0 if t==0 else 1),fmt=F_INT,align='center')
C(tl,'B8',"Entry flag (1/0)",align='left')
for t in range(6): C(tl,f'{COLT[t]}8',(1 if t==0 else 0),fmt=F_INT,align='center')
C(tl,'B9',"Exit flag (1/0)",align='left')
for t in range(6): C(tl,f'{COLT[t]}9',(1 if t==5 else 0),fmt=F_INT,align='center')
C(tl,'B10',"Operating-period counter",align='left')
C(tl,'D10',0,fmt=F_INT,align='center')
for t in range(1,6): C(tl,f'{COLT[t]}10',f"={COLT[t-1]}10+{COLT[t]}7",fmt=F_INT,align='center')
for t in range(6):
    REF[f'opflag_{t}']=xref('Timeline',f'${COLT[t]}$7')
    REF[f'counter_{t}']=xref('Timeline',f'${COLT[t]}$10')
    REF[f'exitflag_{t}']=xref('Timeline',f'${COLT[t]}$9')
freeze(tl,'D5')

# ============================================================= SCENARIOS
sc = wb.create_sheet("Scenarios"); sc.sheet_view.showGridLines=False
setcols(sc,{'A':2,'B':30,'C':9,'D':12,'E':12,'F':12,'G':12,'H':12,'I':12})
title(sc,'B2',"Scenarios — switch & live-case row (CHOOSE)",span=8); navlink(sc)
C(sc,'B4',"Scenario switch (1=Base 2=Upside 3=Downside 4=Stress)",bold=True,align='left')
C(sc,'D4',1,font=BLUE,bold=True,fill=INFILL,fmt=F_INT,align='center',border=B_all)
REF['switch']=xref('Scenarios','$D$4')
wb.defined_names.add.__self__  # noop guard
section(sc,'B6',"Scenario assumption block",span=8)
C(sc,'B7',"Driver",bold=True,fill=GREYHD,align='left'); C(sc,'C7',"Unit",bold=True,fill=GREYHD,align='center')
for col,nm in zip("DEFG",["Base","Upside","Downside","Stress"]):
    C(sc,f'{col}7',nm,bold=True,fill=GREYHD,align='center')
C(sc,'H7',"Live case",bold=True,fill=LIVE,align='center')
rows = [
 ("Revenue growth p.a.","%",0.060,0.080,0.020,-0.020,F_PX,"g"),
 ("EBITDA margin step p.a. (additive)","%",0.0000,0.0020,-0.0030,-0.0060,F_PX2,"mstep"),
 ("Exit EV/EBITDA multiple","x",TGT['exit_base'],TGT['exit_up'],TGT['exit_down'],TGT['exit_stress'],F_X1,"exitmult"),
 ("Senior rate add-on (stress)","%",0.000,0.000,0.010,0.020,F_PX,"radd"),
]
r=8
for nm,unit,b,u,d,s,fmt,key in rows:
    C(sc,f'B{r}',nm,align='left',size=9); C(sc,f'C{r}',unit,italic=True,size=8,align='center')
    for col,v in zip("DEFG",[b,u,d,s]):
        C(sc,f'{col}{r}',v,font=BLUE,bold=True,fill=INFILL,fmt=fmt,align='center',border=B_all)
    C(sc,f'H{r}',f"=CHOOSE($D$4,D{r},E{r},F{r},G{r})",font=BLACK,bold=True,fill=LIVE,fmt=fmt,align='center',border=B_all)
    REF[f'live_{key}']=xref('Scenarios',f'$H${r}')
    r+=1
# derived live senior all-in rate
C(sc,f'B{r}',"Senior all-in rate (live) = base + margin + add-on",align='left',size=9,italic=True)
C(sc,f'C{r}',"%",italic=True,size=8,align='center')
C(sc,f'H{r}',f"={REF['base_rate']}+{REF['senior_margin']}+{REF['live_radd']}",bold=True,fill=LIVE,fmt=F_PX,align='center',border=B_all)
REF['live_senrate']=xref('Scenarios',f'$H${r}')
# active scenario name
r+=2
C(sc,f'B{r}',"Active scenario name",bold=True,align='left')
C(sc,f'D{r}',f'=CHOOSE($D$4,"Base","Upside","Downside","Stress")',bold=True,fill=LIVE,align='center')
REF['scen_name']=xref('Scenarios',f'$D${r}')
freeze(sc,'D5')

# ============================================================= ENTRY (S&U)
en = wb.create_sheet("Entry"); en.sheet_view.showGridLines=False
setcols(en,{'A':2,'B':34,'C':10,'D':14,'E':3,'F':34,'G':10,'H':14})
title(en,'B2',"Entry — offer, Sources & Uses, entry multiple",span=7); navlink(en)
section(en,'B4',"Offer & entry valuation (the price core)",span=3)
def line(ws,row,col_lbl,lbl,col_val,formula,fmt,key=None,green=False,bold=False,fill=None):
    C(ws,f'{col_lbl}{row}',lbl,align='left',size=9,bold=bold)
    c=C(ws,f'{col_val}{row}',formula,font=(GREEN if green else BLACK),bold=bold,fmt=fmt,align='right',fill=fill)
    if key: REF[key]=xref(ws.title,f'${col_val}${row}')
    return c
r=5
line(en,r,'B',"Current share price (A$)",'D',f"={REF['share_price']}",F_PR,green=True); r+=1
line(en,r,'B',"Offer premium",'D',f"={REF['premium']}",F_PX,'premium_e',green=True); r+=1
line(en,r,'B',"Offer price per share (A$)",'D',f"=D5*(1+D6)",F_PR,'offer_price',bold=True,fill=LIVE); r+=1
line(en,r,'B',"Shares outstanding (m)",'D',f"={REF['shares']}",F_M0,green=True); r+=1
line(en,r,'B',"Offer (purchase) equity value",'D',f"=D7*D8",F_M,'offer_equity',bold=True); r+=1
line(en,r,'B',"+ Existing net debt assumed",'D',f"={REF['existing_nd']}",F_M,green=True); r+=1
line(en,r,'B',"Entry enterprise value (EV)",'D',f"=D9+D10",F_M,'entry_ev',bold=True,fill=LIVE); r+=1
line(en,r,'B',"Entry LTM EBITDA",'D',f"={REF['entry_ebitda']}",F_M,green=True); r+=1
line(en,r,'B',"Entry EV / EBITDA multiple",'D',f"=D11/D12",F_X,'entry_mult',bold=True,fill=LIVE); r+=1
entry_mult_row=r-1

section(en,'F4',"Undervaluation context",span=3)
C(en,'F5',"Pre-bid market cap",align='left',size=9); C(en,'H5',f"={REF['share_price']}*{REF['shares']}",font=GREEN,fmt=F_M,align='right')
C(en,'F6',"Pre-bid EV (mkt cap + net debt)",align='left',size=9); C(en,'H6',f"=H5+{REF['existing_nd']}",fmt=F_M,align='right')
C(en,'F7',"Pre-bid EV / EBITDA",align='left',size=9,bold=True); C(en,'H7',f"=H6/{REF['entry_ebitda']}",fmt=F_X,align='right',bold=True,fill=LIVE)
C(en,'F8',"Sector median EV / EBITDA",align='left',size=9); C(en,'H8',f"={REF['sector_mult']}",font=GREEN,fmt=F_X,align='right')
C(en,'F9',"Entry multiple vs sector median",align='left',size=9,bold=True); C(en,'H9',f"=D{entry_mult_row}-H8",fmt=F_X,align='right',bold=True)
C(en,'F10',"(Discount)/premium vs sector (A$m)",align='left',size=9); C(en,'H10',f"=(H8-D{entry_mult_row})*{REF['entry_ebitda']}",fmt=F_M,align='right')
C(en,'F11',"Current price vs 52-wk high",align='left',size=9); C(en,'H11',f"={REF['share_price']}/{REF['wk_high']}-1",fmt=F_PX,align='right')
C(en,'F12',"Insight",align='left',size=8,italic=True);
_rel=("ABOVE" if TGT['current_ev_ebitda']>TGT['sector_mult'] else "below")
_cheap=(TGT['current_ev_ebitda']<=TGT['sector_mult'] and RES['break_even']>=DEBT['premium'])
C(en,'F13',f"{TGT['code']} trades ~{TGT['current_ev_ebitda']:.1f}x, {_rel} the ~{TGT['sector_mult']:.1f}x peer median. A {int(DEBT['premium']*100)}% premium implies a ~{RES['entry_mult']:.1f}x entry; break-even premium ~{RES['break_even']*100:.0f}%.",size=8,italic=True,wrap=True,align='left',font=(GREEN if _cheap else RED))
en.merge_cells('F13:H14'); en.row_dimensions[13].height=24

section(en,'B16',"Sources & Uses",span=7)
C(en,'B17',"USES",bold=True,fill=GREYHD,align='left'); C(en,'D17',"A$m",bold=True,fill=GREYHD,align='right')
C(en,'F17',"SOURCES",bold=True,fill=GREYHD,align='left'); C(en,'H17',"A$m",bold=True,fill=GREYHD,align='right')
# Uses
line(en,18,'B',"Purchase of equity (offer)",'D',f"=D9",F_M,green=False);
line(en,19,'B',"Refinance existing net debt",'D',f"=D10",F_M)
line(en,20,'B',"Transaction fees",'D',f"={REF['txn_fee_pct']}*D11",F_M,'txn_fees')
line(en,21,'B',"Financing fees (capitalised)",'D',f"={REF['fin_fee_pct']}*H21",F_M,'fin_fees')   # H21 = new debt total
line(en,22,'B',"Minimum cash to balance sheet",'D',f"={REF['min_cash']}",F_M,green=True)
C(en,'B23',"Total USES",bold=True,align='left'); C(en,'D23',"=SUM(D18:D22)",bold=True,fmt=F_M,align='right',fill=LIVE,border=B_top)
REF['uses']=xref('Entry','$D$23')
# Sources
line(en,18,'F',"Senior term loan (TLB)",'H',f"={REF['senior_x']}*{REF['entry_ebitda']}",F_M,'senior_amt')
line(en,19,'F',"Mezzanine",'H',f"={REF['mezz_x']}*{REF['entry_ebitda']}",F_M,'mezz_amt')
line(en,20,'F',"Revolver (undrawn at close)",'H',"=0",F_M)
C(en,'F21',"Total new debt",bold=True,align='left'); C(en,'H21',"=H18+H19+H20",bold=True,fmt=F_M,align='right')
REF['new_debt']=xref('Entry','$H$21')
line(en,22,'F',"Sponsor equity (plug)",'H',f"=D23-H21",F_M,'sponsor_equity',bold=True,fill=LIVE)
C(en,'F23',"Total SOURCES",bold=True,align='left'); C(en,'H23',"=H21+H22",bold=True,fmt=F_M,align='right',fill=LIVE,border=B_top)
REF['sources']=xref('Entry','$H$23')
# leverage & mix
section(en,'B25',"Entry leverage & mix",span=7)
C(en,'B26',"Entry gross leverage (Debt/EBITDA)",align='left',size=9); C(en,'D26',f"=H21/{REF['entry_ebitda']}",fmt=F_X,align='right',bold=True)
C(en,'B27',"Entry net leverage (Net debt/EBITDA)",align='left',size=9); C(en,'D27',f"=(H21-{REF['min_cash']})/{REF['entry_ebitda']}",fmt=F_X,align='right',bold=True,fill=LIVE)
REF['entry_netlev']=xref('Entry','$D$27')
C(en,'F26',"Equity % of total capitalisation",align='left',size=9); C(en,'H26',"=H22/H23",fmt=F_PX,align='right')
C(en,'F27',"Debt % of total capitalisation",align='left',size=9); C(en,'H27',"=H21/H23",fmt=F_PX,align='right')
freeze(en,'A4')

# ============================================================= OPERATING MODEL
op = wb.create_sheet("Operating_Model"); op.sheet_view.showGridLines=False
setcols(op,{'A':2,'B':30,'C':8,'D':12,'E':12,'F':12,'G':12,'H':12,'I':12})
title(op,'B2',"Operating model — revenue → EBITDA → EBIT → cash drivers",span=8); navlink(op)
C(op,'B3',"Annual; A$m. Each row = one calculation step; same formula across the row.",italic=True,size=8,align='left')
yearhdr(op,5)
def rowt(ws,row,label,fmts,bold=False,fill=None,indent=False):
    C(ws,f'B{row}',("   "+label if indent else label),align='left',size=9,bold=bold)
    C(ws,f'C{row}',fmts[1],italic=True,size=8,align='center')
op_rows={}
def setyr(ws,row,fn,fmt,bold=False,fill=None):
    for t in range(6):
        C(ws,f'{COLT[t]}{row}',fn(t),font=BLACK,bold=bold,fmt=fmt,align='right',fill=fill)

r=6
# Revenue
rowt(op,r,"Revenue",('','A$m'),bold=True);
C(op,f'D{r}',f"={REF['rev_y0']}",font=GREEN,bold=True,fmt=F_M,align='right')
for t in range(1,6):
    C(op,f'{COLT[t]}{r}',f"={COLT[t-1]}{r}*(1+{REF['live_g']})",bold=True,fmt=F_M,align='right')
REF['rev_row']=r; rev_row=r; r+=1
# growth memo
rowt(op,r,"Revenue growth (live)",('','%'));
for t in range(1,6): C(op,f'{COLT[t]}{r}',f"={REF['live_g']}",font=GREEN,fmt=F_PX,align='right',size=8)
r+=1
# EBITDA margin
rowt(op,r,"EBITDA margin",('','%'))
for t in range(6):
    C(op,f'{COLT[t]}{r}',f"={REF['entry_margin']}+{REF['live_mstep']}*{REF[f'counter_{t}']}",font=BLACK,fmt=F_PX,align='right')
margin_row=r; r+=1
# EBITDA
rowt(op,r,"EBITDA",('','A$m'),bold=True)
for t in range(6): C(op,f'{COLT[t]}{r}',f"={COLT[t]}{rev_row}*{COLT[t]}{margin_row}",bold=True,fmt=F_M,align='right',fill=LIVE)
ebitda_row=r
for t in range(6): REF[f'ebitda_{t}']=xref('Operating_Model',f'${COLT[t]}${r}')
r+=1
# D&A
rowt(op,r,"Depreciation & amortisation",('','A$m'),indent=True)
for t in range(6): C(op,f'{COLT[t]}{r}',f"={COLT[t]}{rev_row}*{REF['da_pct']}",fmt=F_M,align='right')
da_row=r; r+=1
# EBIT
rowt(op,r,"EBIT",('','A$m'),bold=True)
for t in range(6): C(op,f'{COLT[t]}{r}',f"={COLT[t]}{ebitda_row}-{COLT[t]}{da_row}",bold=True,fmt=F_M,align='right')
ebit_row=r
for t in range(6): REF[f'ebit_{t}']=xref('Operating_Model',f'${COLT[t]}${r}')
r+=2
section(op,f'B{r}',"Cash-flow drivers (feed the debt sweep)",span=8); r+=1
# Capex
rowt(op,r,"Capex",('','A$m'))
for t in range(6): C(op,f'{COLT[t]}{r}',f"={COLT[t]}{rev_row}*{REF['capex_pct']}",fmt=F_M,align='right')
capex_row=r
for t in range(6): REF[f'capex_{t}']=xref('Operating_Model',f'${COLT[t]}${r}')
r+=1
# NWC level
rowt(op,r,"Net working capital (level)",('','A$m'))
for t in range(6): C(op,f'{COLT[t]}{r}',f"={COLT[t]}{rev_row}*{REF['nwc_pct']}",fmt=F_M,align='right')
nwc_row=r; r+=1
# Delta NWC
rowt(op,r,"Δ Net working capital (cash out)",('','A$m'))
C(op,f'D{r}',0,fmt=F_M,align='right')
for t in range(1,6): C(op,f'{COLT[t]}{r}',f"={COLT[t]}{nwc_row}-{COLT[t-1]}{nwc_row}",fmt=F_M,align='right')
dnwc_row=r
for t in range(6): REF[f'dnwc_{t}']=xref('Operating_Model',f'${COLT[t]}${r}')
r+=1
freeze(op,'D6')

# ============================================================= DEBT SCHEDULE
db = wb.create_sheet("Debt_Schedule"); db.sheet_view.showGridLines=False
setcols(db,{'A':2,'B':32,'C':8,'D':12,'E':12,'F':12,'G':12,'H':12,'I':12})
title(db,'B2',"Debt schedule — corkscrews, opening-balance interest, cash sweep",span=8); navlink(db)
C(db,'B3',("Interest on OPENING balance (no circularity). Sweep = a sequence of MIN() down the stack: senior first, then mezz. "
 "Year 0 = drawdown at entry."),italic=True,size=8,wrap=True,align='left'); db.merge_cells('B3:I3'); db.row_dimensions[3].height=24
yearhdr(db,5)
rr=6
def dlabel(row,lbl,bold=False,indent=False,fill=None,italic=False):
    C(db,f'B{row}',("   "+lbl if indent else lbl),align='left',size=9,bold=bold,italic=italic)
    C(db,f'C{row}',"A$m",italic=True,size=8,align='center')

# --- ENTER band (links) ---
section(db,f'B{rr}',"Cash available for debt service (CFADS)",span=8); rr+=1
dlabel(rr,"EBITDA")
for t in range(6): C(db,f'{COLT[t]}{rr}',f"={REF[f'ebitda_{t}']}",font=GREEN,fmt=F_M,align='right')
d_ebitda=rr; rr+=1
dlabel(rr,"EBIT")
for t in range(6): C(db,f'{COLT[t]}{rr}',f"={REF[f'ebit_{t}']}",font=GREEN,fmt=F_M,align='right')
d_ebit=rr; rr+=1
# interest computed below; we need it for tax. Place interest section first, then tax. So reorder:
rr+=0
# --- senior interest needs opening; build opening from prior closing. We'll lay tranche openings here.
section(db,f'B{rr}',"Senior term loan (TLB) corkscrew",span=8); rr+=1
sen_open=rr; sen_close=sen_open+4   # Opening, Interest, Mandatory, Sweep, Closing
dlabel(rr,"Opening balance",bold=True)
C(db,f'D{rr}',f"={REF['senior_amt']}",font=GREEN,fmt=F_M,align='right')  # Y0 opening = drawn
for t in range(1,6): C(db,f'{COLT[t]}{rr}',f"={COLT[t-1]}{sen_close}",fmt=F_M,align='right')  # = prior closing
rr+=1
dlabel(rr,"Interest (rate × opening)",indent=True)
C(db,f'D{rr}',0,fmt=F_M,align='right')
for t in range(1,6): C(db,f'{COLT[t]}{rr}',f"={REF['live_senrate']}*{COLT[t]}{sen_open}",fmt=F_M,align='right')
sen_int=rr; rr+=1
dlabel(rr,"Mandatory amortisation",indent=True)
C(db,f'D{rr}',0,fmt=F_M,align='right')
for t in range(1,6): C(db,f'{COLT[t]}{rr}',f"=-MIN({REF['amort_pct']}*{REF['senior_amt']},{COLT[t]}{sen_open})",fmt=F_M,align='right')
sen_mand=rr; rr+=1
dlabel(rr,"Cash sweep repayment",indent=True)
C(db,f'D{rr}',0,fmt=F_M,align='right')
sen_sweep=rr  # filled after sweep block; placeholder formula set later
rr+=1
dlabel(rr,"Closing balance",bold=True)
C(db,f'D{rr}',f"={REF['senior_amt']}",font=GREEN,fmt=F_M,align='right')  # Y0 closing = drawn
for t in range(1,6): C(db,f'{COLT[t]}{rr}',f"={COLT[t]}{sen_open}+{COLT[t]}{sen_mand}+{COLT[t]}{sen_sweep}",fmt=F_M,align='right',bold=True)
assert rr==sen_close, (rr,sen_close); rr+=1

section(db,f'B{rr}',"Mezzanine corkscrew",span=8); rr+=1
mez_open=rr; mez_close=mez_open+3   # Opening, Interest, Sweep, Closing
dlabel(rr,"Opening balance",bold=True)
C(db,f'D{rr}',f"={REF['mezz_amt']}",font=GREEN,fmt=F_M,align='right')
for t in range(1,6): C(db,f'{COLT[t]}{rr}',f"={COLT[t-1]}{mez_close}",fmt=F_M,align='right')
rr+=1
dlabel(rr,"Interest (rate × opening)",indent=True)
C(db,f'D{rr}',0,fmt=F_M,align='right')
for t in range(1,6): C(db,f'{COLT[t]}{rr}',f"={REF['mezz_rate']}*{COLT[t]}{mez_open}",fmt=F_M,align='right')
mez_int=rr; rr+=1
dlabel(rr,"Cash sweep repayment",indent=True)
C(db,f'D{rr}',0,fmt=F_M,align='right')
mez_sweep=rr; rr+=1
dlabel(rr,"Closing balance",bold=True)
C(db,f'D{rr}',f"={REF['mezz_amt']}",font=GREEN,fmt=F_M,align='right')
for t in range(1,6): C(db,f'{COLT[t]}{rr}',f"={COLT[t]}{mez_open}+{COLT[t]}{mez_sweep}",fmt=F_M,align='right',bold=True)
assert mez_close==rr, (mez_close,rr); rr+=1

# total interest
section(db,f'B{rr}',"Tax, CFADS & sweep waterfall",span=8); rr+=1
dlabel(rr,"Total interest")
C(db,f'D{rr}',0,fmt=F_M,align='right')
for t in range(1,6): C(db,f'{COLT[t]}{rr}',f"={COLT[t]}{sen_int}+{COLT[t]}{mez_int}",fmt=F_M,align='right')
tot_int=rr
for t in range(6): REF[f'int_{t}']=xref('Debt_Schedule',f'${COLT[t]}${rr}')
rr+=1
dlabel(rr,"Earnings before tax (EBIT − interest)",indent=True)
C(db,f'D{rr}',0,fmt=F_M,align='right')
for t in range(1,6): C(db,f'{COLT[t]}{rr}',f"={COLT[t]}{d_ebit}-{COLT[t]}{tot_int}",fmt=F_M,align='right')
ebt_row=rr; rr+=1
dlabel(rr,"Cash tax (rate × max(EBT,0))",indent=True)
C(db,f'D{rr}',0,fmt=F_M,align='right')
for t in range(1,6): C(db,f'{COLT[t]}{rr}',f"={REF['tax_rate']}*MAX({COLT[t]}{ebt_row},0)",fmt=F_M,align='right')
tax_row=rr; rr+=1
dlabel(rr,"CFADS (EBITDA − tax − capex − ΔNWC)",bold=True)
C(db,f'D{rr}',0,fmt=F_M,align='right')
for t in range(1,6):
    C(db,f'{COLT[t]}{rr}',f"={COLT[t]}{d_ebitda}-{COLT[t]}{tax_row}-{REF[f'capex_{t}']}-{REF[f'dnwc_{t}']}",fmt=F_M,align='right',bold=True)
cfads_row=rr
for t in range(6): REF[f'cfads_{t}']=xref('Debt_Schedule',f'${COLT[t]}${rr}')
rr+=1
dlabel(rr,"Cash for principal (CFADS − interest)",indent=True)
C(db,f'D{rr}',0,fmt=F_M,align='right')
for t in range(1,6): C(db,f'{COLT[t]}{rr}',f"={COLT[t]}{cfads_row}-{COLT[t]}{tot_int}",fmt=F_M,align='right')
cfp_row=rr; rr+=1
dlabel(rr,"Less mandatory amort (above)",indent=True)
C(db,f'D{rr}',0,fmt=F_M,align='right')
for t in range(1,6): C(db,f'{COLT[t]}{rr}',f"={COLT[t]}{cfp_row}+{COLT[t]}{sen_mand}",fmt=F_M,align='right')   # sen_mand is negative
after_mand=rr; rr+=1
dlabel(rr,"Sweep available (75% × surplus)",bold=True)
C(db,f'D{rr}',0,fmt=F_M,align='right')
for t in range(1,6): C(db,f'{COLT[t]}{rr}',f"={REF['sweep_pct']}*MAX({COLT[t]}{after_mand},0)",fmt=F_M,align='right')
sweep_avail=rr; rr+=1
dlabel(rr,"Senior sweep = MIN(avail, senior bal)",indent=True)
C(db,f'D{rr}',0,fmt=F_M,align='right')
for t in range(1,6): C(db,f'{COLT[t]}{rr}',f"=MIN({COLT[t]}{sweep_avail},{COLT[t]}{sen_open}+{COLT[t]}{sen_mand})",fmt=F_M,align='right')
sen_sweep_calc=rr; rr+=1
dlabel(rr,"Cash left for mezz",indent=True)
C(db,f'D{rr}',0,fmt=F_M,align='right')
for t in range(1,6): C(db,f'{COLT[t]}{rr}',f"={COLT[t]}{sweep_avail}-{COLT[t]}{sen_sweep_calc}",fmt=F_M,align='right')
left_mez=rr; rr+=1
dlabel(rr,"Mezz sweep = MIN(left, mezz bal)",indent=True)
C(db,f'D{rr}',0,fmt=F_M,align='right')
for t in range(1,6): C(db,f'{COLT[t]}{rr}',f"=MIN({COLT[t]}{left_mez},{COLT[t]}{mez_open})",fmt=F_M,align='right')
mez_sweep_calc=rr; rr+=1
# now wire sweep rows in the corkscrews (negative)
for t in range(1,6):
    C(db,f'{COLT[t]}{sen_sweep}',f"=-{COLT[t]}{sen_sweep_calc}",fmt=F_M,align='right')
    C(db,f'{COLT[t]}{mez_sweep}',f"=-{COLT[t]}{mez_sweep_calc}",fmt=F_M,align='right')

# cash corkscrew
section(db,f'B{rr}',"Cash & net debt",span=8); rr+=1
dlabel(rr,"Cash opening",bold=True)
C(db,f'D{rr}',f"={REF['min_cash']}",font=GREEN,fmt=F_M,align='right')
cash_open=rr; cash_close=cash_open+1
for t in range(1,6): C(db,f'{COLT[t]}{rr}',f"={COLT[t-1]}{cash_close}",fmt=F_M,align='right')
rr+=1
dlabel(rr,"Cash closing (+ retained surplus)",bold=True)
C(db,f'D{rr}',f"={REF['min_cash']}",font=GREEN,fmt=F_M,align='right')
for t in range(1,6):
    C(db,f'{COLT[t]}{rr}',f"={COLT[t]}{cash_open}+{COLT[t]}{after_mand}-{COLT[t]}{sen_sweep_calc}-{COLT[t]}{mez_sweep_calc}",fmt=F_M,align='right',bold=True)
assert cash_close==rr; rr+=1
dlabel(rr,"Total gross debt (closing)",bold=True)
for t in range(6): C(db,f'{COLT[t]}{rr}',f"={COLT[t]}{sen_close}+{COLT[t]}{mez_close}",fmt=F_M,align='right',bold=True)
gross_row=rr
for t in range(6): REF[f'gross_{t}']=xref('Debt_Schedule',f'${COLT[t]}${rr}')
rr+=1
dlabel(rr,"Net debt (gross − cash)",bold=True,fill=LIVE)
for t in range(6): C(db,f'{COLT[t]}{rr}',f"={COLT[t]}{gross_row}-{COLT[t]}{cash_close}",fmt=F_M,align='right',bold=True,fill=LIVE)
netdebt_row=rr
for t in range(6): REF[f'netdebt_{t}']=xref('Debt_Schedule',f'${COLT[t]}${rr}')
rr+=1
# store key rows for checks
REF['sen_open_row']=sen_open; REF['sen_close_row']=sen_close; REF['sen_mand_row']=sen_mand; REF['sen_sweep_row']=sen_sweep
REF['mez_open_row']=mez_open; REF['mez_close_row']=mez_close; REF['mez_sweep_row']=mez_sweep
freeze(db,'D6')

# ============================================================= CREDIT METRICS
cm = wb.create_sheet("Credit_Metrics"); cm.sheet_view.showGridLines=False
setcols(cm,{'A':2,'B':32,'C':8,'D':12,'E':12,'F':12,'G':12,'H':12,'I':12})
title(cm,'B2',"Credit metrics — the credit core",span=8); navlink(cm)
C(cm,'B3',"How much debt the business can service through a cycle. Toggle the Scenarios switch to stress these.",italic=True,size=8,align='left')
yearhdr(cm,5)
rr=6
def cmrow(row,lbl,bold=False,fill=None):
    C(cm,f'B{row}',lbl,align='left',size=9,bold=bold); C(cm,f'C{row}',"",align='center')
cmrow(rr,"Net debt / EBITDA (leverage)",bold=True)
for t in range(6): C(cm,f'{COLT[t]}{rr}',f"=IFERROR({REF[f'netdebt_{t}']}/{REF[f'ebitda_{t}']},0)",fmt=F_X,align='right',bold=True,fill=LIVE)
C(cm,f'C{rr}',"x",italic=True,size=8,align='center')
lev_row=rr; rr+=1
cmrow(rr,"Gross debt / EBITDA")
for t in range(6): C(cm,f'{COLT[t]}{rr}',f"=IFERROR({REF[f'gross_{t}']}/{REF[f'ebitda_{t}']},0)",fmt=F_X,align='right')
C(cm,f'C{rr}',"x",italic=True,size=8,align='center'); rr+=1
cmrow(rr,"Interest coverage (EBITDA/interest)")
C(cm,'D'+str(rr),"–",align='right')
for t in range(1,6): C(cm,f'{COLT[t]}{rr}',f"=IFERROR({REF[f'ebitda_{t}']}/{REF[f'int_{t}']},0)",fmt=F_X,align='right')
C(cm,f'C{rr}',"x",italic=True,size=8,align='center'); icov_row=rr; rr+=1
cmrow(rr,"DSCR (CFADS / debt service)",bold=True)
C(cm,'D'+str(rr),"–",align='right')
# debt service = interest + mandatory amort (abs). mandatory amort row sen_mand is negative.
for t in range(1,6):
    C(cm,f'{COLT[t]}{rr}',f"=IFERROR({REF[f'cfads_{t}']}/({REF[f'int_{t}']}-'Debt_Schedule'!{COLT[t]}{REF['sen_mand_row']}),0)",fmt=F_X,align='right',bold=True,fill=LIVE)
C(cm,f'C{rr}',"x",italic=True,size=8,align='center'); dscr_row=rr; rr+=1
rr+=1
section(cm,f'B{rr}',"Covenant headroom",span=8); rr+=1
cmrow(rr,"Leverage covenant (max)")
for t in range(6): C(cm,f'{COLT[t]}{rr}',f"={REF['lev_cov']}",font=GREEN,fmt=F_X,align='right')
covlev_row=rr; rr+=1
cmrow(rr,"Leverage headroom (cov − actual)",bold=True)
for t in range(6): C(cm,f'{COLT[t]}{rr}',f"={COLT[t]}{covlev_row}-{COLT[t]}{lev_row}",fmt=F_X,align='right',bold=True)
levhr_row=rr; rr+=1
cmrow(rr,"Breach? (leverage > covenant)")
for t in range(6): C(cm,f'{COLT[t]}{rr}',f'=IF({COLT[t]}{lev_row}>{COLT[t]}{covlev_row},"BREACH","ok")',align='center',size=8)
rr+=1
cmrow(rr,"DSCR covenant (min)")
for t in range(1,6): C(cm,f'{COLT[t]}{rr}',f"={REF['dscr_cov']}",font=GREEN,fmt=F_X,align='right')
C(cm,'D'+str(rr),"–",align='right'); covdscr_row=rr; rr+=1
cmrow(rr,"DSCR headroom (actual − cov)",bold=True)
for t in range(1,6): C(cm,f'{COLT[t]}{rr}',f"={COLT[t]}{dscr_row}-{COLT[t]}{covdscr_row}",fmt=F_X,align='right',bold=True)
C(cm,'D'+str(rr),"–",align='right'); dscrhr_row=rr; rr+=1
# min DSCR over hold (for cover)
rr+=1
C(cm,f'B{rr}',"Minimum DSCR over hold",bold=True,align='left');
C(cm,f'D{rr}',f"=MIN({COLT[1]}{dscr_row}:{COLT[5]}{dscr_row})",fmt=F_X,align='right',bold=True,fill=LIVE)
REF['min_dscr']=xref('Credit_Metrics',f'$D${rr}')
C(cm,f'B{rr+1}',"Peak leverage over hold",bold=True,align='left')
C(cm,f'D{rr+1}',f"=MAX({COLT[0]}{lev_row}:{COLT[5]}{lev_row})",fmt=F_X,align='right',bold=True)
REF['peak_lev']=xref('Credit_Metrics',f'$D${rr+1}')
C(cm,f'B{rr+2}',"Any covenant breach over hold?",bold=True,align='left')
C(cm,f'D{rr+2}',f'=IF(MAX({COLT[0]}{lev_row}:{COLT[5]}{lev_row})>{REF["lev_cov"]},"YES","no")',align='center',bold=True)
REF['lev_row']=lev_row; REF['dscr_row']=dscr_row
freeze(cm,'D6')

# ============================================================= RETURNS
rt = wb.create_sheet("Returns"); rt.sheet_view.showGridLines=False
setcols(rt,{'A':2,'B':34,'C':9,'D':12,'E':12,'F':12,'G':12,'H':12,'I':12})
title(rt,'B2',"Returns — exit, IRR & MOIC, value-creation bridge",span=8); navlink(rt)
section(rt,'B4',"Exit (Year 5)",span=4)
C(rt,'B5',"Exit EBITDA (Year 5)",align='left'); C(rt,'D5',f"={REF['ebitda_5']}",font=GREEN,fmt=F_M,align='right',bold=True)
C(rt,'B6',"Exit EV/EBITDA multiple (live)",align='left'); C(rt,'D6',f"={REF['live_exitmult']}",font=GREEN,fmt=F_X,align='right')
C(rt,'B7',"Exit enterprise value",align='left'); C(rt,'D7',"=D5*D6",fmt=F_M,align='right',bold=True)
C(rt,'B8',"Less: exit net debt (Year 5)",align='left'); C(rt,'D8',f"={REF['netdebt_5']}",font=GREEN,fmt=F_M,align='right')
C(rt,'B9',"Exit equity value",align='left',bold=True); C(rt,'D9',"=D7-D8",fmt=F_M,align='right',bold=True,fill=LIVE)
REF['exit_equity']=xref('Returns','$D$9'); REF['exit_ev']=xref('Returns','$D$7')

section(rt,'B11',"Sponsor equity cash flows",span=8)
yearhdr(rt,12,label='')
C(rt,'B13',"Equity invested / (returned)",align='left',bold=True)
C(rt,'D13',f"=-{REF['sponsor_equity']}",fmt=F_M,align='right',bold=True)
for t in range(1,5): C(rt,f'{COLT[t]}13',0,fmt=F_M,align='right')
C(rt,'I13',"=D9",fmt=F_M,align='right',bold=True)
cf_row=13
section(rt,'B15',"Returns",span=4)
C(rt,'B16',"Sponsor equity invested",align='left'); C(rt,'D16',f"={REF['sponsor_equity']}",font=GREEN,fmt=F_M,align='right')
C(rt,'B17',"Exit equity proceeds",align='left'); C(rt,'D17',"=D9",fmt=F_M,align='right')
C(rt,'B18',"MOIC (× money)",align='left',bold=True); C(rt,'D18',"=IFERROR(D17/D16,0)",fmt=F_X,align='right',bold=True,fill=LIVE)
REF['moic']=xref('Returns','$D$18')
C(rt,'B19',"IRR (5-yr, annual flows)",align='left',bold=True); C(rt,'D19',f"=IFERROR(IRR(D{cf_row}:I{cf_row}),-1)",fmt=F_PX,align='right',bold=True,fill=LIVE)
REF['irr']=xref('Returns','$D$19')
C(rt,'B20',"IRR check = MOIC^(1/5)−1",align='left',italic=True,size=8); C(rt,'D20',"=IFERROR(D18^(1/5)-1,-1)",fmt=F_PX,align='right',size=8,italic=True)

section(rt,'F4',"Value-creation bridge (entry → exit equity)",span=3)
C(rt,'F5',"Sponsor equity in",align='left'); C(rt,'H5',f"={REF['sponsor_equity']}",font=GREEN,fmt=F_M,align='right')
C(rt,'F6',"+ EBITDA growth",align='left'); C(rt,'H6',f"={REF['entry_mult']}*({REF['ebitda_5']}-{REF['entry_ebitda']})",fmt=F_M,align='right')
C(rt,'F7',"+ Multiple change",align='left'); C(rt,'H7',f"={REF['ebitda_5']}*({REF['live_exitmult']}-{REF['entry_mult']})",fmt=F_M,align='right')
C(rt,'F8',"+ Debt paydown & cash",align='left'); C(rt,'H8',f"=({REF['new_debt']}-{REF['min_cash']})-{REF['netdebt_5']}",fmt=F_M,align='right')
C(rt,'F9',"− Entry costs (fees)",align='left'); C(rt,'H9',f"=-({REF['txn_fees']}+{REF['fin_fees']})",fmt=F_M,align='right')
C(rt,'F10',"Exit equity (sum of bridge)",align='left',bold=True); C(rt,'H10',"=SUM(H5:H9)",fmt=F_M,align='right',bold=True,fill=LIVE)
C(rt,'F11',"Exit equity (direct)",align='left',italic=True,size=8); C(rt,'H11',"=D9",fmt=F_M,align='right',size=8,italic=True)
C(rt,'F12',"Bridge ties? (=0)",align='left',italic=True,size=8); C(rt,'H12',"=H10-H11",fmt=F_M,align='right',size=8,italic=True)
REF['bridge_total']=xref('Returns','$H$10'); REF['bridge_tie']=xref('Returns','$H$12')
# attribution %
C(rt,'F14',"Attribution of gain",bold=True,align='left',fill=GREYHD); C(rt,'G14',"",fill=GREYHD); C(rt,'H14',"% of gain",bold=True,align='right',fill=GREYHD)
gain="(D17-D16)"
C(rt,'F15',"EBITDA growth",align='left'); C(rt,'H15',f"=IFERROR(H6/{gain},0)",fmt=F_PX,align='right')
C(rt,'F16',"Multiple change",align='left'); C(rt,'H16',f"=IFERROR(H7/{gain},0)",fmt=F_PX,align='right')
C(rt,'F17',"Debt paydown & cash",align='left'); C(rt,'H17',f"=IFERROR(H8/{gain},0)",fmt=F_PX,align='right')
C(rt,'F18',"Entry costs",align='left'); C(rt,'H18',f"=IFERROR(H9/{gain},0)",fmt=F_PX,align='right')
freeze(rt,'A4')

# ============================================================= SENSITIVITY
se = wb.create_sheet("Sensitivity"); se.sheet_view.showGridLines=False
setcols(se,{'A':2,'B':26,'C':11,'D':11,'E':11,'F':11,'G':11,'H':11,'I':11,'J':11,'K':11,'L':11})
title(se,'B2',"Sensitivity — IRR vs premium (headline) & break-even premium",span=11); navlink(se)
C(se,'B3',("Exit equity is independent of the premium (debt is sized off EBITDA), so a higher premium raises the equity "
 "cheque and lowers IRR. Table recalculates natively."),italic=True,size=8,wrap=True,align='left'); se.merge_cells('B3:L3'); se.row_dimensions[3].height=24
section(se,'B5',"1 · IRR & MOIC vs offer premium (base operating case)",span=11)
prem_vals=[0,0.05,0.10,0.15,0.20,0.25,0.30,0.35,0.40,0.45,0.50]
C(se,'B6',"Premium offered",bold=True,align='left',fill=GREYHD)
cols=[get_column_letter(4+i) for i in range(len(prem_vals))]   # D..N
for i,(col,p) in enumerate(zip(cols,prem_vals)):
    C(se,f'{col}6',p,font=BLUE,bold=True,fill=INFILL,fmt=F_PX,align='center',border=B_all)
# offer equity = share*shares*(1+p); entry EV = +nd; sponsor eq = (offerEq + nd)*(1+txn%) + finfees + mincash - newdebt
C(se,'B7',"Sponsor equity (A$m)",align='left')
for col in cols:
    C(se,f'{col}7',f"=({REF['share_price']}*{REF['shares']}*(1+{col}6)+{REF['existing_nd']})*(1+{REF['txn_fee_pct']})+{REF['fin_fees']}+{REF['min_cash']}-{REF['new_debt']}",fmt=F_M0,align='center')
C(se,'B8',"Entry EV/EBITDA",align='left')
for col in cols:
    C(se,f'{col}8',f"=({REF['share_price']}*{REF['shares']}*(1+{col}6)+{REF['existing_nd']})/{REF['entry_ebitda']}",fmt=F_X,align='center')
C(se,'B9',"MOIC",align='left',bold=True)
for col in cols:
    C(se,f'{col}9',f"=IFERROR({REF['exit_equity']}/{col}7,0)",fmt=F_X,align='center',bold=True)
C(se,'B10',"IRR",align='left',bold=True)
for col in cols:
    C(se,f'{col}10',f"=IFERROR(({REF['exit_equity']}/{col}7)^(1/5)-1,0)",fmt=F_PX,align='center',bold=True,fill=LIVE)
C(se,'B11',"Clears hurdle?",align='left',size=8)
for col in cols:
    C(se,f'{col}11',f'=IF({col}10>={REF["hurdle"]},"yes","no")',align='center',size=8)

section(se,'B13',"2 · Break-even premium (IRR = hurdle)",span=11)
C(se,'B14',"Target return hurdle (IRR)",align='left'); C(se,'D14',f"={REF['hurdle']}",font=GREEN,fmt=F_PX,align='right')
C(se,'B15',"Target sponsor equity = exit eq / (1+hurdle)^5",align='left'); C(se,'D15',f"={REF['exit_equity']}/(1+{REF['hurdle']})^5",fmt=F_M,align='right')
C(se,'B16',"Coeff A = shares × price × (1+txn%)",align='left'); C(se,'D16',f"={REF['shares']}*{REF['share_price']}*(1+{REF['txn_fee_pct']})",fmt=F_M,align='right')
C(se,'B17',"Const = net debt×(1+txn%)+fin fees+min cash−new debt",align='left'); C(se,'D17',f"={REF['existing_nd']}*(1+{REF['txn_fee_pct']})+{REF['fin_fees']}+{REF['min_cash']}-{REF['new_debt']}",fmt=F_M,align='right')
C(se,'B18',"Break-even premium = (target−const)/A − 1",align='left',bold=True); C(se,'D18',"=(D15-D17)/D16-1",fmt=F_PX,align='right',bold=True,fill=LIVE)
REF['breakeven_prem']=xref('Sensitivity','$D$18')
C(se,'B19',"Premium currently offered",align='left'); C(se,'D19',f"={REF['premium']}",font=GREEN,fmt=F_PX,align='right')
C(se,'B20',"Headroom (break-even − offered)",align='left',bold=True); C(se,'D20',"=D18-D19",fmt=F_PX,align='right',bold=True)

section(se,'B22',"3 · Two-way: IRR by premium × exit multiple (base operating)",span=11)
C(se,'B23',"Both levers hit only entry (premium→equity) and exit (multiple→equity), not the debt path — so this grid is exact.",italic=True,size=8,align='left'); se.merge_cells('B23:L23')
C(se,'B24',"prem ↓ / exit-mult →",bold=True,align='left',fill=GREYHD,size=8)
xmults=[7.0,7.5,8.0,8.5,9.0,9.5,10.0,10.5]
xcols=[get_column_letter(3+i) for i in range(len(xmults))]   # C..J
for col,xm in zip(xcols,xmults):
    C(se,f'{col}24',xm,font=BLUE,bold=True,fill=INFILL,fmt=F_X1,align='center',border=B_all)
C(se,'K24',"sponsor eq →",bold=True,italic=True,size=8,align='center',fill=GREYHD)
prem_rows=[0.20,0.25,0.30,0.35,0.40]
firstrow=25
for i,p in enumerate(prem_rows):
    rrow=firstrow+i
    C(se,f'B{rrow}',p,font=BLUE,bold=True,fill=INFILL,fmt=F_PX,align='center',border=B_all)
    # helper (col K): sponsor equity at this premium — one short reference per row
    C(se,f'K{rrow}',f"=({REF['share_price']}*{REF['shares']}*(1+$B{rrow})+{REF['existing_nd']})*(1+{REF['txn_fee_pct']})+{REF['fin_fees']}+{REF['min_cash']}-{REF['new_debt']}",fmt=F_M0,align='center',size=8,italic=True)
lastrow=firstrow+len(prem_rows)-1
# helper row: exit equity by exit multiple (one short reference per column)
helpee=lastrow+2
C(se,f'B{helpee}',"helper · exit equity by multiple",italic=True,size=8,align='left')
for col in xcols:
    C(se,f'{col}{helpee}',f"={REF['ebitda_5']}*{col}$24-{REF['netdebt_5']}",fmt=F_M0,align='center',size=8,italic=True)
# fill the grid: each cell = (exit_eq_col / sponsor_eq_row)^(1/5) - 1  (short)
for i in range(len(prem_rows)):
    rrow=firstrow+i
    for col in xcols:
        C(se,f'{col}{rrow}',f"=IFERROR(({col}${helpee}/$K{rrow})^(1/5)-1,0)",fmt=F_PX,align='center')
C(se,f'B{helpee+2}',"Note: leverage-based two-way tables (entry × leverage) — populate via Data ▸ What-If ▸ Data Table on the Returns IRR cell.",italic=True,size=8,align='left',font=RED)
se.merge_cells(f'B{helpee+2}:L{helpee+2}')
freeze(se,'B5')

# ============================================================= CHECKS
ck = wb.create_sheet("Checks"); ck.sheet_view.showGridLines=False
setcols(ck,{'A':2,'B':46,'C':14,'D':12,'E':40})
title(ck,'B2',"Checks — integrity & master check",span=4); navlink(ck)
for col,h in zip("BCD",["Check","Result","Status"]):
    C(ck,f'{col}4',h,bold=True,fill=GREYHD,align='left')
checks=[]
def chk(row,label,test_formula):
    C(ck,f'B{row}',label,align='left',size=9)
    C(ck,f'C{row}',test_formula,fmt=F_M,align='right',size=9)
    C(ck,f'D{row}',f'=IF(C{row}=1,"OK","ERROR")',align='center',bold=True)
    checks.append(row)

# build boolean tests returning 1/0
SEN=lambda c,r:f"'Debt_Schedule'!{c}{r}"
r=5
# 1 sources=uses
chk(r,"Sources = Uses at entry (≤0.01)",f"=IF(ABS({REF['sources']}-{REF['uses']})<0.01,1,0)"); r+=1
# 2 premium>=0
chk(r,"Offer price ≥ current share price (premium ≥ 0)",f"=IF({REF['offer_price']}>={REF['share_price']},1,0)"); r+=1
# 3 senior corkscrew ties (sum over years of open+mand+sweep-close =0)
parts=[]
for t in range(1,6):
    parts.append(f"ABS({SEN(COLT[t],REF['sen_open_row'])}+{SEN(COLT[t],REF['sen_mand_row'])}+{SEN(COLT[t],REF['sen_sweep_row'])}-{SEN(COLT[t],REF['sen_close_row'])})")
chk(r,"Senior corkscrew ties (open+moves=close)",f"=IF(({'+'.join(parts)})<0.01,1,0)"); r+=1
# 4 mezz corkscrew
partsm=[]
for t in range(1,6):
    partsm.append(f"ABS({SEN(COLT[t],REF['mez_open_row'])}+{SEN(COLT[t],REF['mez_sweep_row'])}-{SEN(COLT[t],REF['mez_close_row'])})")
chk(r,"Mezzanine corkscrew ties",f"=IF(({'+'.join(partsm)})<0.01,1,0)"); r+=1
# 5 debt never negative (min of closings >= -0.01)
mins=[f"{REF[f'gross_{t}']}" for t in range(6)]
chk(r,"Debt never negative",f"=IF(MIN({','.join(mins)})>=-0.01,1,0)"); r+=1
# 6 leverage >=0 all years
levs=[f"'Credit_Metrics'!{COLT[t]}{REF['lev_row']}" for t in range(6)]
chk(r,"Leverage ≥ 0 every year",f"=IF(MIN({','.join(levs)})>=0,1,0)"); r+=1
# 7 coverage > 0
icovs=[f"'Credit_Metrics'!{COLT[t]}{REF['dscr_row']}" for t in range(1,6)]
chk(r,"DSCR > 0 every operating year",f"=IF(MIN({','.join(icovs)})>0,1,0)"); r+=1
# 8 bridge reconciles
chk(r,"Value-creation bridge ties (≤0.01)",f"=IF(ABS({REF['bridge_tie']})<0.01,1,0)"); r+=1
# 9 MOIC consistent
chk(r,"MOIC = exit equity ÷ sponsor equity",f"=IF(ABS({REF['moic']}-{REF['exit_equity']}/{REF['sponsor_equity']})<0.001,1,0)"); r+=1
# 10 break-even premium computes (number, between -100% and 200%)
chk(r,"Break-even premium computes",f"=IF(AND(ISNUMBER({REF['breakeven_prem']}),{REF['breakeven_prem']}>-1,{REF['breakeven_prem']}<2),1,0)"); r+=1
# 11 no covenant breach in BASE (only enforced when switch=1)
chk(r,"No covenant breach in Base case",f"=IF(OR({REF['switch']}<>1,{REF['peak_lev']}<={REF['lev_cov']}),1,0)"); r+=1
# 12 switch in range
chk(r,"Scenario switch in range (1–4)",f"=IF(AND({REF['switch']}>=1,{REF['switch']}<=4),1,0)"); r+=1
# 13 no error cells (sum of ISERROR across key outputs)
errcells=[REF['irr'],REF['moic'],REF['exit_equity'],REF['breakeven_prem'],REF['bridge_total'],REF['min_dscr'],REF['entry_mult']]
iserr="+".join([f"N(ISERROR({c}))" for c in errcells])
chk(r,"No error cells in key outputs",f"=IF(({iserr})=0,1,0)"); r+=1
last=r
# master
r+=1
C(ck,f'B{r}',"MASTER CHECK (all checks OK)",bold=True,size=11,align='left',fill=GREYHD)
C(ck,f'C{r}',f"=SUM(C5:C{last})",fmt=F_INT,align='right',bold=True,fill=GREYHD)
C(ck,f'D{r}',f'=IF(C{r}={len(checks)},"OK","ERROR")',align='center',bold=True,size=11,fill=GREYHD)
REF['master']=xref('Checks',f'$D${r}'); REF['master_count']=xref('Checks',f'$C${r}'); REF['nchecks']=len(checks)
# conditional formatting (green/red) on status column
from openpyxl.formatting.rule import CellIsRule
ck.conditional_formatting.add(f'D5:D{r}',CellIsRule(operator='equal',formula=['"OK"'],fill=PatternFill("solid",fgColor=CHKG)))
ck.conditional_formatting.add(f'D5:D{r}',CellIsRule(operator='equal',formula=['"ERROR"'],fill=PatternFill("solid",fgColor=CHKR)))
freeze(ck,'A4')

# ============================================================= DASHBOARD
da_ = wb.create_sheet("Dashboard"); da_.sheet_view.showGridLines=False
setcols(da_,{'A':2,'B':32,'C':14,'D':4,'E':32,'F':14,'G':2})
title(da_,'B2',"Dashboard — one-page IC summary",span=5); navlink(da_)
C(da_,'B3',f"=\"Active scenario: \"&{REF['scen_name']}",bold=True,size=10,align='left',font=NAVY)
da_.merge_cells('B3:F3')
def kv(cell,label,ref,fmt,bold=True,fill=LIVE):
    C(da_,cell,label,align='left',size=9)
    vc=cell[0]+str(int(cell[1:]));
def metric(row,col_l,label,formula,fmt,fill=LIVE):
    C(da_,f'{col_l}{row}',label,align='left',size=9)
    valcol=chr(ord(col_l)+1)
    C(da_,f'{valcol}{row}',formula,fmt=fmt,align='right',bold=True,fill=fill,border=B_all,font=GREEN)
section(da_,'B5',"Returns",span=2)
metric(6,'B',"Sponsor IRR (5-yr)",f"={REF['irr']}",F_PX)
metric(7,'B',"MOIC",f"={REF['moic']}",F_X)
metric(8,'B',"Equity invested (A$m)",f"={REF['sponsor_equity']}",F_M)
metric(9,'B',"Exit equity (A$m)",f"={REF['exit_equity']}",F_M)
section(da_,'E5',"Entry & premium",span=2)
metric(6,'E',"Entry EV/EBITDA",f"={REF['entry_mult']}",F_X)
metric(7,'E',"Sector median EV/EBITDA",f"={REF['sector_mult']}",F_X)
metric(8,'E',"Offer premium",f"={REF['premium']}",F_PX)
metric(9,'E',"Break-even premium",f"={REF['breakeven_prem']}",F_PX)
section(da_,'B11',"Leverage & credit",span=2)
metric(12,'B',"Entry net leverage",f"={REF['entry_netlev']}",F_X)
metric(13,'B',"Peak leverage (hold)",f"={REF['peak_lev']}",F_X)
metric(14,'B',"Min DSCR (hold)",f"={REF['min_dscr']}",F_X)
metric(15,'B',"Covenant breach (live)?",f"='Credit_Metrics'!D{REF['lev_row']+10 if False else ''}",F_X) if False else None
C(da_,'B15',"Covenant breach (live)?",align='left',size=9)
C(da_,'C15',f'=IF({REF["peak_lev"]}>{REF["lev_cov"]},"YES","no")',align='right',bold=True,fill=LIVE,border=B_all,font=GREEN)
section(da_,'E11',"Value-creation bridge (% of gain)",span=2)
metric(12,'E',"EBITDA growth",f"='Returns'!H15",F_PX)
metric(13,'E',"Multiple change",f"='Returns'!H16",F_PX)
metric(14,'E',"Debt paydown & cash",f"='Returns'!H17",F_PX)
metric(15,'E',"Entry costs",f"='Returns'!H18",F_PX)
section(da_,'B17',"Model status",span=5)
C(da_,'B18',"MASTER CHECK",bold=True,size=11,align='left')
C(da_,'C18',f"={REF['master']}",align='center',bold=True,size=11,fill=LIVE,border=B_all,font=GREEN)
da_.conditional_formatting.add('C18',CellIsRule(operator='equal',formula=['"OK"'],fill=PatternFill("solid",fgColor=CHKG)))
da_.conditional_formatting.add('C18',CellIsRule(operator='equal',formula=['"ERROR"'],fill=PatternFill("solid",fgColor=CHKR)))
C(da_,'B20',(f"Conclusion (illustrative): {TGT['name']} ({TGT['code']}) trades ~{TGT['current_ev_ebitda']:.1f}x EV/EBITDA vs ~{TGT['sector_mult']:.1f}x "
 f"peer median. At a {int(DEBT['premium']*100)}% premium the implied entry is ~{RES['entry_mult']:.1f}x, giving ~{RES['moic']:.2f}x MOIC / "
 f"~{RES['irr']*100:.0f}% base IRR; break-even premium ~{RES['break_even']*100:.0f}%. VERDICT: {VERDICT.upper()}. "
 f"Leverage is sized with credit discipline and stressed; figures are illustrative LBO assumptions on {TGT['code']}'s real financials."),
 italic=True,size=8,wrap=True,align='left')
da_.merge_cells('B20:F21'); da_.row_dimensions[20].height=40
freeze(da_,'A4')

# ============================================================= SOURCES / GLOSSARY
so = wb.create_sheet("Sources"); so.sheet_view.showGridLines=False
setcols(so,{'A':2,'B':30,'C':70})
title(so,'B2',"Sources & Glossary",span=2); navlink(so)
section(so,'B4',"Data sources (illustrative — replace with audited references)",span=2)
src=[(f"Price / 52-wk range ({TGT['code']})",f"ASX: {TGT['code']} via yfinance (pipeline) — price A${TGT['share_price']:.2f}; 52wk A${TGT['wk_low']:.2f}–{TGT['wk_high']:.2f}"),
 (f"Financials (rev/EBITDA/net debt, {TGT['code']})","Yahoo Finance fundamentals via yfinance (pipeline); reconcile to statutory accounts"),
 ("Peer multiple anchor","Median EV/EBITDA of the screen candidate pool (data/processed/company_scores.csv)"),
 ("Base rate","RBA F1.1 cash rate (pipeline, public)"),
 ("Senior margin / mezz pricing","Public leveraged-finance commentary (TLB +300–450bps; mezz ~11–14%)"),
 ("ASX universe","ASX listed-companies directory (1,838 cos) — data/processed/asx_universe.csv")]
r=5
for k,v in src:
    C(so,f'B{r}',k,align='left',size=9,bold=True); C(so,f'C{r}',v,align='left',size=9); r+=1
section(so,f'B{r+1}',"Glossary",span=2); r+=2
gl=[("EV","Enterprise value = equity value + net debt"),
 ("Entry / exit multiple","EV ÷ EBITDA paid at entry / received at exit"),
 ("CFADS","Cash flow available for debt service = EBITDA − tax − capex − ΔNWC"),
 ("Cash sweep","Surplus cash used to repay debt early, senior first (MIN waterfall)"),
 ("Leverage","Net debt ÷ EBITDA"),
 ("Interest coverage","EBITDA ÷ interest"),
 ("DSCR","CFADS ÷ (interest + mandatory amortisation)"),
 ("MOIC","Exit equity ÷ equity invested (× money)"),
 ("IRR","Annualised return on dated equity cash flows"),
 ("Break-even premium","Offer premium at which IRR = the target hurdle"),
 ("Value-creation bridge","Split of equity gain into EBITDA growth, multiple change, debt paydown, fees")]
for k,v in gl:
    C(so,f'B{r}',k,align='left',size=9,bold=True); C(so,f'C{r}',v,align='left',size=9,wrap=True); r+=1
freeze(so,'A4')

# ============================================================= patch Cover headline cells
C(cv,'C9',f"={REF['scen_name']}",font=GREEN,bold=True,align='left')
C(cv,'C19',f"={REF['irr']}",font=GREEN,bold=True,fmt=F_PX,align='left',fill=LIVE,border=B_all)
C(cv,'C20',f"={REF['moic']}",font=GREEN,bold=True,fmt=F_X,align='left',fill=LIVE,border=B_all)
C(cv,'C21',f"={REF['entry_mult']}",font=GREEN,bold=True,fmt=F_X,align='left',fill=LIVE,border=B_all)
C(cv,'C22',f"={REF['premium']}",font=GREEN,bold=True,fmt=F_PX,align='left',fill=LIVE,border=B_all)
C(cv,'C23',f"={REF['breakeven_prem']}",font=GREEN,bold=True,fmt=F_PX,align='left',fill=LIVE,border=B_all)
C(cv,'C24',f"={REF['entry_netlev']}",font=GREEN,bold=True,fmt=F_X,align='left',fill=LIVE,border=B_all)
C(cv,'C25',f"={REF['min_dscr']}",font=GREEN,bold=True,fmt=F_X,align='left',fill=LIVE,border=B_all)
C(cv,'C28',f"={REF['master']}",font=GREEN,bold=True,size=11,align='center',fill=LIVE,border=B_all)
cv.conditional_formatting.add('C28',CellIsRule(operator='equal',formula=['"OK"'],fill=PatternFill("solid",fgColor=CHKG)))
cv.conditional_formatting.add('C28',CellIsRule(operator='equal',formula=['"ERROR"'],fill=PatternFill("solid",fgColor=CHKR)))

# tab colours
colmap={"Cover":"000000","Contents":"808080","Change Log":"808080","Inputs":"1F77B4","Timeline":"9DC3E6",
 "Scenarios":"7030A0","Entry":"ED7D31","Operating_Model":"FFFFFF","Debt_Schedule":"FFFFFF","Credit_Metrics":"FFFFFF",
 "Returns":"70AD47","Sensitivity":"FFC000","Checks":"C00000","Dashboard":"548235","Sources":"808080"}
for nm,cl_ in colmap.items():
    wb[nm].sheet_properties.tabColor=cl_

wb.save(OUT)
print("saved",OUT)
print("checks:",REF['nchecks'])

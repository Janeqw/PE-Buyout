"""Headless self-check of the Excel LBO model: recalculate all formulas across all four
scenarios via the `formulas` engine, confirm the master check = OK and zero error cells.
Run: python verify_model.py
"""
import sys, warnings, logging
warnings.filterwarnings("ignore"); logging.disable(logging.WARNING)
import formulas

FN = "model/ASX_TakePrivate_LBO_v1.0.xlsx"
BK = "ASX_TakePrivate_LBO_v1.0.xlsx"
SW = f"'[{BK}]SCENARIOS'!D4"
ERR = ("#REF!", "#DIV/0!", "#VALUE!", "#NAME?", "#N/A", "#NUM!", "#NULL!")

def cell(sol, sheet, addr):
    v = sol[f"'[{BK}]{sheet.upper()}'!{addr}"].value
    try: return v[0, 0]
    except Exception: return v

def main():
    xl = formulas.ExcelModel().loads(FN).finish()
    bad = 0
    for sw in (1, 2, 3, 4):
        sol = xl.calculate(inputs={SW: sw})
        for k, v in sol.items():
            if BK in k:
                try:
                    if any(t in str(v.value) for t in ERR): bad += 1
                except Exception: pass
    sol = xl.calculate(inputs={SW: 1})
    master = cell(sol, "CHECKS", "D19")
    irr = cell(sol, "RETURNS", "D19"); moic = cell(sol, "RETURNS", "D18")
    be = cell(sol, "SENSITIVITY", "D18")
    print(f"master_check = {master} | error_cells = {bad}")
    print(f"base IRR = {float(irr)*100:.1f}%  MOIC = {float(moic):.2f}x  break-even premium = {float(be)*100:.1f}%")
    ok = (str(master) == "OK" and bad == 0)
    print("VERIFY: PASS" if ok else "VERIFY: FAIL")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()

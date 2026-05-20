
"""Import XLSX/XLSM source workbooks from /source into CSV/JSON data folders.
Run from repo root: python scripts/import_excel_to_csv.py
"""
from pathlib import Path
from openpyxl import load_workbook
import csv, json, shutil

ROOT = Path(__file__).resolve().parents[1]

def clean_row(row):
    vals = list(row)
    while vals and (vals[-1] is None or vals[-1] == ''):
        vals.pop()
    return vals

def export_sheet(wb, sheet_name, out_csv):
    ws = wb[sheet_name]
    rows = [clean_row(r) for r in ws.iter_rows(values_only=True)]
    rows = [r for r in rows if any(v not in (None, '') for v in r)]
    if not rows:
        return []
    out_csv.parent.mkdir(parents=True, exist_ok=True)
    with out_csv.open('w', newline='', encoding='utf-8') as f:
        csv.writer(f).writerows(rows)
    return rows

def rows_to_dicts(rows):
    if not rows: return []
    header = [str(h).strip() if h is not None else f'col_{i+1}' for i,h in enumerate(rows[0])]
    return [{header[i]: (row[i] if i < len(row) else None) for i in range(len(header))} for row in rows[1:]]

def write_json(obj, path):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2, default=str), encoding='utf-8')

cukr = ROOT/'source'/'cukr_bot_content.xlsm'
pay = ROOT/'source'/'oplaty_bot_google_sheets_normalized.xlsm'
tpl = ROOT/'source'/'cukr_bot_database_template.xlsx'

if cukr.exists():
    wb = load_workbook(cukr, data_only=True, keep_vba=True)
    bundle = {}
    for s in ['bot_texts','bot_menus','bot_buttons']:
        rows = export_sheet(wb, s, ROOT/f'data/content/cukr/{s}.csv')
        bundle[s] = rows_to_dicts(rows)
    write_json(bundle, ROOT/'data/content/cukr/content_bundle.json')

if pay.exists():
    wb = load_workbook(pay, data_only=True, keep_vba=True)
    bundle = {}
    for s in ['voivodeships','payment_types','accounts','payment_routes','missing_data','source_flat_clean']:
        rows = export_sheet(wb, s, ROOT/f'data/payments/{s}.csv')
        bundle[s] = rows_to_dicts(rows)
    write_json(bundle, ROOT/'data/payments/payments_bundle.json')

if tpl.exists():
    wb = load_workbook(tpl, data_only=True)
    for s in wb.sheetnames:
        export_sheet(wb, s, ROOT/f'data/content/cukr/template_{s}.csv')

print('Import complete.')

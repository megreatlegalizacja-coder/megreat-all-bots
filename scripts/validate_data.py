
from pathlib import Path
import csv, sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    'data/content/cukr/bot_texts.csv',
    'data/content/cukr/bot_menus.csv',
    'data/content/cukr/bot_buttons.csv',
    'data/payments/voivodeships.csv',
    'data/payments/payment_types.csv',
    'data/payments/accounts.csv',
    'data/payments/payment_routes.csv',
    'data/bots/bots_config.json',
    'data/redirects/bot_redirects.json',
]

errors = []
for rel in REQUIRED:
    p = ROOT/rel
    if not p.exists() or p.stat().st_size == 0:
        errors.append(f'Missing or empty: {rel}')

def read_csv(rel):
    with (ROOT/rel).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))

if not errors:
    texts = read_csv('data/content/cukr/bot_texts.csv')
    menus = read_csv('data/content/cukr/bot_menus.csv')
    buttons = read_csv('data/content/cukr/bot_buttons.csv')
    text_keys = {r.get('key') for r in texts}
    menu_ids = {r.get('menu_id') for r in menus}
    if 'main' not in menu_ids:
        errors.append('bot_menus.csv: missing main menu')
    for m in menus:
        if m.get('title_key') and m.get('title_key') not in text_keys:
            errors.append(f"Missing text key for menu {m.get('menu_id')}: {m.get('title_key')}")
    for b in buttons:
        if b.get('target_menu') and b.get('action') in ('menu','content') and b.get('target_menu') not in menu_ids:
            errors.append(f"Button {b.get('button_key')} points to missing menu {b.get('target_menu')}")
        if b.get('content_key') and b.get('content_key') not in text_keys:
            errors.append(f"Button {b.get('button_key')} points to missing content_key {b.get('content_key')}")

if errors:
    print('VALIDATION FAILED')
    for e in errors:
        print('-', e)
    sys.exit(1)
print('VALIDATION OK')

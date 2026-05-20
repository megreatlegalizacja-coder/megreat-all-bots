
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"

def read_csv_dicts(path):
    path = Path(path)
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

def load_content(namespace="cukr"):
    base = DATA / "content" / namespace
    return {
        "texts": read_csv_dicts(base / "bot_texts.csv"),
        "menus": read_csv_dicts(base / "bot_menus.csv"),
        "buttons": read_csv_dicts(base / "bot_buttons.csv"),
    }

def load_payments():
    base = DATA / "payments"
    return {
        "voivodeships": read_csv_dicts(base / "voivodeships.csv"),
        "payment_types": read_csv_dicts(base / "payment_types.csv"),
        "accounts": read_csv_dicts(base / "accounts.csv"),
        "payment_routes": read_csv_dicts(base / "payment_routes.csv"),
    }

def load_redirects():
    return json.loads((DATA / "redirects" / "bot_redirects.json").read_text(encoding="utf-8"))

def text_value(key, lang="pl", namespace="cukr"):
    texts = load_content(namespace)["texts"]
    for row in texts:
        if row.get("key") == key:
            return row.get(lang) or row.get("pl") or key
    return key

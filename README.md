
# MeGreat Bots Shared Data Repository

Wspólne repozytorium danych dla botów Telegram MeGreat.

## Co jest w repo

```text
data/
  content/cukr/        Treści, menu i przyciski kursu/bota Karta CUKR
  payments/            Wspólna baza opłat: województwa, konta, trasy płatności
  bots/                Konfiguracja botów
  redirects/           Linki/przekierowania między botami
  media/               Lista screenshotów, obrazków i video do dodania
bots/
  shared/              Wspólny loader danych CSV/JSON
  karta_cukr_bot/      Szkielet bota Karta CUKR
  megreat_help_bot/    Placeholder głównego bota MeGreat Help
scripts/
  import_excel_to_csv.py
  validate_data.py
source/
  Oryginalne pliki Excel z Google Sheets
```

## Jak dodać do GitHub

1. Utwórz nowe repo, np. `megreat-bots-data`.
2. Rozpakuj ZIP lokalnie.
3. Wrzuć całą zawartość do repo przez GitHub: `Add file -> Upload files`.
4. Kliknij `Commit changes`.

## Jak odświeżyć dane z Excel/Google Sheets

Wymień pliki w folderze `source/`, potem uruchom:

```bash
pip install -r requirements.txt
python scripts/import_excel_to_csv.py
python scripts/validate_data.py
```

## Render

Każdy bot może mieć własny Background Worker, ale korzystać z tego samego repo.

Dla `karta_cukr_bot`:

```text
Build Command: pip install -r requirements.txt
Start Command: python -m bots.karta_cukr_bot.bot
```

Environment:

```text
BOT_TOKEN=token konkretnego bota
PYTHON_VERSION=3.11.9
```

## Przekierowania między botami

Edytuj:

```text
data/redirects/bot_redirects.json
```

i wpisz prawdziwe linki Telegram:

```text
https://t.me/NAZWA_BOTA
```

## Media: screeny MOS / Profil Zaufany / video

Lista miejsc na multimedia jest w:

```text
data/media/media_assets.csv
```

Pliki można trzymać w osobnym folderze Drive, GitHub albo jako publiczne linki.


# Instrukcja dodania projektu na GitHub i Render

## 1. GitHub

1. Wejdź na GitHub.
2. Kliknij `New repository`.
3. Nazwa: `megreat-bots-data`.
4. Utwórz repo.
5. Rozpakuj ten ZIP.
6. W GitHub kliknij `Add file -> Upload files`.
7. Wrzuć wszystkie pliki i foldery z rozpakowanego ZIP.
8. Kliknij `Commit changes`.

## 2. Render dla bota Karta CUKR

1. Render -> New + -> Background Worker.
2. Połącz repo `megreat-bots-data`.
3. Build Command:
   `pip install -r requirements.txt`
4. Start Command:
   `python -m bots.karta_cukr_bot.bot`
5. Environment:
   - `BOT_TOKEN` = token bota Karta CUKR
   - `PYTHON_VERSION` = `3.11.9`
6. Deploy.

## 3. Jeżeli bot nie działa

Sprawdź logi Render:
- jeśli jest `Conflict`, ten sam token działa w innym service;
- jeśli jest `python3.14`, brakuje `PYTHON_VERSION=3.11.9` albo nie wyczyszczono cache;
- jeśli brakuje danych, uruchom `python scripts/validate_data.py`.

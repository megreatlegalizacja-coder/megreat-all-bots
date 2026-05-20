
"""Telegram bot skeleton using shared GitHub data files.
Copy or adapt this file for each bot. It reads content from /data.
"""
import os
from telegram import Update, ReplyKeyboardMarkup
from telegram.constants import ParseMode
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
from bots.shared.data_loader import load_content, text_value, load_redirects

print(update.effective_chat.id)

BOT_TOKEN = os.getenv("KARTA_CUKR_BOT_TOKEN") or os.getenv("BOT_TOKEN")
NAMESPACE = "cukr"
LANG_BUTTONS = {"🇵🇱 Polski": "pl", "🇺🇦 Українська": "ua"}

def keyboard(labels, row_size=1):
    rows, row = [], []
    for label in labels:
        row.append(label)
        if len(row) == row_size:
            rows.append(row); row = []
    if row: rows.append(row)
    return ReplyKeyboardMarkup(rows, resize_keyboard=True)

def get_lang(context):
    return context.user_data.get("lang", "pl")

def menu_buttons(menu_id, lang):
    buttons = load_content(NAMESPACE)["buttons"]
    rows = [b for b in buttons if b.get("menu_id") == menu_id]
    rows.sort(key=lambda b: float(b.get("order") or 9999))
    return rows

def menu_keyboard(menu_id, lang):
    labels = [(b.get(f"label_{lang}") or b.get("label_pl") or b.get("button_key")) for b in menu_buttons(menu_id, lang)]
    return keyboard(labels, 1)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    context.user_data["step"] = "language"
    await update.message.reply_text("Wybierz język / Оберіть мову:", reply_markup=keyboard(list(LANG_BUTTONS.keys())))

async def show_menu(update, context, menu_id="main"):
    lang = get_lang(context)
    content = load_content(NAMESPACE)
    title_key = "main_welcome"
    for row in content["menus"]:
        if row.get("menu_id") == menu_id:
            title_key = row.get("title_key") or title_key
            break
    context.user_data["current_menu"] = menu_id
    context.user_data["step"] = "menu"
    await update.message.reply_text(
        text_value(title_key, lang, NAMESPACE),
        parse_mode=ParseMode.HTML,
        reply_markup=menu_keyboard(menu_id, lang),
        disable_web_page_preview=True,
    )

async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (update.message.text or "").strip()
    step = context.user_data.get("step", "language")
    if step == "language":
        if text not in LANG_BUTTONS:
            await update.message.reply_text("Wybierz język z przycisków / Оберіть мову з кнопок.")
            return
        context.user_data["lang"] = LANG_BUTTONS[text]
        await show_menu(update, context, "main")
        return

    lang = get_lang(context)
    current = context.user_data.get("current_menu", "main")
    for b in menu_buttons(current, lang):
        label = b.get(f"label_{lang}") or b.get("label_pl")
        if label == text:
            action = b.get("action")
            if action == "menu":
                await show_menu(update, context, b.get("target_menu") or "main")
                return
            if action == "content":
                content_key = b.get("content_key") or b.get("target_menu") or "main_welcome"
                target_menu = b.get("target_menu") or current
                context.user_data["current_menu"] = target_menu
                await update.message.reply_text(
                    text_value(content_key, lang, NAMESPACE),
                    parse_mode=ParseMode.HTML,
                    reply_markup=menu_keyboard(target_menu, lang),
                    disable_web_page_preview=True,
                )
                return
            if action == "redirect":
                redirects = load_redirects()
                url = next((r["telegram_url"] for r in redirects if r.get("button_key") == b.get("button_key")), None)
                await update.message.reply_text(url or "Link zostanie dodany później.")
                return
    await show_menu(update, context, current)

def main():
    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN missing")
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, message_handler))
    print("Karta CUKR bot works.")
    app.run_polling()

if __name__ == "__main__":
    main()

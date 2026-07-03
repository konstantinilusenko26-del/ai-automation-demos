"""
Demo: AI-style FAQ + Lead Capture Telegram Bot
Portfolio piece — a customer-support assistant that answers FAQs,
captures leads, and hands off to a human.

Stack: Python + python-telegram-bot (official Bot API).
Run:  pip install python-telegram-bot==21.9
      set BOT_TOKEN=...   (from @BotFather)
      python bot.py

What it demonstrates:
- Command + button UX
- Simple intent matching over an editable FAQ (easy for non-tech client to update)
- Lead capture flow (name -> contact) saved to leads.csv
- Human handoff ("talk to a person")
"""
from __future__ import annotations
import csv
import os
from datetime import datetime, timezone

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup
from telegram.ext import (Application, CommandHandler, MessageHandler,
                          CallbackQueryHandler, ContextTypes, filters)

# --- Editable knowledge base (a client can update this without code) ---
FAQ = {
    "pricing": "Our plans start at $29/mo. Setup is free and takes ~30 minutes.",
    "hours": "We're online Mon–Fri, 9:00–18:00. The bot answers 24/7.",
    "contact": "Email us at hello@example.com or leave your contact here — we'll reach out.",
    "trial": "Yes! There's a 14-day free trial, no card required.",
}
KEYWORDS = {
    "price": "pricing", "cost": "pricing", "plan": "pricing",
    "hour": "hours", "open": "hours", "time": "hours",
    "email": "contact", "reach": "contact", "support": "contact",
    "trial": "trial", "free": "trial", "demo": "trial",
}
LEADS_FILE = "leads.csv"


def _menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("💲 Pricing", callback_data="pricing"),
         InlineKeyboardButton("🕐 Hours", callback_data="hours")],
        [InlineKeyboardButton("🎁 Free trial", callback_data="trial"),
         InlineKeyboardButton("📞 Talk to a human", callback_data="lead")],
    ])


async def start(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Hi! I'm the FlowDesk assistant. Ask me anything, or pick an option:",
        reply_markup=_menu())


async def on_button(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    if q.data == "lead":
        ctx.user_data["capturing"] = "name"
        await q.message.reply_text("Sure! What's your name?")
        return
    await q.message.reply_text(FAQ.get(q.data, "Let me connect you to a human."),
                               reply_markup=_menu())


async def on_text(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    # Lead capture flow
    step = ctx.user_data.get("capturing")
    if step == "name":
        ctx.user_data["lead_name"] = update.message.text.strip()
        ctx.user_data["capturing"] = "contact"
        await update.message.reply_text("Great. What's the best email or phone to reach you?")
        return
    if step == "contact":
        _save_lead(ctx.user_data.get("lead_name", ""), update.message.text.strip(),
                   update.effective_user.username or "")
        ctx.user_data.clear()
        await update.message.reply_text(
            "✅ Thanks! A human will contact you soon.", reply_markup=_menu())
        return

    # Simple FAQ intent match
    text = update.message.text.lower()
    for kw, key in KEYWORDS.items():
        if kw in text:
            await update.message.reply_text(FAQ[key], reply_markup=_menu())
            return
    await update.message.reply_text(
        "I'm not sure about that one. Want to talk to a human?", reply_markup=_menu())


def _save_lead(name: str, contact: str, username: str):
    new = not os.path.exists(LEADS_FILE)
    with open(LEADS_FILE, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["timestamp", "name", "contact", "telegram"])
        w.writerow([datetime.now(timezone.utc).isoformat(), name, contact, username])


def main():
    token = os.environ.get("BOT_TOKEN")
    if not token:
        raise SystemExit("Set BOT_TOKEN env var (from @BotFather).")
    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(on_button))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, on_text))
    print("Bot running…")
    app.run_polling()


if __name__ == "__main__":
    main()

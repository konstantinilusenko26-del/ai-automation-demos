# Telegram FAQ + Lead-Capture Bot

A customer-support bot that answers FAQs 24/7, captures leads (name + contact saved
automatically to `leads.csv`), and hands off to a human on request. The knowledge base is a
simple editable list — a non-technical client can update answers without touching code.

## Features
- Command + inline-button UX (`/start`, Pricing / Hours / Free trial / Talk to a human)
- Lightweight intent matching over an editable FAQ
- Lead capture flow (name → contact) saved to CSV
- Human-handoff path
- Easily upgradable to GPT/Claude answers or a website widget

## Stack
Python · [python-telegram-bot](https://python-telegram-bot.org/) (official Bot API)

## Run
```bash
pip install -r requirements.txt
export BOT_TOKEN=...        # from @BotFather  (Windows: set BOT_TOKEN=...)
python bot.py
```

## Customize
Edit the `FAQ` and `KEYWORDS` dictionaries at the top of `bot.py` — no other code changes needed.

> Portfolio demo. No real customer data included.

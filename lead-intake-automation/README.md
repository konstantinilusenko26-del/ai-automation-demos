# Lead Intake Automation (demo)

A no-manual-work pipeline: whenever a new lead submits your form, it's instantly
saved, your team is notified, and the lead gets a friendly auto-reply.

## Flow
```
New lead (webhook / form)
        │
   Has email? ──no──▶ (ignored)
        │ yes
        ├──▶ Save to Google Sheets (Leads tab)
        ├──▶ Notify Slack (#leads)
        └──▶ Auto-reply email to the lead
```

## Tech
- **n8n** (self-hostable automation) — `lead_intake_workflow.json` (import-ready)
- Google Sheets, Slack, SMTP email
- Works the same in **Make (Integromat)** or **Zapier** on request

## Setup (5 steps)
1. Import `lead_intake_workflow.json` into n8n.
2. Connect Google Sheets, Slack, and email credentials.
3. Set your Sheet ID and Slack channel.
4. Point your website form / Typeform to the webhook URL.
5. Activate. Done — leads now flow automatically.

## Business value
- Zero missed leads, instant response (higher conversion).
- ~5–8 hours/week saved vs. manual copy-paste.
- Fully owned by the client, easy to extend (add CRM, WhatsApp, AI scoring).

> Portfolio/demo build. No real client data. Replace placeholders before production.

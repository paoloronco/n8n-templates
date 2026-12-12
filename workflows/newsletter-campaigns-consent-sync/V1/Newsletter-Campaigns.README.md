## Quick overview

Run newsletter campaigns and lifecycle messages from Notion with SMTP, canonical consent checks and human approval. A private n8n chat handles previews, testing and approval. Optional OpenAI drafting creates multilingual copy for review.

## How it works

1. Load settings, contacts, rules, templates, campaigns and delivery history from Notion.
2. Select eligible recipients using consent, audience segments, timing, frequency limits and delivery caps.
3. Preview the audience and require human chat approval for subscriber sends. Manual TEST is restricted to the configured consented test recipient.
4. Check canonical consent, reserve each delivery in Notion and recheck consent immediately before sending.
5. Send the HTML email through SMTP with its unsubscribe link. Record confirmed acceptance, update marketing history and complete the LIVE campaign when appropriate.
6. Return verified results to the requesting chat. Optional AI generation saves review-only drafts; it cannot approve subscriber sends.

## Setup

1. Download the [configuration files](https://github.com/paoloronco/n8n-templates/tree/main/workflows/newsletter-campaigns-consent-sync/V1), including both workflow JSONs, `configure.py` and `config.example.json`. Follow [SETUP-GUIDE.md](SETUP-GUIDE.md).
2. Create Campaigns, Settings, Contacts, Deliveries, Rules and Templates using [NOTION-SETUP.md](NOTION-SETUP.md).
3. Copy `config.example.json` to `config.json`, fill its values and run `python configure.py config.json --out configured` with Python 3. Import the generated Campaigns workflow into n8n.
4. Connect Notion, SMTP and HTTP Header Auth credentials. Connect OpenAI only if using AI drafting. Keep the workflow inactive during configuration.
5. Supply a consent backend and public unsubscribe endpoint matching [API-CONTRACT.md](API-CONTRACT.md). Configure sender details, branding, caps, timezone, send window and the consented test recipient.
6. Begin in PREVIEW, then manually test one recipient in TEST. Verify destination results and relevant failures with your backend and SMTP provider before enabling LIVE.

## Customization

- Change sender, branding, HTML layout, segments, lifecycle rules and campaign templates.
- Adjust delivery caps, schedule, send window and timezone consistently.
- Configure the optional AI model, prompts and languages. Review every generated draft before approval.

## Requirements

- n8n supporting the exported Notion, SMTP, HTTP, Code and LangChain chat/AI node versions.
- Six configured Notion data sources with the documented schema, SMTP access and Header Auth for the consent API.
- A compatible canonical consent backend and public unsubscribe endpoint. The implementation is external and is not included in the JSON or configuration package.
- Python 3 for the supplied configurator; OpenAI credentials only for optional drafting.

## Additional info

- Modes: PAUSED, PREVIEW, TEST and LIVE. Scheduled TEST runs do not send.
- Run one dispatcher per shared delivery ledger. Notion reservations are verified writes, not atomic locks across overlapping executions.
- Reconcile uncertain SMTP deliveries before retrying; an ambiguous acceptance must not trigger an automatic resend.
- This workflow can run alongside [Newsletter Consent Sync](Newsletter-Consent-Sync.README.md).
- The main horizontal sections are retained, with local adjustments to the chat entry, shared result lane and return spacing. Existing node IDs and operational definitions are unchanged. A native No Operation node, `Return TEST`, routes the TEST return below the labels without changing its destination or data. The main note includes setup links and requirements; all section notes remain gray and under 50 words.
- This revision passed structural, syntax, anonymization and canvas checks. Complete backend/SMTP acceptance and subscriber deliveries were not performed during this revision.

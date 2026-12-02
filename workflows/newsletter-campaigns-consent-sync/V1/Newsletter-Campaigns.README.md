# Newsletter Campaigns

### How it works
Run newsletter and lifecycle campaigns from Notion through SMTP. The dispatcher checks consent, timing, frequency caps and delivery history, freezes the approved audience, rechecks canonical consent and records confirmed delivery. A private operator chat supports previews and explicit human approval. Optional OpenAI drafting creates multilingual copy for review; generated content cannot authorize subscriber sends.

### Setup
1. Use the accompanying configuration package: fill `config.json` from `config.example.json`, run `python configure.py config.json --out configured`, then import both configured newsletter workflows.
2. Create and share the six Notion data sources described in the setup guide. Configure their IDs, branding, sender, timezone, lifecycle rules and delivery caps. Connect Notion and SMTP credentials; connect OpenAI only for AI drafting.
3. Provide a compatible canonical consent API and public unsubscribe endpoint. The required backend is documented but not included. Pair this template with Newsletter Consent Sync.
4. Create one Settings row. Begin in PREVIEW, then run a manual TEST with one consented address. Inspect the recipient, message, ledger and approval paths before enabling LIVE and the hourly schedule.
5. Use one dispatcher: Notion claims are not atomic. Reconcile uncertain SMTP acceptance before retrying. Generic backend/provider acceptance tests remain unperformed.

### Customization
Edit reviewed copy, translations, templates, approved CTA origins, audiences and schedules without bypassing consent or approval checks.

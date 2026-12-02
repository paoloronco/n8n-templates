# Newsletter Campaigns and Consent Sync

## Quick overview
Two coordinated n8n templates for reviewed newsletter delivery and consent synchronization. Manage campaigns in Notion, send through SMTP, synchronize Firestore contacts and process unsubscribe requests and permanent bounces. Branding, domains and account references are configurable.

## How it works
- Newsletter Campaigns selects recipients, freezes approved audiences, rechecks consent, sends through SMTP and records delivery outcomes.
- Newsletter Consent Sync projects authenticated events and Firestore state into Notion, handles revocation and account cleanup, and matches permanent bounces from two IMAP sources.
- Optional AI drafting creates review-only copy in six languages; optional Resend callbacks handle provider suppression events.

## Setup
- Copy `config.example.json` to `config.json`; set branding, domains, addresses, Notion data source IDs and Firestore collections.
- Run `python configure.py config.json --out configured`; import both resulting workflows.
- Connect credentials and check workflow settings. File import may reset settings or automatically select existing credentials.
- Connect a compatible consent backend; verify authenticated events and the public unsubscribe flow.
- Start with one Notion Settings record in PREVIEW, then manually TEST one consented contact before LIVE.

## Requirements
- Compatible n8n nodes, six Notion data sources, Firestore, SMTP, IMAP and authenticated webhook credentials.
- A canonical consent API backend is required and not included. `API-CONTRACT.md` defines its integration contract.
- OpenAI is needed only for drafting. The optional Resend branch requires `n8n-nodes-resend` and credentials; configure or remove unused branches.
- Python 3 runs the included configuration script.

## Customization
- Configure brand name, logo, CTA origins, sender, reply address and optional BCC archive.
- Customize reviewed content, translations, lifecycle rules, recipient caps and timezone in Notion.
- Adapt Firestore account, page, activity and subscription-plan mappings for your application.
- Replace the generic envelope with a hosted logo from an allowed HTTPS origin.

## Additional info
- `Newsletter-Campaigns.README.md` and `Newsletter-Consent-Sync.README.md` are the canonical individual descriptions for GitHub, Gumroad and n8n Creators. Each is identical to its workflow's main note.
- `SETUP-GUIDE.md` preserves the full technical guide. `NOTION-SETUP.md`, `FIRESTORE-MAPPING.md` and `API-CONTRACT.md` describe the integration requirements.
- Run one dispatcher for a shared ledger: Notion claims are not atomic. Reconcile uncertain SMTP acceptance before retrying.
- Both templates are inactive. Local/runtime checks do not replace backend/provider acceptance tests, which remain unperformed.

# Native newsletter campaigns and consent

## Quick overview

Two inactive n8n workflows run newsletter campaigns, consent checks, unsubscribe pages and bounce recovery. Notion stores campaigns, contacts, settings, templates, rules, deliveries and consent events. SMTP sends mail. No custom consent backend, local worker, filesystem access or configuration script is required by the imported workflows.

| File | Purpose |
| --- | --- |
| `Newsletter-Campaigns.json` | Campaign selection, lifecycle emails, native human approval, optional AI drafts, SMTP and delivery accounting |
| `Newsletter-Consent-Sync.json` | Workspace setup, authenticated contact events, unsubscribe confirmation, contact projections, erasure and IMAP bounce recovery |

## How it works

1. Campaigns reads Notion settings and selects eligible recipients. PAUSED stops processing, PREVIEW stops before SMTP, and TEST permits one configured recipient during a manual execution.
2. Native Crypto generates a random 64-character hexadecimal unsubscribe token. A delivery reservation persists the token and its original contact, email and consent timestamp.
3. Before SMTP, the workflow rereads contacts, consent events, delivery ownership and settings. Revoked consent, changed identity or generation, ambiguous data and duplicate observed reservations block the send.
4. Confirmed SMTP acceptance is recorded. An uncertain result stays claimed and requires reconciliation; it is never automatically retried.
5. Consent Sync appends authenticated consent events before updating the readable Contacts projection. GET displays a confirmation form; only a confirmed POST can record a revocation bound to the original delivery generation.
6. IMAP recovery correlates permanent delivery reports with the original delivery and persists pending work before recording its revocation. Deletion events scrub marketing data while retaining replay-protection tombstones.

## Setup

Follow [SETUP-GUIDE.md](SETUP-GUIDE.md). Import into new inactive workflows. Configure Notion access to a dedicated empty parent page, edit the central `Workflow configuration` object in Consent Sync, and run its `Initialize Notion workspace` branch. Copy the resulting configuration object into the same node in both workflows. The initializer creates or extends seven sources and seeds one PAUSED settings row.

Connect credentials in the imported workflows. Remove optional triggers and AI branches you do not use before activation. Review [MIGRATION.md](MIGRATION.md) before connecting existing data.

## Customization

Set branding, sender and reply-to addresses, allowed CTA origins and the public unsubscribe URL in the central configuration. Manage audience segments, templates, schedules, send limits and campaign approval in Notion. Keep one dispatcher for each delivery ledger.

## Requirements

- Tested in n8n **3.5.6**. The JSON uses bundled Code v2, Edit Fields v3.4, Switch v3.2, Crypto v1, HTTP Request v4.2 and Notion v3. Older versions without Notion data sources or multi-method webhooks are unsupported.
- A Notion integration with read, insert and update access to the dedicated workspace. HTTP Request nodes use the existing Notion credential type and API version `2025-09-03`.
- SMTP credentials for Campaigns. IMAP is needed only for mailbox bounce recovery. OpenAI is needed only for optional drafting. Header Auth is needed if the contact-events webhook is used.
- A public HTTPS n8n production webhook URL for unsubscribe links. Never use a `/webhook-test/` URL in mail.

## Additional info

Notion and SMTP do not provide a shared transaction. The final reread narrows the consent race but cannot cancel a message after SMTP has accepted it, and Notion reservations do not create a global atomic lock. Run one dispatcher, avoid overlapping manual sends and reconcile uncertain SMTP outcomes before any retry.

The original Firestore-specific input and community Resend trigger are replaced by native authenticated contact events and Notion projections. SMTP/IMAP recovery remains. External event producers may call the n8n webhook; implementing a separate consensus or unsubscribe API is unnecessary. See the migration guide for old token and deletion boundaries.

`notion-schema.json` documents the exact property names and types. `config.example.json` is the editable configuration object, not a script. No Python, Bun, Node.js CLI, community node or machine-level dependency is required to run the imported workflows.

Native Notion nodes handle reads, consent-event writes, settings creation and contact timestamps. Eight authenticated Notion HTTP nodes remain: five preserve variable-length rich-text arrays for delivery/campaign data; three handle database creation, additive schema updates and atomic scrub-plus-archive. Notion v3's native property editor accepts only a single text string and cannot represent those arrays. There are no HTTP calls to a custom backend.

# Run newsletter campaigns with Notion, SMTP and human approval

## Quick overview

Run scheduled campaigns and lifecycle emails from Notion through SMTP. Native chat approval protects LIVE chat sends; OpenAI drafting is optional. Pair this workflow with [Consent Sync](Newsletter-Consent-Sync.json) for setup, authenticated contact updates, unsubscribe confirmation and bounce recovery.

## How it works

1. Read settings, contacts, campaigns, templates, rules and the delivery ledger from Notion.
2. Select eligible, consented recipients under PAUSED, PREVIEW, TEST or LIVE controls.
3. Generate a native random unsubscribe capability and persist its contact, email and original consent timestamp with the delivery reservation.
4. Recheck current contact identity, recorded revocations, reservation ownership and send mode before SMTP.
5. Record confirmed acceptance. Leave uncertain SMTP outcomes claimed for manual reconciliation; never automatically resend them.

## Setup

Import both JSONs into empty, inactive workflows. Follow [SETUP-GUIDE.md](SETUP-GUIDE.md) to initialize seven Notion sources and copy the resulting central configuration into both workflows. Select Notion and SMTP credentials, set an authorized sender and reply-to address, and activate the configured Consent Sync unsubscribe endpoint before any LIVE newsletter. Start with the one-recipient example in the guide.

## Customization

Edit branding, allowed CTA origins and sender settings in Workflow configuration. Manage content, approved templates, segments, schedules and send limits in Notion. Keep private chat access restricted. Remove optional AI or lifecycle branches you do not use before activation.

## Requirements

- Tested n8n 3.5.6 with bundled Notion v3, SMTP, Code and Crypto nodes.
- Notion integration with read, insert and update access; SMTP credentials.
- Companion Consent Sync and a public HTTPS production webhook URL for unsubscribe links.
- OpenAI credentials only for AI drafting. No local worker, custom consent API, Python script or community node is required.

## Additional info

Use one dispatcher per ledger and avoid concurrent manual sends. Notion and SMTP cannot provide an atomic transaction; acceptance by SMTP cannot be recalled by a later consent change. Five Notion HTTP nodes preserve variable-length rich-text arrays that the native v3 property editor cannot represent. See [VALIDATION.md](VALIDATION.md) for performed checks and untested provider paths, and [MIGRATION.md](MIGRATION.md) before connecting existing data.

# Manage newsletter consent and unsubscribe with Notion and n8n

## Quick overview

Maintain newsletter contacts and consent in Notion using n8n webhooks, native scheduling and IMAP bounce recovery. The workflow includes a Notion workspace initializer and explicit unsubscribe confirmation. Use it with [Campaigns](Newsletter-Campaigns.json).

## How it works

1. Initialize or extend seven Notion sources and create one PAUSED settings row.
2. Validate authenticated contact events, stable event IDs and explicit consent timestamps.
3. Append consent history before updating contact projections. Conflicting events fail closed; deletion tombstones prevent resurrection.
4. Show a read-only GET confirmation form. A confirmed POST revokes only the consent generation bound to the persisted delivery token.
5. Correlate permanent IMAP delivery reports with the original delivery, preserve pending work and record bounce revocations.
6. Scrub marketing data for deletion while retaining replay-protection tombstones.

## Setup

Follow [SETUP-GUIDE.md](SETUP-GUIDE.md). Connect Notion to a dedicated empty parent page, edit Workflow configuration and run only Initialize Notion workspace. Copy its resulting configuration into both workflows. Select credentials for Notion and any enabled IMAP or Header Auth inputs. Remove unused mailbox triggers. Activate the correctly configured unsubscribe endpoint before Campaigns sends LIVE mail.

## Customization

Adjust branding and the public unsubscribe URL centrally. External signup systems may send the documented [contact-event payload](API-CONTRACT.md) directly to the authenticated n8n webhook. Map their fields to the native contract; no separate consent service is needed. Keep reconciliation schedules and only the mailbox sources you use.

## Requirements

- Tested n8n 3.5.6 with bundled Notion v3 and multi-method webhook support.
- Notion integration with read, insert and update access to the dedicated parent page.
- A public HTTPS production webhook URL; Header Auth for contact-event inputs.
- IMAP credentials only for enabled bounce mailboxes. SMTP belongs to the companion Campaigns workflow. No local worker, Python configurator, Firestore dependency or Resend community node is required.

## Additional info

Three authenticated Notion HTTP nodes remain for database creation, additive source-schema changes and atomic scrub-plus-archive, which are not covered by native operations. Consent events, settings creation, contact projections and supported reads use native Notion nodes. Original-generation links cannot revoke a later opt-in. Review [MIGRATION.md](MIGRATION.md) for old tokens and retained deletion tombstones; [VALIDATION.md](VALIDATION.md) distinguishes actual checks from provider tests not performed.

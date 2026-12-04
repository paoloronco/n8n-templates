# Newsletter Consent Sync

Automate newsletter contact synchronization, consent management, unsubscribe requests and email suppression across Firestore, Notion and email providers.

## How it works

- Receives authenticated subscription and account events through webhooks.
- Synchronizes contact profiles from Firestore to Notion every 6 hours.
- Validates incoming events and prevents duplicate or outdated updates.
- Processes unsubscribe requests and consent revocations.
- Removes associated marketing data upon account deletion.
- Handles permanent SMTP bounces through IMAP, with automatic recovery of pending revocations.
- Optionally processes Resend bounces, complaints and suppression events.

## Setup

1. Configure Notion, Google Cloud Firestore, IMAP and HTTP Header Auth credentials.
2. Use the configuration package to set project IDs, Notion data source IDs and backend URLs.
3. Configure the Firestore collections and required Notion data sources: Contacts, Deliveries and Campaigns.
4. Implement the required consent API contract.
5. Configure the optional Resend integration or remove its branch.
6. Test synchronization, unsubscribe requests and bounce handling before activation.

## Customization

- **Contact mapping:** Adapt Firestore fields and Notion properties.
- **Scheduling:** Adjust synchronization and bounce recovery intervals.
- **Branding:** Customize unsubscribe confirmation pages.
- **Integrations:** Adapt backend endpoints, IMAP mailboxes and email provider integrations.

## Additional info

Firestore remains the source of truth for marketing consent, while Notion maintains the synchronized contact directory.

Designed to work alongside Newsletter Campaigns. This workflow does not send marketing emails.

A compatible external consent backend is required and not included.

The optional Resend integration requires the `n8n-nodes-resend` community package.

Avoid overlapping synchronization processes and validate all consent revocation scenarios before production use.

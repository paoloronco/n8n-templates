# Newsletter Consent Sync

### How it works
Keep a Notion contact directory aligned with canonical newsletter consent in Firestore. Authenticated account events and scheduled reconciliation create or update contacts in order. Separate branches validate unsubscribe links, conditionally revoke historical consent, erase marketing data for verified account deletions and reconcile permanent delivery failures from two IMAP mailboxes. Optional Resend callbacks handle provider suppressions. This workflow does not send newsletter campaigns; pair it with Newsletter Campaigns.

### Setup
1. Use the accompanying configuration package. Fill `config.json` from its example and run `python configure.py config.json --out configured` before importing the configured files.
2. Set your Google Cloud project, Firestore collections, Notion data source IDs, public unsubscribe URL and webhook authentication. Adapt the supplied SaaS account, page and plan mappings to your records.
3. Connect Notion, Firestore and both required IMAP credentials. The optional Resend branch requires `n8n-nodes-resend` and provider credentials; configure or remove unused branches.
4. Implement the documented consent API contract. Its backend is required and is not included in this JSON.
5. Keep triggers inactive until account ordering, unsubscribe renewal, account cleanup and bounce recovery have been tested with your backend and providers. These live acceptance tests have not been performed for the generic template.

### Customization
Adjust reconciliation schedules and mappings while preserving canonical consent, event ordering and retry receipts.

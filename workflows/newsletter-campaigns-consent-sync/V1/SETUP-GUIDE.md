# Setup inside n8n

Tested with n8n 3.5.6 and its bundled Notion v3 nodes. No local worker, command-line tool, community node or custom API server is needed.

## 1. Import inactive workflows

Create two empty workflows and import the Campaigns and Consent Sync JSON files. Importing into a populated canvas appends nodes, so use empty canvases. Keep both unpublished/inactive during setup.

## 2. Configure Notion and one central object

Create a dedicated empty Notion parent page and connect your existing Notion integration to that page. Give the integration read, insert and update capabilities. Select that credential in every Notion node and in HTTP Request nodes using `Notion API` authentication. Do not copy integration tokens into Code or Edit Fields nodes.

Open `Workflow configuration` in Consent Sync. Its `config` field is an Object in Fixed mode containing editable JSON. Set `notion_parent_page_id`, branding and sender fields. `config.example.json` contains the same object. Set `sender_email` to an address authorized by your SMTP provider and `reply_to` to your monitored reply address; Campaigns uses these values directly and rejects the shipped example.com sender. Open `Newsletter unsubscribe`, copy its HTTPS production URL and set `public_unsubscribe_url` to that exact URL. The workflow path is `newsletter-unsubscribe-v2`. The initializer validates the configured URL without activating the webhook.

## 3. Initialize the workspace

Run only `Initialize Notion workspace`. It creates or retrieves these seven databases/data sources under the dedicated parent page: Campaigns, Settings, Contacts, Deliveries, Rules, Templates and ConsentEvents. It adds missing properties, refuses incompatible existing property types or ambiguous names, then ensures a single Settings row. Its initial mode is PAUSED.

Open `Workspace setup result`, copy its output `config` object, and replace the `config` object in `Workflow configuration` in both workflows. The resulting source IDs are data-source IDs, not database IDs. Do not edit IDs repeatedly in downstream nodes.

Use a dedicated parent to keep database names unique. The initializer preserves an existing Settings row and never changes its mode automatically. Reading child blocks uses the native node's paginated raw output.

## 4. Connect delivery and optional inputs

Select SMTP credentials in Campaigns. Select OpenAI credentials only if using AI drafting; otherwise remove the optional AI trigger and draft branch. Chat campaign sending uses n8n's native approval flow.

If receiving contact updates, select a Header Auth credential in `Contact events webhook`. Keep its secret in the credential store and in the authorized producer, never in the JSON export. Producers send stable event IDs and explicit timestamps. A minimal opt-in payload is:

```json
{
  "type": "newsletter_marketing_contact",
  "version": 1,
  "eventId": "signup:sample-contact:1",
  "action": "subscribed",
  "occurredAt": "2026-01-01T10:00:00.000Z",
  "contact": {"id": "sample-contact", "email": "reader@example.net", "locale": "en"},
  "consent": {"granted": true, "at": "2026-01-01T10:00:00.000Z", "source": "signup", "version": 1}
}
```

Supported actions are `subscribed`, `unsubscribed`, `updated`, `activity` and `deleted`. The same event ID must always represent the same event. A later opt-in requires a new consent timestamp. A deleted contact ID remains terminal; reuse a different ID for a genuinely new record.

For bounce recovery, select credentials on the IMAP triggers for mailboxes that receive delivery-status reports. Remove unused mailbox triggers before activating. The reconciliation and pending-bounce schedules are native n8n schedules; they do not call a local worker.

## 5. Prepare one safe test campaign

Use the exact schema in `notion-schema.json`. The initializer creates the columns; populate this minimal example manually in the dedicated test workspace. Replace the email with an inbox you control and consent to receiving the test. Use an actual ISO timestamp for the opt-in. The property names below are literal, including the Italian labels.

| Source | Property | Example value |
| --- | --- | --- |
| Contacts | ID contatto (title) | sample-contact |
| Contacts | Email | your controlled test inbox |
| Contacts | Lingua | en |
| Contacts | Consenso | checked |
| Contacts | Consenso il | explicit opt-in timestamp, e.g. 2026-01-01T10:00:00.000Z |
| Contacts | Creato il / Aggiornato il | the corresponding ISO timestamp |
| Contacts | Bloccato | unchecked |
| Templates | Modello (title) | Sample newsletter |
| Templates | Chiave modello | sample-newsletter |
| Templates | Lingua | en |
| Templates | Oggetto | Test newsletter |
| Templates | HTML | `<p>A message for the test inbox.</p>` |
| Templates | Approvato | checked |
| Templates | Link pulsante | an HTTPS page on your allowed CTA origin |
| Campaigns | Campagna (title) | Sample campaign |
| Campaigns | ID campagna | sample-campaign |
| Campaigns | Stato | draft |
| Campaigns | Oggetto / Testo email | Test newsletter / A message for the test inbox. |
| Campaigns | Modello | sample-newsletter |
| Campaigns | Segmento / Lingua | all / en |
| Campaigns | Link pulsante | the same allowed HTTPS page |
| Campaigns | Massimo destinatari / Invii per esecuzione | 1 / 1 |
| Settings | Campagna di prova | relation to Sample campaign, not its textual ID |
| Settings | Destinatario test | the same controlled, consented inbox |

Keep one Settings row. Leave Deliveries and ConsentEvents empty for a direct, explicitly consented test contact; the workflow creates the ledger entries. Leave Rules empty to avoid lifecycle candidates during the first test. New event-driven contacts can instead be created through the authenticated payload in step 4. Do not copy the synthetic timestamp as evidence of a real person's consent.

Begin with PAUSED, then PREVIEW to inspect audience selection without SMTP. TEST requires a manual run, one configured consented recipient and the configured test campaign. Inspect the Settings fields `Campagna di prova` and `Destinatario test`. Only move to LIVE after the intended audience and content are approved. Do not overlap dispatch executions.

For the private chat, `/test sample-campaign` requests the one-recipient test. `/invia sample-campaign` starts the native human-approval flow before a LIVE send. Keep chat access private. Scheduled dispatch reads campaigns with status `approved` or `sending` and their due date; do not mark a draft approved until its content and audience are reviewed. Optional AI generation reads campaigns in `idea` status and stores a `draft`; it does not approve sending.

Production unsubscribe links work only after Consent Sync is configured and activated. Activate that endpoint before delivering any live newsletter; imported drafts do not register production webhooks. A GET never withdraws consent. Its confirmation button makes the POST that records the revocation.

## 6. Operate the ledger

Do not delete or reset claimed deliveries to force another send. Reconcile ambiguous SMTP outcomes with the provider before changing their state. The event history is authoritative for recorded revocations, deletion and identity changes, even when a contact projection is stale. Keep execution-data retention appropriate for subscriber privacy; the exported workflows disable saved successful, failed and manual execution payloads.

Native Notion properties are stored as real parameter arrays with expressions on individual fields. Do not replace the entire property collection with an expression: the n8n importer can silently remove it. Rich-text-array, workspace-schema and scrub/archive operations deliberately retain authenticated HTTP requests. All execute inside n8n.

# Native n8n contact-event contract

There is no external consent backend to deploy. Authorized event producers POST JSON directly to the production URL of Contact events webhook using its Header Auth credential. The public unsubscribe endpoint uses its separate random delivery capability and confirmation form.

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

Never expose the Header Auth secret in a workflow export or a public browser form. An event producer is optional: directly managed Notion contacts still require explicit consent and a valid original timestamp. Native reconciliation and delivery checks run inside n8n.

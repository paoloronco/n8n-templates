# Canonical consent API contract

This is the integration contract required by the workflows. The API implementation is **not included**. Supply a compatible backend or implement an adapter against the authoritative subscription database before enabling delivery.

## Authenticated command endpoint

`POST marketing_api_url`, JSON request, with the n8n Header Auth credential. Respond with JSON and a non-success HTTP status for malformed or unauthorized commands. The workflow disables redirects. Never send this private credential to a public unsubscribe page.

### Check recipient

```json
{"version":1,"action":"check_recipient","contactId":"contact-1","email":"reader@example.net","consentAt":"2026-01-01T10:00:00.000Z"}
```

Successful response:

```json
{"contactId":"contact-1","email":"reader@example.net","consentAt":"2026-01-01T10:00:00.000Z","eligible":true,"unsubscribeUrl":"https://example.com/api/marketing/unsubscribe?token=aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"}
```

The example token is documentation data, never a token to deploy. Generate an unpredictable 32-byte token and return 64 lowercase hexadecimal characters. Bind it to contact ID, normalized email and the exact canonical consent timestamp. Return the same capability across both checks for an unchanged consent generation. Reject deleted, suppressed, opted-out or mismatched records. An ineligible response must still echo the requested identity and consent timestamp, with `eligible:false`; it must not assert a different eligible contact.

The workflow checks the recipient before claiming and again immediately before sending. Revocation or identity/consent changes between checks must prevent delivery.

### Revoke a consent generation

```json
{"version":1,"action":"revoke_consent","contactId":"contact-1","email":"reader@example.net","consentAt":"2026-01-01T10:00:00.000Z","eventId":"provider:unsubscribe:example-event","occurredAt":"2026-01-02T10:00:00.000Z","reason":"unsubscribe"}
```

Reasons produced by the workflow include `unsubscribe`, `bounce`, `complaint` and `suppressed`. Apply the change transactionally only to the matching identity and consent generation. Deduplicate event IDs and avoid revoking a newer opt-in with an older event. Return:

```json
{"accepted":true,"changed":true,"reason":"revoked"}
```

Idempotent/stale outcomes use `changed:false` with `reason:"already_revoked"` or `reason:"stale_or_missing_contact"`. Other outcomes must not masquerade as success. Revocation must update the canonical data read by subsequent checks and scheduled projection.

### Revoke by delivery capability

```json
{"version":1,"action":"revoke_delivery","token":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa","email":"reader@example.net","reason":"bounce","eventId":"dsn:1234abcd","occurredAt":"2026-01-02T10:00:00.000Z"}
```

Resolve the token to its original delivery and consent generation. Validate the recipient, apply permanent suppression only to that generation and return the same acknowledged-revocation shape. SMTP reports are matched to a unique ledger message ID and recipient before this command is produced. The backend must still authenticate and validate the command.

## Public unsubscribe capability

`public_unsubscribe_url?token=<64 lowercase hex characters>` must be publicly usable without the private API Header Auth credential. The configured base URL is exact: HTTPS origin/path, no preset query or fragment. The returned capability may contain only the token query.

Use a confirmation flow that does not revoke on an email scanner's GET alone. A confirmed POST revokes the original consent generation and returns a generic confirmation page without exposing account data. Token handling, consent matching and idempotency belong to the backend.

## Incoming contact event

Send an authenticated POST to the consent workflow's `newsletter-marketing-contact` webhook. Configure its Header Auth credential independently of the API command endpoint.

```json
{
  "type":"newsletter_marketing_contact",
  "version":1,
  "eventId":"example-event-1",
  "action":"subscribed",
  "occurredAt":"2026-01-01T10:00:00.000Z",
  "contact":{"id":"contact-1","email":"reader@example.net","locale":"en","createdAt":"2026-01-01T09:00:00.000Z","pageEmpty":true,"plan":"free"},
  "consent":{"granted":true,"at":"2026-01-01T10:00:00.000Z","source":"account","version":1}
}
```

Actions: `subscribed`, `unsubscribed`, `updated`, `activity`, `deleted`. Stable contact IDs use 1–128 letters, digits, colons, underscores or hyphens. Subscription changes require a valid email; granting consent requires a canonical timestamp and explicit `true`. The source system must persist canonical consent first, then emit its event. The webhook updates the Notion projection, not the authoritative backend state.

The existing erasure branch removes matching marketing contact/delivery records from Notion and scrubs campaign audience references after an authenticated account deletion event. Application account deletion and backend erasure remain the source system's responsibility.

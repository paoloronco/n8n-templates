# Migration from the external-consent version

## Scope

This is a coordinated revision of Campaigns and Consent Sync. Keep the two original source exports and the existing public release recoverable. Review both native drafts together before replacing an active dispatcher.

| Previous dependency | Native replacement |
| --- | --- |
| Custom consent API and its external contract | Code nodes, authenticated n8n contact-event webhook and immutable Notion ConsentEvents |
| Backend unsubscribe capability | Native Crypto token, persisted delivery binding, read-only GET and confirmed POST in n8n |
| Local configuration script and configuration file | Central Edit Fields object and a manual Notion initializer inside Consent Sync |
| Firestore contact trigger / source-specific mapping | Native authenticated contact events and Notion contact projections |
| Community Resend trigger | Native SMTP DSN correlation through the configured IMAP mailboxes |

## Existing data

1. Pause the old dispatcher and coordinate contact-event producers before taking a migration snapshot. Do not run both dispatchers on the same ledger.
2. Initialize an isolated native workspace and compare its schema to the existing sources. Preserve stable contact IDs, consent timestamps, campaign IDs, delivery keys, statuses and `Invii legacy` history. ConsentEvents is an additional source, and Deliveries gains `Consenso di origine`.
3. Import existing records only after reviewing their mapping. The initializer adds schema; it does not migrate subscriber data, invent consent evidence or reset delivery reservations. Keep uncertain deliveries claimed.
4. Replay trusted consent events with stable IDs and original timestamps when available. Do not manufacture a new grant for an old revoked or deleted contact. Contact projection updates follow the immutable history.
5. Point authorized producers at the authenticated n8n event webhook. If preserving a website sign-up flow, its producer still emits contact events, but no separate consent or unsubscribe backend is required.
6. Configure and activate Consent Sync before any new LIVE delivery, then switch the single Campaigns dispatcher after PREVIEW and controlled TEST validation.

## Existing unsubscribe links

The new path is `newsletter-unsubscribe-v2`. Old tokens without a persisted exact contact, email and consent-generation binding are rejected. Keep the previous endpoint available for already-delivered legacy links until its migration/retention policy is resolved; this revision does not silently reroute them or invent missing bindings. New newsletters use the new native URL and token format.

## Concurrency and deletion

There is no atomic Notion-to-SMTP transaction or global Notion compare-and-swap. Run one dispatcher for a ledger and avoid overlapping manual sends. A revocation after SMTP acceptance cannot recall a message.

Account deletion scrubs contacts, deliveries, campaign audiences and prior PII-bearing consent-event rows, while retaining deletion tombstones. Pause or coordinate writers during a bulk erasure/migration: the workflow works from retrieved snapshots and does not promise atomic deletion against concurrent external producers. Never remove the tombstones merely to unblock an old event.

## Validation boundaries

Development checks cover consent generations, identity changes, concurrent duplicate revocations, profile preservation, deletion, reservation ownership, send modes, human approval and uncertain SMTP outcomes. Native runtime smoke uses synthetic Notion responses and no SMTP node. Notion initializer integration is tested separately in a dedicated synthetic workspace. Neither fixture tests nor native smoke count as a real provider delivery test.

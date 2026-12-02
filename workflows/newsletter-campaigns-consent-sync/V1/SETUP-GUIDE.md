# Newsletter Campaigns and Consent Sync

Two configurable n8n template drafts for a newsletter system using Notion, SMTP and a canonical consent service.

- **Newsletter Campaigns** selects campaign and lifecycle messages, applies consent and frequency limits, previews audiences, requires human chat approval for subscriber sends, reserves deliveries, sends through SMTP and records confirmed results. Optional AI drafting produces English, Italian, French, Spanish, Portuguese and German copy for review.
- **Newsletter Consent Sync** projects authenticated account events and Firestore profiles into Notion, processes unsubscribe requests, handles account erasure, optional Resend suppression events and permanent delivery failures from two IMAP mailboxes.

## Status and dependencies

These are importable, inactive preparation drafts. Example domains, database IDs and a Firestore project are deliberately unconfigured. Credentials, source workflow identities, execution data and the owner's error-handler workflow are excluded. All individual nodes are enabled; importing the files does not activate their triggers.

The **canonical consent API is a required external dependency**. This package describes its contract in [API-CONTRACT.md](API-CONTRACT.md); it does not include or deploy that backend. Configuring a URL alone does not implement the API. A matching backend must check current consent, issue stable public unsubscribe capabilities and revoke consent transactionally. Notion is a projection and delivery ledger; it does not replace those checks.

Other requirements:

- An n8n installation supporting the node types and versions in the workflow JSON, including the LangChain chat/structured-output nodes used by the campaigns workflow.
- Six Notion data sources with the exact property labels/types in [NOTION-SETUP.md](NOTION-SETUP.md). The existing Italian property labels are retained so schema and code remain consistent.
- A Firestore service account with read access to the configured users, pages and workspaces collections. Field requirements are in [FIRESTORE-MAPPING.md](FIRESTORE-MAPPING.md).
- SMTP credentials for the configured sender; IMAP credentials for the two delivery-report sources. One can use the same mailbox only when duplicate polling and delivery reporting have been evaluated.
- A Header Auth credential accepted by the consent API, and a separate or intentionally shared Header Auth credential for incoming account events.
- The `n8n-nodes-resend` community node and a Resend credential only if the optional Resend event branch is used. That branch is retained and enabled in this draft; install/configure it or deliberately remove its nodes and associated branch before activation.
- An OpenAI credential only for AI drafts. Sending and consent logic do not require the AI branch.

## Configure and import

1. Copy `config.example.json` to `config.json` and fill in the branding, website/CTA origins, addresses, consent API URL, public unsubscribe URL, Firestore collection names and all six Notion **data source** UUIDs.
2. Run `python configure.py config.json --out configured`. It writes two new workflow files and updates every repeated code configuration, Notion read/write ID, SMTP address and Firestore source together. It refuses unchanged example endpoints and data source IDs. It does not add credentials or make network calls.
3. Import the two files from `configured` into n8n and connect the credentials listed above. Keep them unpublished while completing setup. The originals in this package remain generic.
   n8n may automatically select existing credentials during import. Review and clear any unintended association before activation or exporting a public copy.
   Also verify the workflow settings after import: timezone Europe/Rome (or your chosen zone), execution timeout 1800 seconds for Campaigns and 900 for Consent Sync, and your intended execution-data retention policy. File import may reset these settings.
4. Create exactly one Settings record. Begin with `Modalità = PREVIEW`, a consented test contact, one selected `Campagna di prova`, explicit caps and a valid timezone. The draft defaults to the Europe/Rome 10:00–18:00 LIVE send window; update `marketingSendWindowOpen` if another window is required.
5. Verify the API contract against a test backend and publish only the consent workflow when its authenticated and public routes are ready. Incoming contact events use `type = newsletter_marketing_contact`, version 1.
6. Preview a campaign, then manually run TEST for the selected consented test recipient. Scheduled TEST runs cannot send. Review SMTP receipts, opt-out behavior, event ordering, permanent bounces and Notion history before enabling LIVE.

`config.json` must not contain API keys. Keep secrets in n8n credentials. `private_domains` lists private infrastructure hostnames that must be excluded from outgoing marketing content. The CTA allowlist is exact by HTTPS origin; add a logo CDN origin if needed.

## Generic branding

The responsive email wrapper uses the configured `brand_name`, website and CTA. Its default mark is a blue envelope rendered without remote images. [assets/newsletter-logo.svg](assets/newsletter-logo.svg) is the matching editable vector asset; [assets/newsletter-logo.png](assets/newsletter-logo.png) is its 192-pixel raster version for email clients. Host an image on an allowed HTTPS origin and set `logo_url` to replace the default mark. The generic example is visible in [email-preview.html](email-preview.html).

`archive_email` is optional and empty by default. When filled, it becomes the BCC archive recipient and is checked separately in the SMTP receipt. An unconfirmed archive copy never triggers a resend to the subscriber.

## Operational limits

- Run only one dispatcher for a shared delivery ledger. Notion reservations are verified writes, not atomic cross-execution locks.
- A claimed or uncertain SMTP delivery requires reconciliation before retrying. There is no automatic resend after an ambiguous acceptance.
- A public unsubscribe capability must be stable for the same contact/email/consent generation; otherwise the second pre-send check blocks delivery.
- The public API unsubscribe path is used for new messages. The n8n `Newsletter unsubscribe` route remains for compatible historical token links. Its confirmation form posts to a relative URL and does not embed an instance hostname.
- The Firestore reconciliation retains SaaS lifecycle semantics such as plan, activity and an empty page. Adjust the documented field mapping and segments for a different account model.
- AI output remains a review draft. The model cannot approve recipients or authorize delivery.
- Full HTML stored in Notion is operator-controlled email content. Review external links, images and all localized copy before approval.

## Validation

Local checks cover code syntax, connections, anonymization, preserved canvas geometry, URL allowlists, private-data blocking, canonical eligibility, unsubscribe validation, SMTP uncertainty, ordered consent events and both IMAP delivery-report paths. [VALIDATION.md](VALIDATION.md) records the completed local checks, actual n8n runtime smoke check and saved-draft comparison. No provider acceptance test or subscriber delivery is implied by these checks.

Before a future public release, complete the backend/provider acceptance tests and the separate template documentation/artwork and Creator Portal review process.

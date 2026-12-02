# Validation and remaining acceptance work

## Completed

- 13 local behavioral/structural checks passed: code syntax and references, inactive credential-free exports, preserved source node IDs and positions, unchanged note geometry/colors, exact CTA and unsubscribe allowlists, private-content rejection, generic email generation, canonical eligibility, delivery claims, SMTP uncertainty, ordered subscription events, relative unsubscribe confirmation, both IMAP bounce paths, configuration with another domain and dry PREVIEW selection.
- The configuration script propagated a separate synthetic configuration to both workflow files, including all repeated code blocks, Notion read/write IDs, SMTP BCC and Firestore project references. Unconfigured example input was rejected.
- Six actual n8n Code-runtime smoke checks passed: configured CTA, rejected lookalike domain, accepted canonical capability, rejected modified capability, blocked private domain and rendered generic email. These checks required no credentials or subscriber records.
- The saved n8n drafts were re-exported and compared to the prepared templates. All 141 nodes, their IDs, positions, parameters and connections matched; both workflows were inactive and had no credential references or private brand/account references. Workflow settings were restored after file import.
- Fresh exports of both source production workflows were byte-identical to their preserved originals, including their versions and active state.
- The local checks sent no email and made no provider API calls. No subscriber send was executed during preparation.

## Documentation alignment

- The package README and both individual READMEs use Quick overview, How it works, Setup, Requirements, Customization and Additional info. Their overviews contain 35, 24 and 28 words. All requested procedural sections use bullets.
- Each individual README is exactly the main-note content saved in its n8n draft. One source is shared by the GitHub, Gumroad and n8n Creators channel mappings in README-SOURCES.json.
- Only the two main-note texts changed. The saved graph, operational parameters, credentials, settings, node IDs, positions, note dimensions and colors were preserved. Rendered note content fits the original orange-note geometry.
- SETUP-GUIDE.md preserves the full technical guide. The canonical READMEs are prepared for reuse; no listing or Creator Portal submission is implied.

## Functional adjustments in the generic copies

- Product-specific names, email markup, remote artwork, prompts, addresses, project IDs, Notion IDs and webhook paths became generic or configurable.
- CTA and unsubscribe validation use configured domains/paths while retaining strict matching. The implementation runs in the n8n Code sandbox without a global URL dependency.
- SMTP archiving became optional; ambiguous subscriber acceptance still leaves the claim unresolved and prevents an automatic resend.
- Permanent-bounce parsing now reads the mailbox trigger that actually fired, including the second IMAP source. Message ID and recipient matching remain required.
- Historical unsubscribe confirmation uses a relative form action, so it does not disclose a fixed automation hostname.

## Required before public release or LIVE use

Implement or connect the external consent API described in API-CONTRACT.md. Complete end-to-end acceptance with a test Firestore/Notion workspace, SMTP sender, controlled test recipient, public unsubscribe flow, duplicate/out-of-order events and real provider delivery reports. Configure optional Resend and AI branches or remove them deliberately. Review all content, origins, credentials, schema and workflow settings. These provider/backend acceptance tests have not been performed by this preparation.

The package is a configurable template draft. It has not been submitted to the Creator Portal or published to an external catalog.

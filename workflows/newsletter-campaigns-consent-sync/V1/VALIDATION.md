# Validation of the native newsletter pair

## Checked artifacts

The inactive Campaigns export has 89 nodes; Consent Sync has 82. Credentials, instance metadata, saved execution data and pinned subscriber data are absent. Configuration contains example domains and placeholder source IDs. Neither export requires local files, command execution, a machine worker, a custom consent backend or a community node.

The original production workflows were not edited or activated. New inactive preview copies were imported and exported through the n8n UI in Chrome. Node parameters, connections and relative geometry match the candidate after accounting for omitted defaults and the uniform import translation. n8n regenerates imported node IDs; the distributed files retain the candidate IDs.

## Performed checks

- 70 automated structure and behavior tests passed, with 1,609 assertions. These include original-generation token binding, revocation ordering, deletion replay protection, final consent and reservation checks, TEST restrictions, uncertain SMTP outcomes, configured sender/reply-to use, and fresh Settings source selection.
- A separate 29-node workflow ran the actual validation, claim, final-send checks and unsubscribe Code nodes with synthetic Notion responses and native Crypto: 13 checks passed. SMTP and provider nodes were absent.
- A separate synthetic Notion write probe passed 10 checks: stable event ID, email, empty text, 3,804-character chunked text, update identity, clearing rich text/URL/number/date, and audience JSON. Native event creation and authenticated HTTP rich-text writes were exercised against a dedicated test workspace.
- The actual initializer branch created seven sources on a new empty test parent and a single PAUSED Settings row using the native create node. A second execution reused the sources and Settings row. Existing populated test-parent reuse was also checked.
- Imported previews were inspected in the native canvas renderer. The main orange notes contain 210 and 216 visible words. All section notes are gray and contain 17–24 words. Counts include titles and link labels, exclude link destinations, Markdown markers and standalone punctuation. The six standard main-note sections are present.

The tested n8n instance reports version **3.5.6**. Both imports remain inactive.

## Native integrations and deliberate HTTP operations

Supported Notion reads, consent-event writes, Settings creation and contact timestamp updates use bundled Notion nodes. OpenAI drafting, SMTP delivery, IMAP inputs and Crypto use their native nodes.

Five Campaigns HTTP nodes preserve dynamic rich-text arrays, including long HTML, frozen audience lists and provider errors. Notion v3's property editor supports a single text string and drops unsupported collection parameters during import. Three Consent Sync HTTP nodes implement database creation, additive schema updates and atomic PII scrub plus archive. All eight use Notion credentials and Notion API version 2025-09-03; none calls a custom backend.

## Limits of this validation

No real subscriber email was sent. SMTP acceptance, mailbox delivery reports, OpenAI responses and public production webhook routing were not tested end to end in this revision. Native-node configuration and the corresponding defensive logic were inspected or exercised with fixtures as described above; provider acceptance is not claimed.

Notion reservations are not a global atomic lock. Run one dispatcher per ledger without overlapping manual executions. Consent can change after the final check or after SMTP acceptance; the workflow cannot recall accepted mail. Uncertain SMTP results remain claimed for reconciliation. Old links without persisted consent-generation data require the migration policy in MIGRATION.md.

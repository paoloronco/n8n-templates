# Validation scope — V4.1

## Current canvas revision

- 88 checks cover anonymization, exact preservation of the owner-provided node IDs, positions and notes, connection targets, generic destination configuration and JavaScript syntax.
- All nine Code-node bodies match the earlier published V4.1 distribution byte for byte. The connection graph is preserved.
- The public JSON removes credential associations, instance webhook IDs, workflow/version/instance identifiers and tags. It has no pinned data, private destinations, personal email addresses or private hostnames.
- One yellow overview contains 235 words. The five gray sections contain 18, 13, 31, 27 and 9 words.
- The workflow imports inactive. Its explicit settings cover execution order and separate binary mode; time zone and execution logging must be reviewed in the importing instance.
- No new real-account backup, SMTP delivery or source-provider action was executed for this presentation revision.

## Historical V4.1 engine validation

The following results apply to the earlier V4.1 distribution with SHA-256 `0c25e201674d581c52df751d680428a0aff516e640d53ea938d8a2110dbfa9f6`. They are retained as engine-validation history and were not rerun for the current canvas revision.

### Distribution checks

- 87 automated checks passed with the exact distribution JSON substituted into the runtime-contract suite. They cover setup/reuse, schema compatibility, source discovery, changed and unchanged definitions, attachment integrity, owner-content preservation, retries and English documentation quality.
- All nine Code nodes compile. Connection targets exist, operational nodes are enabled, and the workflow is inactive.
- The updated Initialize backup, Advance verified backup and Backup report bodies match the configured production engine exactly. Destination configuration is generic and is not copied from the live instance.
- The public JSON has no personal destination page/database/data-source IDs, credential associations, instance webhook IDs, private hostnames, pinned data, source instance workflow ID or runtime state. Structural node IDs remain intact.
- All 30 reviewed node IDs, names, positions and connections are preserved. Sticky-note dimensions and colors are unchanged. Only the overview and catalog-section wording is refreshed; the overview contains 253 words and has the six standard English headings.

### Configured real-account checks

A private inactive copy of the distribution was imported through the normal n8n editor. Only test destination settings and existing credentials were configured. Its dedicated Notion parent/catalog was separate from the operational catalog; the two selected source workflows were read without modification or execution.

| Check | Result |
| --- | --- |
| Initial setup and backup | 2/2 sources created; 33 Notion requests, 14 writes; no errors, warnings or retries |
| Repeat without source changes | 2/2 unchanged; 12 Notion requests, zero writes; no errors, warnings or retries |
| Saved documentation | All six English section headings verified on both records; original notes retained in dedicated child pages |
| Saved JSON | Both complete attachments downloaded independently; nodes and connections matched their current source definitions |

The engine's existing configured production validation also covered the full source inventory, cache reuse, source updates and protection of personal content. These results are distinct from the isolated distribution check above.

The temporary validation workflow is inactive and archived. Temporary Notion data is retained only as recoverable validation evidence. No source-provider actions or SMTP deliveries were executed.

### Scope and limits

Importing users must configure their own destination URLs/IDs and credentials. A normal editor import can retain instance settings or automatically select matching credentials: review selected accounts, execution logging, binary storage, time zone and activation before use.

The real-account checks exercise the configured backup, not the operational behavior of its source workflows. The automated suite covers fault cases using controlled API responses. SMTP delivery and other deployments' credentials, permissions, storage backends and account limits require their own checks. These validations do not imply Creator Portal acceptance.

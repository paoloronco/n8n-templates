# Validation scope — V4.1

## Distribution checks

- 87 automated checks passed with the exact distribution JSON substituted into the runtime-contract suite. They cover setup/reuse, schema compatibility, source discovery, changed and unchanged definitions, attachment integrity, owner-content preservation, retries and English documentation quality.
- All nine Code nodes compile. Connection targets exist, operational nodes are enabled, and the workflow is inactive.
- The updated Initialize backup, Advance verified backup and Backup report bodies match the configured production engine exactly. Destination configuration is generic and is not copied from the live instance.
- The public JSON has no personal destination page/database/data-source IDs, credential associations, instance webhook IDs, private hostnames, pinned data, source instance workflow ID or runtime state. Structural node IDs remain intact.
- All 30 reviewed node IDs, names, positions and connections are preserved. Sticky-note dimensions and colors are unchanged. Only the overview and catalog-section wording is refreshed; the overview contains 253 words and has the six standard English headings.

## Configured real-account checks

A private inactive copy of the distribution was imported through the normal n8n editor. Only test destination settings and existing credentials were configured. Its dedicated Notion parent/catalog was separate from the operational catalog; the two selected source workflows were read without modification or execution.

| Check | Result |
| --- | --- |
| Initial setup and backup | 2/2 sources created; 33 Notion requests, 14 writes; no errors, warnings or retries |
| Repeat without source changes | 2/2 unchanged; 12 Notion requests, zero writes; no errors, warnings or retries |
| Saved documentation | All six English section headings verified on both records; original notes retained in dedicated child pages |
| Saved JSON | Both complete attachments downloaded independently; nodes and connections matched their current source definitions |

The engine's existing configured production validation also covered the full source inventory, cache reuse, source updates and protection of personal content. These results are distinct from the isolated distribution check above.

The temporary validation workflow is inactive and archived. Temporary Notion data is retained only as recoverable validation evidence. No source-provider actions or SMTP deliveries were executed.

## Scope and limits

Importing users must configure their own destination URLs/IDs and credentials. A normal editor import can retain instance settings or automatically select matching credentials: review selected accounts, execution logging, binary storage, time zone and activation before use.

The real-account checks exercise the configured backup, not the operational behavior of its source workflows. The automated suite covers fault cases using controlled API responses. SMTP delivery and other deployments' credentials, permissions, storage backends and account limits require their own checks. These validations do not imply Creator Portal acceptance.

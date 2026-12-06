# n8n Workflow Backup to Notion

![n8n Workflow Backup to Notion](cover.png)

## Quick overview

Maintain a Notion catalog of active, inactive and archived n8n workflows. Each record contains a six-section English guide, original sticky notes in a child page and a complete verified JSON attachment. Changed content is updated while personal writing and recoverable backups are preserved.

## How it works

1. Create or reuse a catalog with an inline database, 17 typed properties and a restore guide. Setup runs inside the same workflow.
2. Discover workflows through the n8n API, following pagination, configured filters and overlap checks. Match each source ID to one catalog record.
3. Generate **Quick overview**, **How it works**, **Setup**, **Customization**, **Requirements** and **Additional info** in English. Use source notes and derive missing guidance from the graph without an AI service. Keep original note text in **Template sticky notes**.
4. Compare the effective workflow definition, documentation and catalog metadata. Reuse valid checks and update only changed content. Saving an equivalent definition does not replace its attachment.
5. Upload the complete JSON directly to its record and download it to verify its bytes, hash and identity before retiring a previous managed copy. Failures retain the recoverable backup.
6. Preserve recognized personal edits and unrelated blocks. Mark missing sources **Unavailable** without deleting their last documentation or attachment. Report incomplete coverage as failure.

Requests are paced and retries are bounded. Uncertain creations and appends are reconciled by reading their results before repeating writes. Full attachment verification occurs at least every 24 hours, at the next eligible run. Useful endpoint metadata stays in database properties; no endpoint-inventory JSON block is added to pages.

## Setup

1. Import [workflow.json](workflow.json) and keep it inactive while configuring it. The unified workflow does not require the legacy V3 setup companion.
2. Select a read-only n8n API credential in **n8n API · read only**, with workflow list/read and execution list permissions. The backup does not run or modify source workflows.
3. Select the same Notion integration in **Notion API · snapshots & audit** and **Upload complete JSON file**. Grant read, insert, update and file-upload access; share the intended parent page or existing catalog with that integration.
4. In **Configuration**, replace `n8nOrigin` and `n8nApiBase` with your instance and API URLs. The HTTPS examples are values to replace. For a self-hosted API in the same container, `http://127.0.0.1:5678/api/v1` is supported.
5. For automatic setup, set `notionParentPageId` and leave `documentationDataSourceId` empty. Keep a stable `catalogTitle`; later runs reuse the created page and database. Run first-time setup sequentially for each parent/title combination.
6. For an existing catalog, set `documentationDataSourceId` and `documentationRootPageId`. A Notion data source ID can differ from its database ID. Use `propertyNames` for compatible aliases; keep ID, Status, Trigger, Notes and export-property names unchanged. Conflicting property types fail without replacing existing data.
7. Leave notification flags false for operation without email. To enable notifications, select SMTP credentials in **Send backup email**, set `emailTo` and `emailFrom`, then enable the desired flags. If using an independent error workflow, select it in workflow settings before setting `externalErrorHandler` to true.
8. Use `operation: "setup"` for a manual setup-only run, or `operation: "backup"` for a manual backup. Scheduled runs always back up. Run twice, inspect the report and saved pages, change a sample source and verify the resulting update.
9. Download a JSON attachment and import it into a separate inactive workflow. Check its nodes and connections, reconnect credentials and review redacted values before activation. Review binary storage, logging, time zone and schedule before enabling unattended backups.

## Customization

- Adjust the hourly schedule, initially minute 37 in `Europe/Rome`, and the 45-minute run budget.
- Keep `includeInactive` true. Adjust `includeArchived`, `includeWorkflowIds` and `excludeWorkflowIds` to define the source scope. Names beginning `Temporary -` are excluded as maintenance workflows.
- Keep Notion requests at least 0.35 seconds apart; the distribution default is one second. Increase pacing for a workspace that needs fewer requests.
- Use `forceFullVerification` for an immediate attachment audit. Successful production executions persist the verification cache; manual editor executions do not persist workflow static data and can repeat checks.
- Improve source sticky notes to improve generated documentation. Put personal commentary in **Notes** or outside managed README sections. Recognized manual README edits are preserved and reported.
- Adjust `notionMaxFileBytes`, initially 5 MiB, to the account's actual upload allowance. This implementation supports single-part uploads up to 20 MiB; oversized exports fail while retaining the previous copy.
- Optional property aliases cover Name, Workflow link, Updated at, Webhook URLs, HTTP methods and Authentication. Existing views and unrelated properties are preserved.

## Requirements

- n8n with its public API and native HTTP Request, Code, Merge, Wait and Extract from File nodes. No community nodes, AI API or separate setup workflow are required.
- A supported binary-data backend and enough capacity for export files and verification state. The workflow requests separate binary storage; configure a backend supported by the deployment mode.
- Notion API version `2026-03-11`, including data sources and file uploads, and sufficient upload allowance.
- SMTP only when optional email notifications are enabled. Execution logging is disabled in the distribution; enable it temporarily in a private test copy when inspecting a run.

The catalog creates or checks these columns:

| Property | Type | Purpose |
| --- | --- | --- |
| Name | Title | Source workflow name |
| ID | Text | Stable source identity |
| Status | Select | Active, inactive, scheduled, archived or unavailable |
| Trigger | Multi-select | Invocation types |
| Workflow link | URL | Open the source in n8n |
| Updated at | Date | Source modification time |
| Notes | Text | Personal writing preserved by the backup |
| Node count | Number | Nodes excluding sticky notes |
| Tags | Multi-select | Source tags |
| Active | Checkbox | Source activation state |
| Archived | Checkbox | Source archive state |
| JSON bytes | Number | Verified export size |
| JSON SHA-256 | Text | Verified export hash |
| Backup saved at | Date | Accepted export timestamp |
| Webhook URLs | Text | Supported published endpoints |
| HTTP methods | Text | Published endpoint methods |
| Authentication | Text | Authentication mode without secret values |

## Additional info

The importable template contains no personal database/page IDs, account bindings, instance webhook IDs, private hostnames, pinned data or workflow runtime state. Its node IDs and reviewed canvas remain intact. Configure the empty destination fields before running it.

Operational backups are private recovery copies and can retain source resource IDs, URLs and credential references. Recognized secret literals are redacted; arbitrary confidential text in custom code cannot be guaranteed to be detected. Review any operational export before sharing it. Credential values, the n8n database and encryption key, pinned data and external runtime files require separate backups.

The JSON captures the latest saved definition, which can differ from a published version. Writes across services are not transactional; do not run concurrent copies against the same catalog. API access defines the visible source inventory.

This is the V4.1 update for Creator Portal submission **#22936**. The previously published V3 **#23213** remains a separate release. The legacy `setup-notion-catalog.json` remains for its existing download links and is not required by V4.1. See [validation](VALIDATION.md), [changes](CHANGELOG.md) and [version details](VERSION.md). A submission for review does not imply approval.

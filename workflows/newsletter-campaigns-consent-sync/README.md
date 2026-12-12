# Newsletter campaigns and consent

Use the [V1 native setup package](V1/README.md) for both coordinated templates.

| Template | Importable JSON | Documentation |
| --- | --- | --- |
| Newsletter Campaigns | [JSON](V1/Newsletter-Campaigns.json) | [README](V1/Newsletter-Campaigns.README.md) |
| Newsletter Consent Sync | [JSON](V1/Newsletter-Consent-Sync.json) | [README](V1/Newsletter-Consent-Sync.README.md) |

Notion stores the data and SMTP sends mail. Consent checks, authenticated event intake, unsubscribe confirmation and workspace initialization run inside n8n. No custom consent backend, local worker, Python configurator or community node is required. Both imports are inactive. See [setup examples](V1/SETUP-GUIDE.md), [migration](V1/MIGRATION.md) and [validation boundaries](V1/VALIDATION.md). Repository availability does not imply acceptance by n8n Creators.

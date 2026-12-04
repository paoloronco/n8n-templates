## Automated Newsletter Campaigns

Automate newsletter campaigns and lifecycle emails using Notion, SMTP and optional AI-powered content generation, with consent verification and human approval.

## How it works

- Loads campaigns, contacts, settings and automation rules from Notion.
- Selects eligible recipients based on consent, segmentation and delivery history.
- Applies scheduling, frequency limits and duplicate prevention.
- Sends branded HTML emails with personalized unsubscribe links via SMTP.
- Records delivery results in Notion.
- Supports campaign drafting, testing and human approval through a private n8n chat.
- Optionally generates multilingual content with OpenAI.

## Setup

1. Configure Notion, SMTP, HTTP Header Auth and optionally OpenAI credentials.
2. Create the six required Notion data sources: Campaigns, Settings, Contacts, Deliveries, Rules and Templates.
3. Use the configuration package to set database IDs, branding and sender details.
4. Configure the external consent API and unsubscribe endpoint.
5. Set delivery limits, timezone and test recipient in Notion.
6. Validate the workflow in PREVIEW and TEST modes before enabling LIVE.

## Customization

- **Branding:** Logo, colors, sender details and email layout.
- **Campaigns:** Audience segments, templates and lifecycle rules.
- **AI:** Model, prompts and supported languages.
- **Scheduling:** Sending frequency, time windows and delivery limits.

## Additional info

Supports four operating modes: PAUSED, PREVIEW, TEST and LIVE.

AI drafting supports six languages and requires human review.

Designed to work alongside Newsletter Consent Sync. A compatible external consent backend is required and not included.

Avoid overlapping executions and manually reconcile unconfirmed SMTP deliveries before retrying.

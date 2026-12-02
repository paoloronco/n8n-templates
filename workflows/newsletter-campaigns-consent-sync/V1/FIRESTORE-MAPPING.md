# Firestore reconciliation mapping

Configure the project and root collections through `config.json`. The template retains a SaaS account model; a different source schema needs an explicit mapping change in `Normalize SaaS marketing contacts`.

| Source | Fields consumed |
| --- | --- |
| Users | Document ID or `uid`/`id`, optional `marketingContactId`, `email`, boolean `marketingOptIn`, ISO `marketingConsentAt`, `marketingConsentSource`, `marketingConsentVersion`, `marketingLocale`, `marketingLastActiveAt`, `marketingUpdatedAt`, `createdAt`, `updatedAt`, `deletionState`, `marketingSuppressionReason`, `defaultPageId`, `defaultTenantId`, optional `marketingSent` |
| Pages | Document ID, `links` array, `profile.bio` |
| Workspaces | Document ID or `tenantId`, `ownerUid`, `deletionState`, `planId`, `subscriptionStatus` |

Both plain objects and Firestore REST typed fields are decoded. Empty pages have no links and no nonblank bio. The account's `defaultPageId` and `defaultTenantId` join to the page and workspace documents. The generic collection names are `users`, `pages` and `workspaces`; the account field names remain unchanged for consistency with the normalization code.

Recognized plan IDs are `free`, `starter`, `pro`, `partner` and `agency`; a workspace must belong to the user, and paid plans require `trialing`, `active` or `past_due`. Other states produce the generic `saas` plan. Review those rules for the target business before use; they do not assert any commercial pricing or entitlement.

Profiles with no explicit boolean consent or valid contact identity/email are skipped. New records with neither consent nor a consent history are skipped. Duplicate IDs/emails stop reconciliation. Records in account deletion are skipped by scheduled projection and handled by the authenticated deletion event branch.

The optional `marketingSent` history reads `welcome`, `empty`, `inactive` and `digest` timestamps to avoid repeating old lifecycle messages. A new application can omit it. Notion IDs are independent of Firestore document IDs.

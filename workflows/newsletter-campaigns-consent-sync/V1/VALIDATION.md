# Validation scope

## Current presentation candidates

- Newsletter Campaigns has 76 nodes, including 11 notes. Its yellow overview has 250 words. Dispatch, operator approval and drafting occupy separate horizontal branches.
- Newsletter Consent Sync has 65 nodes, including 10 notes. Its yellow overview has 263 words. Account events, reconciliation, unsubscribe, suppression and bounce recovery remain separate processes.
- Both JSON files preserve the latest owner's node IDs, positions, note text and geometry. Personal credential bindings, instance webhook IDs and instance metadata are removed from the distribution exports; synthetic example addresses remain configurable.
- Operational parameters and connections match the previous generic templates. No backend/provider acceptance test or subscriber send was performed during this presentation review.
- The individual README files reproduce the current main notes. The external canonical consent backend remains required and is not included.

## Historical implementation checks

[Historical validation](docs/historical-validation.md) records earlier implementation checks and presentation details. It is not a new execution test of these exports.

## Import and submission

Follow [SETUP-GUIDE.md](SETUP-GUIDE.md) and [API-CONTRACT.md](API-CONTRACT.md). Configure credentials after import and keep schedules inactive until the configured backend and providers have been tested. The reviewed versions are available on GitHub and prepared for the existing Creator Portal submissions #24000 and #24001. Paolo performs the final manual submission.

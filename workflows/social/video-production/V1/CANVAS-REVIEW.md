# Owner-reviewed canvas

## Current JSON

- 76 nodes: 65 operational nodes and 11 English sticky notes.
- The owner's manual positions, note text, dimensions, colors, node IDs, webhook IDs, connections and settings are preserved exactly.
- Compared with the preceding repository candidate, the owner adjusted the canvas, several note frames and the main note's orange color. The new n8n export regenerated node and webhook IDs; those new IDs are retained.
- All operational definitions are identical to the preceding candidate after excluding only `id`, `position` and `webhookId`. No processing logic was changed.
- The new export inherits the n8n instance's timezone and execution defaults. Setup requires explicitly matching the workflow timezone to the separately configured backend before activation.

## Anonymization

Only the top-level `id`, `versionId` and `meta` were removed from the owner's exported JSON. The original source is retained privately. The public file has 21 unbound credential selectors, no selected account IDs, no execution data and no private instance URL. The public documentation links and generic loopback gallery URLs remain usable. All processing nodes are enabled and the workflow remains inactive.

## Validation

All 13 Node checks and 24 Python checks pass against the current workflow and companion runtime. They cover graph resolution and compilation, signed envelopes, bridge errors, upload/media authorization, gallery access, polling, visibility, audio evidence and per-channel recovery.

The two earlier assertions requiring a hard-coded `Europe/Rome` setting were adjusted to support the owner's export, which inherits the importing instance's timezone. An explicit timezone must be valid and match the example backend; omitted settings remain a required deployment configuration step. The workflow JSON settings were not changed to satisfy the tests.

No live rendering or social publication was performed. The owner supplied the manual canvas; no automatic rearrangement or note rewriting was applied.

## Creator Portal

Existing submission **#22950** was resubmitted on the owner's explicit instruction. The portal confirmed the selected file and then **Under review**, with a successful resubmission notification. This confirms review submission, not approval. The portal does not expose a JSON download during review; the recorded file identity is the uploaded local file.

## File identity

- Owner source SHA-256: `4f2f14690f8493a61c03bf3ee3c40c62e684a27ce160676f9ae5d97a0ed1f19b`.
- Anonymized and submitted JSON SHA-256: `2c42cfc7698175c7c3b804bdbb5d889980e8d7a4002c00c547a4b7721c3b7469`.
- The repository JSON and the JSON inside `video-production.zip` use those same anonymized bytes.

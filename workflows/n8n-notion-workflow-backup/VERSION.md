# Version 4.1.0

The reviewed canvas revision replaces the canonical `workflow.json` for the existing Creator Portal submission #22936.

- Canonical template: `workflow.json`, with 30 nodes: 24 operational nodes and 6 sticky notes.
- SHA-256: `312aee8fee4695b7b65235326078fffdbc97795d6f16bb47f05e7632b415ed6c`.
- Preserve the owner-provided node IDs, names, final positions, connections, sticky-note content, dimensions and colors exactly.
- All nine Code-node bodies remain identical to the V4.1 engine. This revision changes presentation and removes export metadata and account bindings.
- Exclude credentials, local webhook IDs, source workflow/version/instance identifiers, tags and pinned/runtime data.
- Import inactive, configure destination URLs and Notion IDs, then reconnect credentials. Review the importing instance's time zone, logging, binary storage and schedule before activation.
- The main yellow note has 235 words; the five gray section notes each have fewer than 50 words.
- See `VALIDATION.md` for current checks and historical engine-test boundaries. A Creator Portal draft or submission does not imply approval.

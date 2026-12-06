# Version 4.1.0

Production backup and English documentation improvements for the existing submission #22936.

- Canonical template: `workflow.json`, with 30 nodes: 24 operational nodes and 6 sticky notes.
- SHA-256: `0c25e201674d581c52df751d680428a0aff516e640d53ea938d8a2110dbfa9f6`.
- The three updated Code-node bodies match the configured production engine exactly. Account destinations, credential associations, instance webhook IDs and runtime state are excluded.
- All reviewed node IDs, names, positions, connections and sticky-note dimensions/colors are preserved. The overview and catalog-section text explain the six English sections and current setup.
- Runtime defaults specify `Europe/Rome`, separate binary storage and no saved execution data. Review these settings after importing; an editor may retain instance defaults.
- The template imports inactive and needs destination URLs, a Notion parent page or data source, and credentials before use.
- See `VALIDATION.md` for checks and their boundaries. Submission for review is distinct from approval.

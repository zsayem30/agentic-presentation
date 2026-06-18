# Project Agent Rules With Agent-Wiki

This optional profile uses `agent-wiki/` as a curator-owned project memory
subsystem.

After durable implementation, debugging, research, analysis, or reporting, run a
curator handoff from the host project root:

```bash
python agent-wiki/scripts/wiki/scan_changes.py --project-root . --truth-impact unknown --evidence <path-or-note>
```

The standalone `agentic-presentation` core remains independent of this optional
memory layer.

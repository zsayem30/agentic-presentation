# Optional Project-Memory Integration

The project-memory overlay is optional and intended only for projects that
already maintain a compatible memory subsystem.

Install with:

```bash
agentic-presentation init --profile opencode-agent-wiki
```

The core package remains independent of this overlay.

## What The Overlay Adds

The profile layers project-memory instructions and commands on top of the
OpenCode visualizer profile. It can add:

- an `AGENTS.agent-wiki.md` overlay with handoff instructions;
- an `opencode.agent-wiki.json` overlay with memory commands;
- access to a `wiki-curator` agent when the host project has a compatible
  `agent-wiki/` checkout.

The overlay is for projects that already use `agent-wiki` as a curator-owned
memory subsystem. It is not required to generate decks.

## Boundary

Do not move project-memory behavior into the core package. The following must
remain true:

- `src/agentic_presentation/` does not import OpenCode or `agent-wiki` modules;
- deterministic CLI commands work without a memory folder;
- standalone and OpenCode profiles work without a curator;
- generated decks are owned by the user/project, not by the memory subsystem.

## Handoff Pattern

When the overlay is installed and a deck run creates durable findings worth
preserving, leave a curator handoff from the host project root:

```bash
python agent-wiki/scripts/wiki/scan_changes.py --project-root . --truth-impact unknown --evidence <path-or-note>
```

Useful evidence paths include:

- final HTML deck path;
- `build/visualizer/<run-id>/validation_report.json`;
- `build/visualizer/<run-id>/deck_review.json`;
- a source report or run note that interprets the deck result.

The handoff should tell the curator what changed, which evidence supports it,
what validation ran, and what remains uncertain. Compact wiki truth remains
curator-owned.

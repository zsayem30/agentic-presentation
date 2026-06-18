# OpenCode Integration

This directory contains the standalone OpenCode profile for
`agentic-presentation`. It does not require any project-memory subsystem.

## Install

From a project using the package:

```bash
agentic-presentation init --profile opencode
```

Or copy the relevant files manually:

```text
integrations/opencode/opencode.base.json -> opencode.json
integrations/opencode/agents/* -> .opencode/agents/
integrations/opencode/skills/* -> .opencode/skills/
```

## Boundary

This profile only orchestrates the visualizer workflow. It should not include
project-memory commands, curator agents, or memory handoff prompts.

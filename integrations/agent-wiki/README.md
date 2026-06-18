# Agent-Wiki Integration Overlay

This optional overlay adds project-memory behavior to the standalone visualizer
workflow. Use it only in projects that already contain an `agent-wiki/` memory
subsystem.

## Install

```bash
agentic-presentation init --profile opencode-agent-wiki
```

Or copy this overlay manually after installing the base OpenCode profile.

## Boundary

The core package does not import or require this overlay. This directory may
reference project-memory commands and handoff rules; `src/agentic_presentation/`
must not.

# Project Agent Rules

This repository is the standalone `agentic-presentation` project: a
schema-driven academic HTML presentation generator with optional OpenCode and
optional project-memory integrations.

## Core Boundary

The core package under `src/agentic_presentation/` must remain independent of
agent orchestration and project-memory systems.

Core package rules:

- no required OpenCode dependency;
- no required project-memory dependency;
- no references to optional memory folders, prompts, or handoff tools;
- deterministic helpers should work from the CLI and tests.

## Optional Integrations

- OpenCode integration templates live under `integrations/opencode/`.
- Project-memory integration templates live under `integrations/agent-wiki/`.
- Local `.opencode/` files may be used for development, but the core package
  must not import from them.

## Development Checks

Prefer the package CLI:

```bash
python -m agentic_presentation.cli validate visualizer.config.example.json
python -m agentic_presentation.cli prepare visualizer.config.example.json --run-id smoke-test
python -m pytest
```

Legacy wrappers under `scripts/visualizer/` should continue to work for users
who adopted the early repository layout.

## Publication Hygiene

Do not publish local/generated artifacts unless intentionally sanitized as
examples:

- `build/`
- `presentations/` outside `examples/outputs/`
- local `visualizer.config.json`
- `.DS_Store`
- `__pycache__/`
- local OpenCode dependency folders.

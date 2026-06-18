# Agentic Presentation

`agentic-presentation` is a schema-driven academic HTML presentation generator.
It is designed for workflows where agents help turn Markdown sources into clear,
professional, citation-preserving HTML decks.

The core package is standalone. OpenCode agents and project-memory tooling are
optional integrations.

## Install From Source

```bash
python -m pip install -e .
```

## Core CLI

```bash
agentic-presentation validate visualizer.config.example.json
agentic-presentation prepare visualizer.config.example.json --run-id smoke-test
agentic-presentation render visualizer.config.example.json \
  --storyboard build/visualizer/<run_id>/storyboard.json \
  --visual-plan build/visualizer/<run_id>/visual_plan.json
```

Legacy wrappers are still available under `scripts/visualizer/`.

## Init Profiles

```bash
agentic-presentation init --profile standalone
agentic-presentation init --profile opencode
agentic-presentation init --profile opencode-agent-wiki
```

- `standalone`: config + deterministic CLI workflow.
- `opencode`: visualizer OpenCode agents, skills, and `/visualize` command.
- `opencode-agent-wiki`: optional project-memory overlay for projects that
  already use that subsystem.

## Documentation

- Read the source docs under `docs/` or build the Read the Docs site with Sphinx.
- See `USER_PROMPT_GUIDE.md` for prompt-first OpenCode workflows.

## Architecture Boundary

```text
core = presentation generation
opencode = optional orchestration
project memory = optional handoff/history layer
```

The package under `src/agentic_presentation/` must not depend on optional
orchestration or memory integrations.

## Repository Layout

```text
src/agentic_presentation/       core package
integrations/opencode/          standalone OpenCode profile
integrations/agent-wiki/        optional project-memory overlay
visualizer/                     legacy schema/template location
scripts/visualizer/             legacy wrapper commands
examples/                       sanitized examples
docs/                           documentation
tests/                          deterministic tests
```

## License

Apache-2.0. Generated presentations are owned by their authors/users unless a
source document states otherwise.

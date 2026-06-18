# Agentic Presentation

`Agentic Presentation` is a schema-driven academic HTML presentation generator.
It turns one or more Markdown sources into a traceable, professional, citation-
preserving HTML deck through narrow JSON artifacts that can be validated and
repaired before publication.

The project is deliberately split into three layers:

- **core package:** deterministic CLI helpers for config validation, run
  preparation, artifact validation, and warm academic HTML rendering;
- **optional OpenCode orchestration:** agents, skills, and a `/visualize` command
  that coordinate fact extraction, storyboard planning, visual planning, render,
  review, and repair loops;
- **optional project-memory overlay:** a handoff layer for projects that already
  use a compatible `agent-wiki` memory subsystem.

The core package under `src/agentic_presentation/` has no required OpenCode or
project-memory dependency.

## Why Artifacts?

The workflow avoids free-writing HTML directly from a paper or report. Instead it
asks agents and humans to work through explicit contracts:

1. `source_manifest.json` records source files, hashes, line counts, and
   frontmatter.
2. `fact_map.json` extracts atomic source-linked facts.
3. `storyboard.json` maps those facts into a slide narrative.
4. `visual_plan.json` defines captioned, source-linked visuals.
5. The renderer produces the final HTML deck.
6. `validation_report.json` and optional `deck_review.json` capture quality
   gates and targeted repairs.

That shape makes the workflow useful for humans, stronger agents, and weaker or
cheaper future models: each phase has a small contract and deterministic checks.

## Quick CLI Smoke Test

```bash
python -m pip install -e .[dev]
agentic-presentation validate visualizer.config.example.json
agentic-presentation prepare visualizer.config.example.json --run-id smoke-test
python -m pytest
```

## Quick OpenCode Flow

After installing the optional OpenCode profile in a presentation project, start
OpenCode from the project root and prompt:

```text
/visualize visualizer.config.json
```

The agent-visualizer validates the config, prepares a run directory, creates or
repairs `fact_map.json`, `storyboard.json`, and `visual_plan.json`, renders HTML,
validates the output, asks for reviewer feedback, and performs targeted repair
loops up to the configured limit.

```{toctree}
:maxdepth: 2
:caption: Start Here

installation
getting-started
workflow
opencode
prompting-guide
```

```{toctree}
:maxdepth: 2
:caption: Contracts and Quality

artifact-contracts
config-reference
validation-review
publishing
```

```{toctree}
:maxdepth: 2
:caption: Integrations

agent-wiki
readthedocs
```

```{toctree}
:maxdepth: 2
:caption: Reference

reference/cli
reference/repository-layout
faq
roadmap
```

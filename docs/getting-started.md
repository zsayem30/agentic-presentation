# Getting Started

This guide walks through a minimal standalone run using the example source file
that ships with the repository.

## 1. Install From Source

```bash
python -m pip install -e .[dev]
```

The package itself has no runtime dependencies. The `dev` extra installs pytest
for local verification.

## 2. Validate The Example Config

```bash
agentic-presentation validate visualizer.config.example.json
```

The example config points to `examples/source/mini-academic-talk.md` and writes a
sanitized example deck to `examples/outputs/mini-academic-talk.html`.

## 3. Prepare A Run Directory

```bash
agentic-presentation prepare visualizer.config.example.json --run-id smoke-test
```

The generated `source_manifest.json` records source hashes, line counts, and
frontmatter metadata.

The deterministic output is:

```text
build/visualizer/smoke-test/source_manifest.json
build/visualizer/smoke-test/config.snapshot.json
```

## 4. Create Or Supply The Planning Artifacts

The renderer expects a storyboard and optionally a visual plan. In normal use, an
agent or human creates these under the run directory:

```text
build/visualizer/smoke-test/fact_map.json
build/visualizer/smoke-test/storyboard.json
build/visualizer/smoke-test/visual_plan.json
```

The artifacts should follow the contracts in [Artifact Contracts](artifact-contracts.md).

## 5. Render And Validate

Render once the storyboard exists:

```bash
agentic-presentation render visualizer.config.example.json \
  --storyboard build/visualizer/smoke-test/storyboard.json \
  --visual-plan build/visualizer/smoke-test/visual_plan.json
```

Validate the full set:

```bash
agentic-presentation validate visualizer.config.example.json \
  --fact-map build/visualizer/smoke-test/fact_map.json \
  --storyboard build/visualizer/smoke-test/storyboard.json \
  --visual-plan build/visualizer/smoke-test/visual_plan.json \
  --html examples/outputs/mini-academic-talk.html \
  --json-out build/visualizer/smoke-test/validation_report.json
```

## 6. Initialize A New Presentation Project

Use `init` in a separate project directory when you want starter files:

```bash
agentic-presentation init --profile standalone --project-root path/to/project
```

Available profiles:

| Profile | Use when |
|---|---|
| `standalone` | You want config, folders, and deterministic CLI use only. |
| `opencode` | You want the `/visualize` command and visualizer agents. |
| `opencode-agent-wiki` | You already use compatible project memory and want handoff prompts. |

Continue with [Workflow](workflow.md) for the full artifact flow or
[OpenCode Integration](opencode.md) for agent-assisted use.

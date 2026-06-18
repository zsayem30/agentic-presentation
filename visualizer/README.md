# Visualizer Workflow

This directory contains the legacy schema and template scaffold for
`agent-visualizer`, the workflow that turns source Markdown files into
professional academic HTML presentations. The canonical reusable implementation
now lives in the standalone Python package under `src/agentic_presentation/`.

## Main Idea

Do not ask a model to write an entire deck directly from Markdown. Instead:

1. validate a run config;
2. extract a source manifest;
3. create `fact_map.json`;
4. create `storyboard.json`;
5. create `visual_plan.json`;
6. render HTML from the locked template;
7. validate and review;
8. repair only the failing artifact.

This keeps the workflow usable with cheaper future models because every step has
a narrow contract.

## Typical Run

Copy and edit the sample config:

```bash
cp visualizer.config.example.json visualizer.config.json
```

From OpenCode, run:

```text
/visualize visualizer.config.json
```

The orchestrator will create artifacts under `build/visualizer/<run_id>/` and a
final deck at the configured `output_html`.

## Deterministic Helpers

Prefer the package CLI:

```bash
agentic-presentation validate visualizer.config.json
agentic-presentation prepare visualizer.config.json
agentic-presentation render visualizer.config.json \
  --storyboard build/visualizer/<run_id>/storyboard.json \
  --visual-plan build/visualizer/<run_id>/visual_plan.json
```

The older script paths remain compatibility wrappers.

Preflight and validate:

```bash
python scripts/visualizer/validate_visualizer.py --config visualizer.config.json
```

Prepare a run directory and `source_manifest.json`:

```bash
python scripts/visualizer/prepare_visualizer_run.py --config visualizer.config.json
```

Render from approved artifacts:

```bash
python scripts/visualizer/render_deck.py \
  --config visualizer.config.json \
  --storyboard build/visualizer/<run_id>/storyboard.json \
  --visual-plan build/visualizer/<run_id>/visual_plan.json
```

Validate the full run:

```bash
python scripts/visualizer/validate_visualizer.py \
  --config visualizer.config.json \
  --fact-map build/visualizer/<run_id>/fact_map.json \
  --storyboard build/visualizer/<run_id>/storyboard.json \
  --visual-plan build/visualizer/<run_id>/visual_plan.json \
  --html presentations/<slug>.html
```

## Artifact Schemas

Schemas live in `visualizer/schemas/`. The Python validator implements the core
checks without external dependencies; the schemas document the expected contract
for agents and editors.

## Style Template

`visualizer/templates/warm-academic-deck.template.html` is the locked visual
base. Prefer extending the renderer over hand-writing divergent deck CSS.

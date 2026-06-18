---
name: visualizer-workflow-protocol
description: Use when running /visualize or coordinating the agent-visualizer Markdown-to-HTML academic deck workflow with JSON artifacts, validation gates, and repair loops.
---

# Visualizer Workflow Protocol

Use this skill whenever the task is to turn Markdown source files into an
academic HTML presentation through `agent-visualizer`.

## Goal

Make deck generation reproducible for weaker or cheaper future models by forcing
each model to fill narrow artifact contracts instead of free-writing HTML.

## Canonical Inputs

- `visualizer.config.json` or another config path provided by the user.
- Markdown source files listed in `source_files`.
- Project examples in `examples/` and `format/html-effectiveness/` only for
  visual/style reference.

## Canonical Outputs

Under `build/visualizer/<run_id>/`:

1. `source_manifest.json`
2. `fact_map.json`
3. `storyboard.json`
4. `visual_plan.json`
5. `deck_review.json`
6. `validation_report.json`

Final deck:

- configured `output_html`, usually `presentations/<slug>.html`.

## Phase Order

1. **Preflight**
   - Validate the config.
   - Confirm each source file exists.
   - Confirm output directory is inside the project unless user explicitly asks
     otherwise.

2. **Manifest**
   - Run `scripts/visualizer/prepare_visualizer_run.py`.
   - Produce file hashes and line counts.

3. **Fact Map**
   - Read source Markdown.
   - Extract atomic facts with line ranges, citations, and claim types.
   - Never invent missing citation metadata.

4. **Storyboard**
   - Convert facts into a slide-level narrative.
   - Each substantive slide cites `source_fact_ids`.
   - Use only schema-approved slide types and layouts.

5. **Storyboard Validation**
   - Run `scripts/visualizer/validate_visualizer.py` with config, fact map, and
     storyboard.
   - Repair only failing fields.

6. **Visual Plan**
   - Map important concepts to original visuals.
   - Prefer simple inline SVG, tables, cards, timelines, automata, and pipelines.
   - Every visual gets purpose, caption, alt text, and source facts.

7. **Render**
   - Prefer `scripts/visualizer/render_deck.py`.
   - If hand-editing, preserve locked tokens/components from the template.

8. **Static Validation**
   - Validate config, artifacts, and HTML.
   - Fix deterministic failures before asking the reviewer.

9. **Review**
   - Ask `visualizer-reviewer` for `deck_review.json`.
   - Treat blocking findings as required repairs.

10. **Repair Loop**
    - Default maximum: 2 loops.
    - Repair the smallest artifact that caused the issue.
    - Re-run validation after each repair.

11. **Final Report**
    - Summarize final output, artifacts, validation, reviewer status, and known
      limitations.

## Artifact Discipline

- JSON artifacts must be parseable JSON, not Markdown-fenced JSON.
- Stable IDs are mandatory: `F001`, `S01`, `V001`.
- Do not renumber IDs during targeted repairs unless unavoidable.
- When uncertain, add a warning field or open-question note rather than a claim.

## Stop Conditions

Stop and ask the user if:

- source files are missing;
- the source lacks enough content for requested slide count;
- the requested style conflicts with academic/professional constraints;
- validation still fails after the configured repair iterations;
- source fidelity requires a domain judgment not supported by the text.

## Commands

Preflight/validation:

```bash
python scripts/visualizer/validate_visualizer.py --config visualizer.config.json
```

Prepare run:

```bash
python scripts/visualizer/prepare_visualizer_run.py --config visualizer.config.json
```

Render deck:

```bash
python scripts/visualizer/render_deck.py --config visualizer.config.json --storyboard build/visualizer/<run_id>/storyboard.json --visual-plan build/visualizer/<run_id>/visual_plan.json
```

Validate full run:

```bash
python scripts/visualizer/validate_visualizer.py --config visualizer.config.json --fact-map build/visualizer/<run_id>/fact_map.json --storyboard build/visualizer/<run_id>/storyboard.json --visual-plan build/visualizer/<run_id>/visual_plan.json --html presentations/<slug>.html
```

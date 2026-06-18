# Validation And Review

Validation is deterministic and dependency-free. Review is optional but useful
when agents produce planning artifacts or final HTML.

## Config Validation

```bash
agentic-presentation validate visualizer.config.json
```

This checks the config object, required fields, source paths, slug format, style,
math mode, integer fields, and repair-loop cap.

## Artifact Validation

```bash
agentic-presentation validate visualizer.config.json \
  --fact-map build/visualizer/<run-id>/fact_map.json \
  --storyboard build/visualizer/<run-id>/storyboard.json \
  --visual-plan build/visualizer/<run-id>/visual_plan.json
```

This checks fact IDs, slide IDs, allowed slide types and layouts, source fact
references, slide density, visual IDs, safe SVG requirements, captions, and
storyboard-to-visual references.

## HTML Validation

```bash
agentic-presentation validate visualizer.config.json \
  --fact-map build/visualizer/<run-id>/fact_map.json \
  --storyboard build/visualizer/<run-id>/storyboard.json \
  --visual-plan build/visualizer/<run-id>/visual_plan.json \
  --html presentations/<slug>.html \
  --json-out build/visualizer/<run-id>/validation_report.json
```

HTML validation checks structural head elements, slide sections, duplicate IDs,
navigation/progress tokens, locked style tokens, MathJax consistency, placeholders,
raw Markdown fences, and banned marketing language.

## Report Shape

The CLI prints JSON:

```json
{
  "status": "pass",
  "errors": [],
  "warnings": []
}
```

The exit code is `0` on `pass` and `1` on `fail`.

## Errors Versus Warnings

Errors block publication. Examples:

- invalid config;
- missing source file;
- duplicate or malformed fact/slide/visual IDs;
- substantive slide with no source facts when required;
- unsafe inline SVG;
- storyboard references a missing visual;
- HTML has TODO or raw Markdown fences.

Warnings should be reviewed. Examples:

- slide number differs from expected order;
- source file referenced by a fact is not available locally;
- rendered slide count differs from storyboard count.

## Reviewer Gate

When using OpenCode, `visualizer-reviewer` should produce `deck_review.json` after
deterministic validation passes. The reviewer looks at:

1. source fidelity;
2. academic tone;
3. slide density;
4. visual clarity;
5. math and citations;
6. HTML functionality;
7. professional warm-deck style.

Treat blocking findings as required repairs. Treat nonblocking findings as
publication judgment calls.

## Repair Strategy

Repair the smallest artifact that caused the problem:

| Finding | Usually repair |
|---|---|
| unsupported claim | `fact_map.json` or `storyboard.json` |
| missing `source_fact_ids` | `storyboard.json` |
| unknown visual reference | `storyboard.json` or `visual_plan.json` |
| unsafe SVG | `visual_plan.json` |
| bad HTML after render | storyboard/visual plan first, then rerender |
| style token missing after hand edit | HTML/template edit |

Avoid full rewrites unless the source, fact map, or deck arc is fundamentally
wrong.

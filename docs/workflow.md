# Workflow

The visualizer workflow uses intermediate artifacts rather than direct Markdown
to HTML generation.

1. `source_manifest.json`
2. `fact_map.json`
3. `storyboard.json`
4. `visual_plan.json`
5. generated HTML deck
6. `validation_report.json`
7. optional `deck_review.json`

This makes weaker or cheaper models safer: they fill narrow JSON contracts, and
deterministic validation catches many mistakes before publication.

## Phase 0: Configure The Run

Start from `visualizer.config.example.json` or a starter config created by
`agentic-presentation init`. The config defines the title, source files, output
path, audience, target slide count, style, math mode, density limits, review loop
limit, build root, and validation strictness.

Important conventions:

- source and output paths are resolved relative to the project root unless they
  are absolute paths;
- `slug` must be lowercase kebab-case;
- `style` is currently `warm-academic-deck`;
- `math` is either `none` or `mathjax-svg`;
- `review_iterations` must be no more than five.

## Phase 1: Preflight Validation

Run config-only validation before reading or transforming sources:

```bash
agentic-presentation validate visualizer.config.json
```

This catches missing source files, invalid slugs, unsupported style or math
modes, non-integer limits, and review loops that exceed the hard cap.

## Phase 2: Prepare The Manifest

Prepare creates the run directory and records reproducibility metadata:

```bash
agentic-presentation prepare visualizer.config.json --run-id <run-id>
```

Outputs under `build_root/<run-id>/`:

- `source_manifest.json`: source paths, SHA-256 hashes, line counts, character
  counts, and simple YAML-style frontmatter;
- `config.snapshot.json`: the exact config used for the run.

## Phase 3: Extract The Fact Map

`fact_map.json` is the traceability layer. Each fact is atomic, source-linked,
and typed as a definition, cited result, source claim, synthesis, hypothesis,
limitation, open question, or reference.

Good fact maps make later repairs local: if a slide overclaims, you can fix the
fact, slide, or citation without rewriting the deck.

## Phase 4: Build The Storyboard

`storyboard.json` turns source facts into a presentation narrative. Each
substantive slide should include:

- stable `slide_id` and ordered `slide_number`;
- schema-approved `slide_type` and `layout`;
- one concise takeaway;
- body items within the configured density limits;
- `source_fact_ids` for substantive claims;
- citations where the source supplies them;
- optional `visual_ref` IDs that point to planned visuals.

## Phase 5: Plan Visuals

`visual_plan.json` gives each visual a stable `visual_id`, purpose, caption, alt
text, and source facts. The deterministic renderer currently supports safe inline
SVG visuals from the visual plan.

Prefer original explanatory diagrams over copied figures unless you have explicit
permission to reuse the source figure.

## Phase 6: Render HTML

Render with the package CLI whenever possible:

```bash
agentic-presentation render visualizer.config.json \
  --storyboard build/visualizer/<run-id>/storyboard.json \
  --visual-plan build/visualizer/<run-id>/visual_plan.json
```

The renderer uses the packaged warm academic deck template. It preserves slide
IDs, `data-facts` provenance attributes, captions, citations, and MathJax setup
when math is enabled or equations are present.

## Phase 7: Validate, Review, Repair

Validate the full artifact set and HTML:

```bash
agentic-presentation validate visualizer.config.json \
  --fact-map build/visualizer/<run-id>/fact_map.json \
  --storyboard build/visualizer/<run-id>/storyboard.json \
  --visual-plan build/visualizer/<run-id>/visual_plan.json \
  --html presentations/<slug>.html \
  --json-out build/visualizer/<run-id>/validation_report.json
```

If using OpenCode, ask the reviewer for `deck_review.json` after deterministic
validation passes. Repair the smallest failing artifact, rerun validation, and
stop after the configured `review_iterations` limit.

## Stop And Ask

Stop rather than guessing when:

- a configured source file is missing;
- the source is too thin for the requested slide count;
- citations, theorem names, or paper results are ambiguous;
- a requested visual would require copying a figure without permission;
- validation still fails after the configured repair loops;
- a domain-specific judgment is needed but unsupported by the source text.

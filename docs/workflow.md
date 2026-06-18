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

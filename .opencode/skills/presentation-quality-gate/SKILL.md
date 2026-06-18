---
name: presentation-quality-gate
description: Use when validating or reviewing generated academic HTML presentations for source fidelity, density, tone, visuals, math, citations, and navigation.
---

# Presentation Quality Gate

Use this skill before declaring a generated deck complete.

## Required Pass Criteria

### Source Fidelity

- Every substantive slide has `source_fact_ids`.
- Citations in slide text match source citations.
- Synthesis is labeled as synthesis, not as established literature.
- Limitations remain visible and are not softened into claims of success.

### Academic Tone

Reject promotional language, including:

- revolutionary;
- game-changing;
- unlock;
- unleash;
- supercharge;
- seamless;
- cutting-edge;
- transformative;
- breakthrough, unless the source itself uses it in a cited title/context.

Prefer precise language:

- “The construction combines...”
- “The cited result establishes...”
- “The open issue is...”
- “The limitation is...”

### Density

- No slide exceeds configured `max_words_per_slide` unless it is references or
  appendix.
- No slide exceeds configured `max_bullets_per_slide`.
- Avoid more than one large equation per slide.
- Avoid mixing large diagram + table + dense bullets on the same slide.

### Visual Clarity

- Each visual has a caption and alt text.
- Each visual supports the slide takeaway.
- Semantic colors are consistent.
- Labels are readable and short.
- Arrows have clear direction and meaning.

### Math and Citations

- MathJax included when TeX is present.
- Display equations are not clipped.
- Citations are not hidden in tiny text when central to the claim.
- References or bibliography slide exists when citations appear.

### HTML Functionality

- HTML has a doctype, title, viewport, and UTF-8 meta tag.
- Slide count is plausible relative to config.
- Keyboard navigation works.
- TOC/menu works if included.
- Progress indicator and counter update.
- No duplicate IDs.
- No raw Markdown fences.
- No TODO/lorem placeholder content.

## Review Output

Use structured findings:

```json
{
  "category": "source_fidelity",
  "severity": "blocking",
  "slide_id": "S07",
  "finding": "Claim about formal guarantees lacks a supporting fact_id.",
  "repair": "Either cite a fact from the source or reword as an open limitation."
}
```

## Repair Principle

Repair the smallest artifact that caused the failure:

- source issue → ask user;
- missing fact → `fact_map.json`;
- narrative/density issue → `storyboard.json`;
- visual issue → `visual_plan.json`;
- rendering issue → template/HTML;
- reviewer disagreement → `deck_review.json` and targeted repair note.

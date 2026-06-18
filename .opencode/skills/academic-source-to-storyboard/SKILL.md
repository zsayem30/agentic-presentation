---
name: academic-source-to-storyboard
description: Use when converting academic Markdown sources into fact_map.json and storyboard.json for a professional HTML presentation.
---

# Academic Source To Storyboard

Use this skill to compress one or more Markdown files into a traceable academic
slide narrative.

## Principles

- Slides are not a summary dump. A slide deck is an argument with pacing.
- Every substantive claim must trace to source text.
- Preserve claim type: cited result, source claim, synthesis, hypothesis,
  limitation, open question, or definition.
- Long derivations belong in speaker notes or appendix slides, not dense main
  slides.

## Fact Extraction

Create `fact_map.json` before storyboarding.

Each fact should be:

- atomic: one claim, definition, equation, limitation, reference, or open issue;
- source-linked with file and line range;
- classified by claim type;
- citation-preserving when source citations exist;
- safe to reuse on one or more slides.

Recommended fact IDs:

```text
F001, F002, F003, ...
```

Claim types:

- `definition`
- `paper_result`
- `source_claim`
- `synthesis`
- `hypothesis`
- `limitation`
- `open_question`
- `reference`

## Storyboard Shape

The storyboard should contain:

- deck metadata;
- ordered slides;
- a clear section structure;
- slide type and layout;
- title and one-sentence takeaway;
- short body bullets or paragraphs;
- equations only when pedagogically necessary;
- citations and `source_fact_ids`;
- suggested `visual_ref` for diagrams.

## Academic Narrative Pattern

For research/lecture decks, prefer this arc:

1. title and scope;
2. motivation / problem tension;
3. key object or thesis in one picture;
4. background ingredients;
5. gap or obstacle;
6. construction / method;
7. concrete example;
8. limitations / assumptions;
9. takeaways and open questions;
10. references / appendix.

## Slide Density Defaults

- Title slide: title, subtitle, 2--4 metadata chips.
- Content slide: 40--75 words.
- Bullet slide: maximum 5 bullets.
- Equation slide: one focal equation plus plain-English reading.
- Diagram slide: diagram + caption + at most 3 explanatory bullets.
- Comparison slide: 2--4 rows, 2--4 columns.

## Visual Suggestions

Prefer visuals when the source contains:

- pipelines or transformations;
- automata or state transitions;
- comparison of literatures;
- algorithmic steps;
- equations with interpretable components;
- warnings/limitations that need contrast;
- timelines or dependency structures.

Do not suggest visuals just to decorate slides.

## Forbidden Moves

- Do not create citations absent from the source.
- Do not promote a proposed synthesis to established paper result.
- Do not turn limitations into solved claims.
- Do not merge conflicting facts without marking the tension.
- Do not use promotional phrasing.

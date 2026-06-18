---
name: math-citations-and-claims
description: Use when handling TeX math, citations, references, and claim provenance in academic presentation artifacts or HTML decks.
---

# Math, Citations, And Claims

Use this skill to protect academic integrity.

## MathJax

For math-heavy decks, configure MathJax before loading the script:

```html
<script>
window.MathJax = {
  tex: {
    inlineMath: [['\\(','\\)']],
    displayMath: [['\\[','\\]']],
    processEscapes: true
  },
  svg: { fontCache: 'global' },
  options: { skipHtmlTags: ['script','noscript','style','textarea','pre','code'] }
};
</script>
<script defer src="https://cdnjs.cloudflare.com/ajax/libs/mathjax/3.2.2/es5/tex-svg.min.js"></script>
```

Prefer `\(...\)` for inline math and `\[...\]` for display math in generated
HTML. If source Markdown uses `$$...$$`, convert to `\[...\]`.

## Equation Slides

An equation slide should include:

- one focal equation;
- a short “reading” in plain English;
- cited source facts;
- no more than three explanatory bullets.

## Citation Preservation

- Preserve citation labels exactly as source uses them: `[1]`, `[29]`, etc.
- Do not fabricate bibliography entries.
- If the source has references, put a compact references or appendix slide at
  the end.
- If multiple source files use conflicting citation numbering, mark the conflict
  in `fact_map.json` warnings instead of silently merging.

## Claim Types

Classify claims explicitly:

- `definition`: terminology or notation introduced by the source.
- `paper_result`: a result attributed to a cited paper.
- `source_claim`: claim made by the source document.
- `synthesis`: new composition or interpretation made by the source author.
- `hypothesis`: plausible but not established.
- `limitation`: boundary, caveat, assumption, or failure mode.
- `open_question`: unresolved issue.
- `reference`: bibliographic item.

## Claim Wording

Use modest academic verbs:

- “shows” only when the cited source clearly demonstrates something;
- “argues” for interpretive claims;
- “suggests” for weaker evidence;
- “proposes” for research directions;
- “requires” only when the source states a requirement.

Avoid:

- “proves” unless the source contains a proof;
- “solves” unless the stated problem is fully solved;
- “guarantees” for learned systems unless formal assumptions are stated;
- promotional adjectives.

## Validation Heuristic

Block a slide if it contains a substantive claim with no `source_fact_ids`, no
citation, and no explicit `claim_type` justifying that it is navigational or
introductory.

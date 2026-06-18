---
name: academic-visualization-svg
description: Use when planning or generating original inline SVG diagrams for academic HTML presentations from Markdown concepts, Mermaid sketches, automata, pipelines, equations, or comparisons.
---

# Academic Visualization SVG

Use this skill when the deck needs explanatory visuals.

## Purpose

Create visuals that clarify structure, not decorative graphics. A visual should
answer one of these questions:

- What are the objects and arrows?
- What changes over time or across states?
- Which components are being compared?
- Where is the bottleneck, gap, or limitation?
- How does an equation decompose into interpretable parts?

## Supported Visual Types

- pipeline / dataflow;
- automaton / state machine;
- product-state sketch;
- concept map;
- comparison matrix;
- layered architecture;
- timeline;
- reachability or safe-set schematic;
- algorithm steps;
- dependency graph.

## Mermaid Conversion

If the source contains Mermaid, do not embed Mermaid by default. Convert it to a
polished inline SVG that follows the deck palette.

Preserve:

- nodes;
- edges;
- labels;
- semantic grouping;
- directionality.

Improve:

- spacing;
- typography;
- captions;
- legends;
- semantic colors;
- accessibility labels.

## SVG Rules

- Inline `<svg>` only.
- Include `viewBox`.
- Use CSS variables where possible.
- Use 1.4--2px strokes.
- Use rounded rectangles and simple paths.
- Keep labels short.
- Use mono labels for node names and serif/sans for captions outside SVG.
- No script, event handlers, external images, or embedded base64.

## Caption Contract

Every visual needs:

- `purpose`: why this visual is on the slide;
- `caption`: what the audience should learn;
- `alt_text`: concise accessibility description;
- `source_fact_ids`: facts supporting the visual.

Good caption:

> The temporal-logic state `q` and latent state `z` meet only at the safety
> value; neither input alone determines whether the proposed action preserves
> future satisfaction.

Bad caption:

> A beautiful diagram of the architecture.

## Semantic Color Discipline

Use consistent meanings within a deck. If blue represents automata on slide 3,
blue should not represent failures on slide 8.

## When Not To Visualize

Avoid a new diagram when:

- a simple equation reading is clearer;
- the slide already has a dense table;
- the source does not support the structure;
- the diagram would require unsupported details.

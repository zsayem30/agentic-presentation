---
name: html-academic-deck-style
description: Use when generating or repairing standalone HTML academic slide decks that must match the project examples and html-effectiveness visual language.
---

# HTML Academic Deck Style

Use this skill for HTML/CSS structure, typography, components, and interaction.

## Visual Identity

The deck should feel like the examples in `examples/` while preserving the warm,
minimal language of `format/html-effectiveness/`.

Core traits:

- warm paper background;
- high-contrast but soft near-black text;
- serif display headings;
- readable serif body for lecture decks;
- mono labels, counters, citations, and small metadata;
- restrained accent colors with semantic meaning;
- flat inline SVG diagrams;
- generous whitespace.

## Fonts

Preferred online stack:

- Display: `Fraunces`
- Body: `Newsreader`
- Mono: `IBM Plex Mono`

Fallback stack:

- Display/body: Georgia, Times New Roman, serif
- Mono: ui-monospace, SF Mono, Menlo, Consolas, monospace

## Palette

Use CSS variables rather than hard-coded colors:

```css
--bg: #F4EEE2;
--bg2: #FBF8F1;
--panel: #FBF8F1;
--panel2: #EFE7D5;
--ink: #221D16;
--muted: #5C5446;
--faint: #8A8172;
--line: #DBD2BF;
--line2: #C6BBA4;
--blue: #2D63C8;
--green: #1A7A5E;
--gold: #B5780C;
--red: #C03A33;
--violet: #6B45C2;
```

Semantic color examples:

- blue: automata, formal structure, primary process;
- green: safety/success/valid continuation;
- gold: system action, key token, highlighted obligation;
- red: violation, sink, failure, limitation;
- violet: synthesis, value function, abstraction.

## Deck Shell

Default target:

- 16:9 stage (`1280px × 720px`) scaled to viewport;
- top bar with deck title and section label;
- bottom progress bar, counter, and keyboard hint;
- optional TOC/menu overlay;
- keyboard navigation: arrows, space, home/end, `t` for TOC;
- reduced-motion support.

## Components

Allowed components:

- title slide;
- section divider;
- two-column concept slide;
- cards and definition boxes;
- theorem/claim/limitation callouts;
- equation blocks with plain-English reading;
- comparison table;
- process steps;
- inline SVG figure with caption;
- references slide;
- appendix slide.

## Readability Rules

- Main title: 42--72px depending on slide role.
- Content heading: 28--42px.
- Body text: 17--22px.
- Captions and labels: 11--14px mono.
- Avoid more than two levels of hierarchy on a slide.
- Prefer sentence case, not title-case everywhere.

## Professional Tone In UI

Labels should be restrained:

- “Motivation” not “The Big Opportunity”.
- “Limitation” not “Watch out!”.
- “Synthesis” not “Breakthrough”.
- “Open question” not “What’s next?”.

## HTML Rules

- One standalone `.html` file.
- Inline CSS and JS.
- Use inline SVG, not canvas, for academic diagrams.
- Do not require a build step.
- Keep JavaScript limited to navigation and simple interaction.
- Include `data-facts` attributes on slides when source facts exist.

# Prompting Guide

The repository root includes a full prompt-only guide at `USER_PROMPT_GUIDE.md`.
This page summarizes the most common OpenCode prompts.

## Start A Run

```text
/visualize visualizer.config.json
```

## Ask For A Config

```text
Create a `visualizer.config.json` for a 20-minute academic talk from
`source/my-report.md`. Use the warm academic deck style, MathJax SVG, about 12
slides, citations required, captions required, and two review iterations. Keep
local generated outputs under `presentations/` and `build/visualizer/`.
```

## Ask For Source-Grounded Planning

```text
Read only the source files listed in `visualizer.config.json`. Create a fact map
and storyboard for a concise academic talk. Every substantive slide must cite
source fact IDs. If a claim is ambiguous, add a warning instead of inventing
support.
```

## Ask For Visuals

```text
Create a `visual_plan.json` for the current storyboard. Use original inline SVG
diagrams only. Every visual must have a purpose, caption, alt text, and source
fact IDs. Do not copy figures from papers or screenshots.
```

## Ask For Targeted Repair

```text
Repair only the current validation failures. Keep existing IDs stable, preserve
supported claims, change the smallest artifact necessary, rerun validation, and
summarize exactly what changed.
```

## Ask For Review

```text
Ask `visualizer-reviewer` to produce `deck_review.json` for the rendered deck.
Use status `pass`, `revise`, or `fail`; separate blocking findings from
nonblocking findings; and provide targeted repair instructions only.
```

For a complete phase-by-phase prompt cookbook, read `USER_PROMPT_GUIDE.md` in the
repository root.

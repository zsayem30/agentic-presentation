# FAQ

## Does The Core Package Require OpenCode?

No. The CLI and tests work without OpenCode. OpenCode agents and skills are an
optional orchestration profile.

## Does The Core Package Require Agent-Wiki?

No. Project memory is an optional overlay for projects that already use a
compatible `agent-wiki/` subsystem.

## Can I Use The CLI Without Agents?

Yes. You can validate configs, prepare manifests, render from existing artifacts,
and validate HTML entirely from the CLI. You or another tool still need to create
`fact_map.json`, `storyboard.json`, and `visual_plan.json`.

## Why Not Generate HTML Directly From Markdown?

The artifact workflow makes review and repair local. It is easier to catch an
unsupported claim in `storyboard.json` than after a model has free-written a
large HTML deck.

## Can I Use External Images?

The deterministic renderer currently focuses on inline SVG visuals in
`visual_plan.json`. If you hand-edit HTML or extend the renderer, keep licensing,
attribution, accessibility, and publication hygiene explicit.

## Can I Copy Paper Figures?

Only when the source license or explicit permission allows it. The preferred
workflow is to create original explanatory diagrams linked to source facts.

## Where Do Generated Decks Go?

The config controls `output_html`. Local projects usually write to
`presentations/<slug>.html`; sanitized examples can live under
`examples/outputs/`.

## Why Does Validation Reject Marketing Language?

The project targets academic and technical presentations. Words such as
"revolutionary", "game-changing", "unlock", and "supercharge" are usually
signals that the deck needs more precise wording.

## What If My Source Has No Citations?

You can still make a deck from source claims, but do not invent references.
Either mark facts as `source_claim`, add source material with citations, or relax
local citation requirements only if that matches your use case.

## What Should I Commit?

Commit source code, docs, schemas, templates, tests, and sanitized examples.
Avoid committing private sources, local configs, `build/`, unsanitized
`presentations/`, dependency folders, and memory workspaces.

# Roadmap

This is a lightweight roadmap, not a promise of release dates.

## Current Focus

- Keep the core package deterministic and independent of optional integrations.
- Maintain schema-driven artifact contracts for source traceability.
- Provide a reliable OpenCode workflow for academic Markdown-to-HTML decks.
- Keep publication hygiene strong for examples, generated decks, and local
  project-memory artifacts.

## Likely Near-Term Improvements

- Richer JSON Schemas for fact maps, storyboards, visual plans, and reviews.
- More example decks and sanitized source fixtures.
- Additional renderer components for tables, timelines, comparison diagrams, and
  appendix-heavy decks.
- Better validation messages with repair hints.
- More package tests around config edge cases and artifact failures.

## Possible Future Directions

- Multiple deck styles while preserving the same artifact contracts.
- Optional speaker notes export.
- PDF export guidance through browser print workflows.
- More accessible visual components and keyboard interaction tests.
- Integration recipes for CI documentation builds and deck preview publishing.

## Non-Goals For The Core Package

- Requiring OpenCode.
- Requiring `agent-wiki` or any project-memory subsystem.
- Bundling private source corpora.
- Making unsupported factual claims from source text.
- Turning the renderer into a general web app build system.

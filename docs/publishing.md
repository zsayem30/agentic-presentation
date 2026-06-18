# Publishing Checklist

Use this checklist before publishing the package, documentation, or example
decks.

## Code And Package

- run `python -m pytest`;
- run `agentic-presentation validate visualizer.config.example.json`;
- ensure `src/agentic_presentation/` has no optional memory references;
- verify package metadata in `pyproject.toml`;
- verify license and notice files;
- verify third-party example attribution.

## Documentation

- build docs locally with warnings treated as errors when possible:

  ```bash
  python -m sphinx -W -b html docs docs/_build/html
  ```

- verify `.readthedocs.yaml` points to `docs/conf.py`;
- make sure new documentation does not imply OpenCode or `agent-wiki` are core
  dependencies;
- keep user prompt examples prompt-oriented and avoid exposing private project
  paths.

## Generated Artifacts

- remove `.DS_Store`, `__pycache__/`, `.pytest_cache/`, and local generated
  outputs;
- do not publish local `visualizer.config.json` unless intentionally sanitized;
- keep generated decks only under `examples/outputs/` if sanitized;
- do not commit private `source/`, `presentations/`, `build/`, `results/`, or
  `figures/` directories;
- do not publish local OpenCode dependency folders such as `.opencode/node_modules/`.

## Deck Review

- verify every substantive slide has source facts or citations;
- verify every visual has a purpose, caption, and alt text;
- verify the HTML has navigation, progress, and no raw Markdown fences;
- verify no TODO, lorem ipsum, or marketing terms remain;
- if a project-memory overlay is installed, preserve only a concise handoff, not
  the entire generated deck, unless the user explicitly wants that artifact in
  memory.

## Release Hygiene

Before committing, review `git status`, `git diff`, and recent commits. Stage
only intended public files.

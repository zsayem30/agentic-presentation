# Contributing

Thank you for contributing to `agentic-presentation`.

## Development Setup

```bash
python -m pip install -e .[dev]
python -m pytest
```

## Boundaries

- Keep `src/agentic_presentation/` standalone.
- Do not add required OpenCode or project-memory dependencies to the core
  package.
- Keep generated decks out of the repository unless they are sanitized examples
  under `examples/outputs/`.

## Tests

Add or update tests for:

- config validation;
- manifest preparation;
- renderer smoke behavior;
- HTML validation;
- modularity boundaries.

# Publishing Checklist

Before publishing:

- run `python -m pytest`;
- run `agentic-presentation validate visualizer.config.example.json`;
- ensure `src/agentic_presentation/` has no optional memory references;
- remove `.DS_Store`, `__pycache__/`, and local generated outputs;
- keep generated decks only under `examples/outputs/` if sanitized;
- verify license and notice files;
- verify third-party example attribution.

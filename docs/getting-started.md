# Getting Started

Install from source:

```bash
python -m pip install -e .
```

Validate the example config:

```bash
agentic-presentation validate visualizer.config.example.json
```

Prepare a run directory:

```bash
agentic-presentation prepare visualizer.config.example.json --run-id smoke-test
```

The generated `source_manifest.json` records source hashes, line counts, and
frontmatter metadata.

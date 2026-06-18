# Repository Layout

```text
agentic-presentation/
|-- src/agentic_presentation/       core package
|-- integrations/opencode/          standalone OpenCode profile
|-- integrations/agent-wiki/        optional project-memory overlay
|-- .opencode/                      development OpenCode agents and skills
|-- visualizer/                     legacy schema/template location
|-- scripts/visualizer/             legacy wrapper commands
|-- examples/                       sanitized examples
|-- docs/                           Sphinx/Read the Docs site
|-- tests/                          deterministic tests
|-- visualizer.config.example.json  sanitized example config
`-- README.md
```

## Core Package

`src/agentic_presentation/` contains the importable package and must remain
independent of optional orchestration or project-memory layers.

Important modules:

| Module | Purpose |
|---|---|
| `cli.py` | Console command entry point. |
| `init_project.py` | Starter profile installer. |
| `prepare.py` | Run directory and source manifest creation. |
| `render.py` | Warm academic HTML renderer. |
| `validate.py` | Dependency-free config, artifact, and HTML validation. |
| `io.py` | JSON and path helpers. |

## Schemas And Templates

Packaged schemas live under `src/agentic_presentation/schemas/`. The packaged
HTML template lives under `src/agentic_presentation/templates/`.

The `visualizer/` directory preserves legacy schema/template paths used by early
adopters.

## Optional Integrations

`integrations/opencode/` contains the standalone visualizer OpenCode profile.

`integrations/agent-wiki/` contains only the optional memory overlay. It should
not be imported by the core package.

## Generated And Local Files

Publication hygiene rules intentionally ignore local/private outputs:

- `build/`
- `presentations/`
- local `visualizer.config.json`
- private `source/` and `format/`
- `results/`
- `figures/`
- `.opencode/node_modules/`
- local `agent-wiki/`

Sanitized generated decks may be committed under `examples/outputs/`.

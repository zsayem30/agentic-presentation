# Installation

`agentic-presentation` can be used as a standalone Python package, or installed
with optional OpenCode files in a project that wants agent-assisted deck creation.

## Clone And Install

```bash
git clone https://github.com/zsayem30/agentic-presentation
cd agentic-presentation
python -m pip install -e .[dev]
```

The core package currently has no runtime dependencies. The `dev` extra installs
pytest for local checks.

## Verify The Checkout

```bash
agentic-presentation validate visualizer.config.example.json
agentic-presentation prepare visualizer.config.example.json --run-id smoke-test
python -m pytest
```

The `prepare` command writes ignored/generated run metadata under
`build/visualizer/smoke-test/`.

## Console Script And Module Form

The installed console script is:

```bash
agentic-presentation --help
```

If the console script is not on your `PATH`, use module form:

```bash
python -m agentic_presentation.cli --help
```

## Initialize A Project

In any project that should generate decks, run one of the init profiles:

```bash
agentic-presentation init --profile standalone --project-root path/to/project
agentic-presentation init --profile opencode --project-root path/to/project
agentic-presentation init --profile opencode-agent-wiki --project-root path/to/project
```

Use `--overwrite` only when you intentionally want starter files to replace
existing files.

## Optional OpenCode Use

After initializing with `opencode` or `opencode-agent-wiki`, start OpenCode from
the presentation project root:

```bash
opencode
```

Then use:

```text
/visualize visualizer.config.json
```

OpenCode is not required for the package CLI or tests.

## Optional Project Memory

The `opencode-agent-wiki` profile is only for projects that already use a
compatible `agent-wiki/` memory subsystem. It adds handoff instructions and
memory commands, but the core package remains independent.

## Local Generated Files

The repository intentionally ignores local outputs such as:

- `build/`
- `presentations/`
- local `visualizer.config.json`
- private `source/` and `format/`
- `.opencode/node_modules/`
- local `agent-wiki/`

Only sanitized examples under `examples/outputs/` should be committed.

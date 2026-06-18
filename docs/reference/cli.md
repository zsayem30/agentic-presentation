# CLI Reference

The console script is `agentic-presentation`. Module form is also available:

```bash
python -m agentic_presentation.cli <command> ...
```

## `validate`

Validate a config and optional artifacts.

```bash
agentic-presentation validate CONFIG \
  [--fact-map FACT_MAP] \
  [--storyboard STORYBOARD] \
  [--visual-plan VISUAL_PLAN] \
  [--html HTML] \
  [--project-root PROJECT_ROOT] \
  [--json-out JSON_OUT]
```

Examples:

```bash
agentic-presentation validate visualizer.config.example.json
agentic-presentation validate visualizer.config.json \
  --fact-map build/visualizer/run/fact_map.json \
  --storyboard build/visualizer/run/storyboard.json \
  --visual-plan build/visualizer/run/visual_plan.json \
  --html presentations/my-talk.html
```

The command prints a JSON report and exits `0` on pass or `1` on fail.

## `prepare`

Prepare a run directory and source manifest.

```bash
agentic-presentation prepare CONFIG [--run-id RUN_ID] [--project-root PROJECT_ROOT]
```

Outputs:

- `build_root/<run-id>/source_manifest.json`
- `build_root/<run-id>/config.snapshot.json`

If `--run-id` is absent, the command derives one from the config slug and a UTC
timestamp.

## `render`

Render an HTML deck from storyboard artifacts.

```bash
agentic-presentation render CONFIG \
  --storyboard STORYBOARD \
  [--visual-plan VISUAL_PLAN] \
  [--output OUTPUT] \
  [--project-root PROJECT_ROOT] \
  [--template TEMPLATE]
```

If `--output` is absent, the command uses `output_html` from the config. If
`--template` is absent, the packaged warm academic deck template is used.

## `init`

Install starter files for a project profile.

```bash
agentic-presentation init \
  [--profile standalone|opencode|opencode-agent-wiki] \
  [--project-root PROJECT_ROOT] \
  [--overwrite]
```

Profiles:

| Profile | Writes |
|---|---|
| `standalone` | Example config and local folders. |
| `opencode` | Standalone files plus OpenCode config, agents, and skills. |
| `opencode-agent-wiki` | OpenCode profile plus optional project-memory overlay files. |

Use `--overwrite` carefully. Without it, existing files are preserved.

## Legacy Wrappers

Early repository layouts used wrappers under `scripts/visualizer/`. They remain
for compatibility, but new documentation should prefer the package CLI.

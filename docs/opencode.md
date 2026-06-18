# OpenCode Integration

The OpenCode integration is optional.

Install it in a project with:

```bash
agentic-presentation init --profile opencode
```

This installs a standalone `agent-visualizer` profile and `/visualize` command.
It does not require project-memory tooling.

## What Gets Installed

The `opencode` profile copies:

```text
opencode.json
.opencode/agents/
.opencode/skills/
```

The profile is a workflow orchestrator. It does not add required dependencies to
`src/agentic_presentation/`, and it should not include project-memory commands or
curator agents.

## Main Command

From the target presentation project root:

```text
/visualize visualizer.config.json
```

If no config path is supplied, the command first checks for
`visualizer.config.json` and otherwise tells the user to copy or create one from
the example config.

The command asks `agent-visualizer` to:

1. validate the config;
2. prepare a run directory;
3. create or repair `fact_map.json`, `storyboard.json`, and `visual_plan.json`;
4. render the deck;
5. validate the artifacts and HTML;
6. request reviewer feedback;
7. run targeted repairs only, bounded by `review_iterations`.

## Agents

| Agent | Mode | Responsibility |
|---|---|---|
| `agent-visualizer` | primary | Orchestrates the full Markdown-to-HTML workflow. |
| `visualizer-content-planner` | subagent | Extracts `fact_map.json` and `storyboard.json`; does not write HTML. |
| `visualizer-html-builder` | subagent | Builds or repairs the final HTML from approved artifacts. |
| `visualizer-reviewer` | subagent | Produces read-only `deck_review.json` feedback. |

## Skills

The workflow uses these skills when planning, rendering, reviewing, or repairing:

- `visualizer-workflow-protocol`
- `academic-source-to-storyboard`
- `academic-visualization-svg`
- `html-academic-deck-style`
- `math-citations-and-claims`
- `presentation-quality-gate`

## Prompting Pattern

Use the command for complete runs:

```text
/visualize visualizer.config.json
```

Use natural-language prompts for targeted repairs:

```text
Repair only the validation failures in `build/visualizer/<run-id>/storyboard.json`.
Keep slide IDs stable, preserve all existing supported claims, and rerun full
artifact validation when done.
```

See [Prompting Guide](prompting-guide.md) and the repository-level
`USER_PROMPT_GUIDE.md` for longer prompt recipes.

## Permission Boundary

OpenCode agents may coordinate files and tools, but the core package remains
standalone. Avoid adding imports, prompts, or memory-handoff assumptions under
`src/agentic_presentation/`.

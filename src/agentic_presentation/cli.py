"""Command-line interface for agentic-presentation."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .init_project import init_project
from .init_project import MEMORY_PROFILE
from .prepare import prepare_run
from .render import render_deck
from .validate import validate_run


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="agentic-presentation", description="Generate and validate academic HTML presentations.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_validate = sub.add_parser("validate", help="Validate a config and optional artifacts.")
    p_validate.add_argument("config", help="Visualizer config JSON.")
    p_validate.add_argument("--fact-map")
    p_validate.add_argument("--storyboard")
    p_validate.add_argument("--visual-plan")
    p_validate.add_argument("--html")
    p_validate.add_argument("--project-root", default=".")
    p_validate.add_argument("--json-out")

    p_prepare = sub.add_parser("prepare", help="Prepare a run directory and source manifest.")
    p_prepare.add_argument("config", help="Visualizer config JSON.")
    p_prepare.add_argument("--run-id")
    p_prepare.add_argument("--project-root", default=".")

    p_render = sub.add_parser("render", help="Render an HTML deck from storyboard artifacts.")
    p_render.add_argument("config", help="Visualizer config JSON.")
    p_render.add_argument("--storyboard", required=True)
    p_render.add_argument("--visual-plan")
    p_render.add_argument("--output")
    p_render.add_argument("--project-root", default=".")
    p_render.add_argument("--template")

    p_init = sub.add_parser("init", help="Install starter files for a project profile.")
    p_init.add_argument("--profile", choices=["standalone", "opencode", MEMORY_PROFILE], default="standalone")
    p_init.add_argument("--project-root", default=".")
    p_init.add_argument("--overwrite", action="store_true")

    args = parser.parse_args(argv)
    if args.command == "validate":
        report = validate_run(
            config_path=Path(args.config),
            project_root=Path(args.project_root),
            fact_map_path=Path(args.fact_map) if args.fact_map else None,
            storyboard_path=Path(args.storyboard) if args.storyboard else None,
            visual_plan_path=Path(args.visual_plan) if args.visual_plan else None,
            html_path=Path(args.html) if args.html else None,
            json_out=Path(args.json_out) if args.json_out else None,
        )
        print(json.dumps(report, indent=2))
        return 0 if report["status"] == "pass" else 1
    if args.command == "prepare":
        result = prepare_run(Path(args.config), Path(args.project_root), args.run_id)
        print(json.dumps(result, indent=2))
        return 0
    if args.command == "render":
        result = render_deck(
            config_path=Path(args.config),
            storyboard_path=Path(args.storyboard),
            project_root=Path(args.project_root),
            visual_plan_path=Path(args.visual_plan) if args.visual_plan else None,
            output_path=Path(args.output) if args.output else None,
            template_path=Path(args.template) if args.template else None,
        )
        print(json.dumps(result, indent=2))
        return 0
    if args.command == "init":
        result = init_project(Path(args.project_root), args.profile, args.overwrite)
        print(json.dumps(result, indent=2))
        return 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main())

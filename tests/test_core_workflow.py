from __future__ import annotations

import json
from pathlib import Path

from agentic_presentation.prepare import prepare_run
from agentic_presentation.render import render_deck
from agentic_presentation.validate import validate_run


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def make_project(tmp_path: Path) -> tuple[Path, Path, Path, Path]:
    source = tmp_path / "source" / "talk.md"
    source.parent.mkdir(parents=True)
    source.write_text("# A Safe Claim\n\nThis source defines a traceable claim [1].\n", encoding="utf-8")
    config = {
        "title": "A Safe Claim",
        "slug": "a-safe-claim",
        "source_files": ["source/talk.md"],
        "output_html": "presentations/a-safe-claim.html",
        "audience": "academic audience",
        "duration_minutes": 10,
        "target_slide_count": 2,
        "style": "warm-academic-deck",
        "math": "none",
        "max_words_per_slide": 75,
        "max_bullets_per_slide": 5,
        "require_citations": True,
        "require_visual_caption": True,
        "review_iterations": 2,
        "build_root": "build/visualizer",
        "validation": {
            "fail_on_marketing_language": True,
            "fail_on_missing_fact_ids": True,
            "fail_on_uncaptioned_visuals": True,
            "allow_appendix_over_density_limit": True,
        },
    }
    config_path = tmp_path / "visualizer.config.json"
    write_json(config_path, config)
    run_dir = tmp_path / "build" / "visualizer" / "unit"
    fact_map = {
        "facts": [
            {
                "fact_id": "F001",
                "claim_type": "source_claim",
                "text": "This source defines a traceable claim.",
                "source_file": "source/talk.md",
                "source_lines": [1, 3],
                "citations": ["[1]"],
            }
        ]
    }
    storyboard = {
        "deck": {"title": "A Safe Claim", "audience": "academic audience"},
        "slides": [
            {
                "slide_id": "S01",
                "slide_number": 1,
                "slide_type": "title",
                "section": "Title",
                "title": "A Safe Claim",
                "takeaway": "A traceable smoke-test deck.",
                "body": ["academic audience"],
                "layout": "title",
                "source_fact_ids": [],
            },
            {
                "slide_id": "S02",
                "slide_number": 2,
                "slide_type": "concept",
                "section": "Claim",
                "title": "The claim is source-linked",
                "takeaway": "The generated slide cites the source fact.",
                "body": ["The source defines a traceable claim."],
                "layout": "single",
                "source_fact_ids": ["F001"],
                "citations": ["[1]"],
            },
        ],
    }
    visual_plan = {"visuals": []}
    write_json(run_dir / "fact_map.json", fact_map)
    write_json(run_dir / "storyboard.json", storyboard)
    write_json(run_dir / "visual_plan.json", visual_plan)
    return config_path, run_dir / "fact_map.json", run_dir / "storyboard.json", run_dir / "visual_plan.json"


def test_prepare_validate_render_cycle(tmp_path: Path) -> None:
    config, fact_map, storyboard, visual_plan = make_project(tmp_path)
    prepared = prepare_run(config, tmp_path, run_id="unit")
    assert prepared["manifest"] == "build/visualizer/unit/source_manifest.json"

    report = validate_run(config, tmp_path, fact_map, storyboard, visual_plan)
    assert report["status"] == "pass", report

    rendered = render_deck(config, storyboard, tmp_path, visual_plan)
    assert rendered["output_html"] == "presentations/a-safe-claim.html"

    html_report = validate_run(config, tmp_path, fact_map, storyboard, visual_plan, Path(rendered["output_html"]))
    assert html_report["status"] == "pass", html_report

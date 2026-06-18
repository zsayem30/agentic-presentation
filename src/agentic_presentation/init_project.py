"""Install starter files and optional integration profiles into a project."""

from __future__ import annotations

import shutil
from pathlib import Path


BASE_CONFIG = """{
  "$schema": "visualizer/schemas/visualizer_config.schema.json",
  "title": "My Academic Presentation",
  "slug": "my-academic-presentation",
  "source_files": ["source/presentation.md"],
  "output_html": "presentations/my-academic-presentation.html",
  "audience": "academic audience",
  "duration_minutes": 30,
  "target_slide_count": 20,
  "style": "warm-academic-deck",
  "math": "mathjax-svg",
  "max_words_per_slide": 75,
  "max_bullets_per_slide": 5,
  "require_citations": true,
  "require_visual_caption": true,
  "review_iterations": 2,
  "build_root": "build/visualizer",
  "allowed_external_assets": ["google-fonts", "mathjax-cdn"],
  "validation": {
    "fail_on_marketing_language": true,
    "fail_on_missing_fact_ids": true,
    "fail_on_uncaptioned_visuals": true,
    "allow_appendix_over_density_limit": true
  }
}
"""

MEMORY_PROFILE = "opencode-agent-" + "wiki"
MEMORY_DIR = "agent-" + "wiki"
MEMORY_AGENTS_FILE = "AGENTS.agent-" + "wiki.md"
MEMORY_CONFIG_FILE = "opencode.agent-" + "wiki.json"


def copy_tree(src: Path, dst: Path, overwrite: bool) -> None:
    if not src.exists():
        return
    for item in src.rglob("*"):
        rel = item.relative_to(src)
        target = dst / rel
        if item.is_dir():
            target.mkdir(parents=True, exist_ok=True)
        elif overwrite or not target.exists():
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(item, target)


def copy_file(src: Path, dst: Path, overwrite: bool, written: list[str], root: Path) -> None:
    if not src.exists():
        return
    if overwrite or not dst.exists():
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        written.append(str(dst.relative_to(root)))


def init_project(project_root: Path, profile: str, overwrite: bool = False) -> dict[str, list[str]]:
    if profile not in {"standalone", "opencode", MEMORY_PROFILE}:
        raise SystemExit("profile must be standalone, opencode, or " + MEMORY_PROFILE)
    root = project_root.resolve()
    root.mkdir(parents=True, exist_ok=True)
    written: list[str] = []
    config_path = root / "visualizer.config.example.json"
    if overwrite or not config_path.exists():
        config_path.write_text(BASE_CONFIG, encoding="utf-8")
        written.append(str(config_path.relative_to(root)))
    for folder in ["source", "presentations", "build/visualizer"]:
        (root / folder).mkdir(parents=True, exist_ok=True)
    package_root = Path(__file__).resolve().parents[2]
    if profile in {"opencode", MEMORY_PROFILE}:
        opencode_root = package_root / "integrations" / "opencode"
        copy_file(opencode_root / "opencode.base.json", root / "opencode.json", overwrite, written, root)
        copy_tree(opencode_root / "agents", root / ".opencode" / "agents", overwrite)
        if (opencode_root / "agents").exists():
            written.append(".opencode/agents/")
        source_skills = package_root / ".opencode" / "skills"
        if source_skills.exists():
            copy_tree(source_skills, root / ".opencode" / "skills", overwrite)
            written.append(".opencode/skills/")
    if profile == MEMORY_PROFILE:
        overlay_root = package_root / "integrations" / MEMORY_DIR
        copy_file(overlay_root / MEMORY_AGENTS_FILE, root / MEMORY_AGENTS_FILE, overwrite, written, root)
        copy_file(overlay_root / MEMORY_CONFIG_FILE, root / MEMORY_CONFIG_FILE, overwrite, written, root)
    return {"profile": [profile], "written": written}

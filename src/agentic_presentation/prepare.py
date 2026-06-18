"""Prepare run directories and source manifests."""

from __future__ import annotations

import hashlib
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .io import load_json_object, relative_or_absolute, resolve_path, write_json


def slugify(value: str) -> str:
    out: list[str] = []
    prev_dash = False
    for ch in value.lower():
        if ch.isalnum():
            out.append(ch)
            prev_dash = False
        elif not prev_dash:
            out.append("-")
            prev_dash = True
    return "".join(out).strip("-") or "visualizer-run"


def parse_frontmatter(text: str) -> dict[str, Any]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    try:
        end = next(i for i, line in enumerate(lines[1:], start=1) if line.strip() == "---")
    except StopIteration:
        return {}
    data: dict[str, Any] = {}
    current_key: str | None = None
    for raw in lines[1:end]:
        line = raw.rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith("-") and current_key:
            data.setdefault(current_key, [])
            if isinstance(data[current_key], list):
                data[current_key].append(line[1:].strip().strip('"\''))
            continue
        if ":" in line and not line.startswith(" "):
            key, value = line.split(":", 1)
            key = key.strip()
            value = value.strip()
            current_key = key
            if value == "":
                data[key] = []
            elif value.lower() in {"true", "false"}:
                data[key] = value.lower() == "true"
            else:
                try:
                    data[key] = int(value)
                except ValueError:
                    data[key] = value.strip('"\'')
    return data


def source_record(path: Path, display_path: str) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    return {
        "path": display_path,
        "sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
        "line_count": len(text.splitlines()),
        "char_count": len(text),
        "frontmatter": parse_frontmatter(text),
    }


def prepare_run(config_path: Path, project_root: Path, run_id: str | None = None) -> dict[str, Any]:
    root = project_root.resolve()
    config_path = resolve_path(root, config_path)
    config = load_json_object(config_path, "Config")
    slug = str(config.get("slug") or slugify(str(config.get("title", "visualizer-run"))))
    run_id = run_id or f"{slug}-{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}"
    run_dir = resolve_path(root, str(config.get("build_root", "build/visualizer"))) / run_id
    run_dir.mkdir(parents=True, exist_ok=True)

    source_files = config.get("source_files")
    if not isinstance(source_files, list) or not source_files:
        raise SystemExit("Config must contain a non-empty source_files array.")

    records = []
    for item in source_files:
        display = str(item)
        path = resolve_path(root, display)
        if not path.exists():
            raise SystemExit(f"Source file not found: {display}")
        records.append(source_record(path, display))

    manifest = {
        "run_id": run_id,
        "config_path": relative_or_absolute(config_path, root),
        "created_at": datetime.now(timezone.utc).isoformat(),
        "source_files": records,
    }
    write_json(run_dir / "source_manifest.json", manifest)
    write_json(run_dir / "config.snapshot.json", config)
    return {
        "run_id": run_id,
        "run_dir": relative_or_absolute(run_dir, root),
        "manifest": relative_or_absolute(run_dir / "source_manifest.json", root),
    }

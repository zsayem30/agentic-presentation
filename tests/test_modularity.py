from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def all_text(root: Path) -> str:
    chunks: list[str] = []
    for path in root.rglob("*"):
        if path.is_file() and path.suffix in {".py", ".md", ".json", ".html"}:
            chunks.append(path.read_text(encoding="utf-8", errors="ignore"))
    return "\n".join(chunks)


def test_core_has_no_project_memory_references() -> None:
    text = all_text(ROOT / "src" / "agentic_presentation")
    forbidden = ["agent-wiki", "wiki-curator", "scan_changes", "host-agent-memory"]
    for token in forbidden:
        assert token not in text


def test_base_opencode_profile_has_no_project_memory_references() -> None:
    text = all_text(ROOT / "integrations" / "opencode") + "\n" + (ROOT / "opencode.json").read_text(encoding="utf-8")
    forbidden = ["agent-wiki", "wiki-curator", "scan_changes", "host-agent-memory"]
    for token in forbidden:
        assert token not in text


def test_project_memory_overlay_is_isolated() -> None:
    text = all_text(ROOT / "integrations" / "agent-wiki")
    assert "agent-wiki" in text
    assert "wiki-curator" in text

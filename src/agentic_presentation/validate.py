"""Dependency-free validation for visualizer configs, artifacts, and HTML."""

from __future__ import annotations

import html.parser
import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable

from .io import resolve_path, write_json

MARKETING_TERMS = {
    "revolutionary",
    "game-changing",
    "game changing",
    "unlock",
    "unleash",
    "supercharge",
    "seamless",
    "cutting-edge",
    "cutting edge",
    "transformative",
    "breakthrough",
}
NAVIGATIONAL_SLIDE_TYPES = {"title", "section", "references", "appendix"}
ALLOWED_SLIDE_TYPES = {
    "title", "section", "concept", "definition", "equation", "comparison",
    "process", "diagram", "evidence", "limitation", "summary", "references", "appendix",
}
ALLOWED_LAYOUTS = {"title", "section", "single", "two-column", "figure-right", "full-figure", "cards", "table", "quote"}
ALLOWED_CLAIM_TYPES = {"definition", "paper_result", "source_claim", "synthesis", "hypothesis", "limitation", "open_question", "reference"}


@dataclass
class ValidationResult:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.errors

    def error(self, message: str) -> None:
        self.errors.append(message)

    def warn(self, message: str) -> None:
        self.warnings.append(message)

    def report(self) -> dict[str, Any]:
        return {"status": "pass" if self.ok else "fail", "errors": self.errors, "warnings": self.warnings}


def load_json(path: Path, result: ValidationResult) -> Any:
    try:
        with path.open("r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        result.error(f"JSON file not found: {path}")
    except json.JSONDecodeError as exc:
        result.error(f"Invalid JSON in {path}: {exc}")
    return None


def text_values(obj: Any) -> Iterable[str]:
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, list):
        for item in obj:
            yield from text_values(item)
    elif isinstance(obj, dict):
        for value in obj.values():
            yield from text_values(value)


def as_list(value: Any) -> list[Any]:
    return value if isinstance(value, list) else []


def word_count(strings: Iterable[str]) -> int:
    return len(re.findall(r"\b[\w\-]+\b", " ".join(strings)))


def marketing_hits(strings: Iterable[str]) -> list[str]:
    text = "\n".join(strings).lower()
    return sorted(term for term in MARKETING_TERMS if re.search(r"\b" + re.escape(term) + r"\b", text))


def contains_tex(strings: Iterable[str]) -> bool:
    return bool(re.search(r"\$\$|\\\(|\\\[|\\[a-zA-Z]+", "\n".join(strings)))


def validate_config(config: Any, root: Path, result: ValidationResult) -> dict[str, Any] | None:
    if not isinstance(config, dict):
        result.error("Config must be a JSON object.")
        return None
    required = [
        "title", "slug", "source_files", "output_html", "audience", "duration_minutes",
        "target_slide_count", "style", "math", "max_words_per_slide",
        "max_bullets_per_slide", "require_citations", "require_visual_caption",
        "review_iterations",
    ]
    for key in required:
        if key not in config:
            result.error(f"Config missing required key: {key}")
    if not isinstance(config.get("slug"), str) or not re.match(r"^[a-z0-9]+(?:-[a-z0-9]+)*$", str(config.get("slug"))):
        result.error("Config slug must be lowercase kebab-case.")
    if config.get("style") != "warm-academic-deck":
        result.error("Config style must be 'warm-academic-deck'.")
    if config.get("math") not in {"none", "mathjax-svg"}:
        result.error("Config math must be 'none' or 'mathjax-svg'.")
    source_files = config.get("source_files")
    if not isinstance(source_files, list) or not source_files:
        result.error("Config source_files must be a non-empty array.")
    else:
        for item in source_files:
            if not isinstance(item, str):
                result.error("Each source_files entry must be a string.")
            elif not resolve_path(root, item).exists():
                result.error(f"Source file does not exist: {item}")
    output_html = config.get("output_html")
    if not isinstance(output_html, str) or not output_html.endswith(".html"):
        result.error("Config output_html must be an .html path.")
    for key in ["duration_minutes", "target_slide_count", "max_words_per_slide", "max_bullets_per_slide", "review_iterations"]:
        if not isinstance(config.get(key), int):
            result.error(f"Config {key} must be an integer.")
    if isinstance(config.get("review_iterations"), int) and config["review_iterations"] > 5:
        result.error("Config review_iterations must be <= 5.")
    return config


def validate_fact_map(fact_map: Any, root: Path, result: ValidationResult) -> set[str]:
    fact_ids: set[str] = set()
    if not isinstance(fact_map, dict):
        result.error("fact_map must be a JSON object.")
        return fact_ids
    facts = fact_map.get("facts")
    if not isinstance(facts, list) or not facts:
        result.error("fact_map.facts must be a non-empty array.")
        return fact_ids
    for idx, fact in enumerate(facts, start=1):
        label = f"fact #{idx}"
        if not isinstance(fact, dict):
            result.error(f"{label} must be an object.")
            continue
        fid = fact.get("fact_id")
        if not isinstance(fid, str) or not re.match(r"^F[0-9]{3,}$", fid):
            result.error(f"{label} has invalid fact_id: {fid!r}")
        elif fid in fact_ids:
            result.error(f"Duplicate fact_id: {fid}")
        else:
            fact_ids.add(fid)
        if fact.get("claim_type") not in ALLOWED_CLAIM_TYPES:
            result.error(f"{fid or label} has invalid claim_type: {fact.get('claim_type')!r}")
        if not isinstance(fact.get("text"), str) or not fact.get("text", "").strip():
            result.error(f"{fid or label} missing text.")
        source_file = fact.get("source_file")
        if not isinstance(source_file, str):
            result.error(f"{fid or label} missing source_file.")
        elif not resolve_path(root, source_file).exists():
            result.warn(f"{fid or label} source_file not found locally: {source_file}")
        lines = fact.get("source_lines")
        if not (isinstance(lines, list) and len(lines) == 2 and all(isinstance(x, int) for x in lines)):
            result.error(f"{fid or label} source_lines must be [start, end].")
        elif lines[0] < 1 or lines[1] < lines[0]:
            result.error(f"{fid or label} source_lines must be positive and ordered.")
    return fact_ids


def validate_storyboard(storyboard: Any, config: dict[str, Any] | None, fact_ids: set[str], result: ValidationResult) -> set[str]:
    visual_refs: set[str] = set()
    if not isinstance(storyboard, dict):
        result.error("storyboard must be a JSON object.")
        return visual_refs
    slides = storyboard.get("slides")
    if not isinstance(slides, list) or not slides:
        result.error("storyboard.slides must be a non-empty array.")
        return visual_refs
    max_words = int(config.get("max_words_per_slide", 75)) if config else 75
    max_bullets = int(config.get("max_bullets_per_slide", 5)) if config else 5
    validation = config.get("validation", {}) if config else {}
    require_facts = bool(validation.get("fail_on_missing_fact_ids", config.get("require_citations", True) if config else True))
    allow_appendix_over = bool(validation.get("allow_appendix_over_density_limit", True))
    seen: set[str] = set()
    for expected, slide in enumerate(slides, start=1):
        if not isinstance(slide, dict):
            result.error("Each storyboard slide must be an object.")
            continue
        sid = slide.get("slide_id")
        label = sid or f"slide #{expected}"
        if not isinstance(sid, str) or not re.match(r"^S[0-9]{2,}$", sid):
            result.error(f"{label} has invalid slide_id.")
        elif sid in seen:
            result.error(f"Duplicate slide_id: {sid}")
        else:
            seen.add(sid)
        if slide.get("slide_number") != expected:
            result.warn(f"{label} slide_number should be {expected}.")
        stype = slide.get("slide_type")
        if stype not in ALLOWED_SLIDE_TYPES:
            result.error(f"{label} has invalid slide_type: {stype!r}")
        if slide.get("layout") not in ALLOWED_LAYOUTS:
            result.error(f"{label} has invalid layout: {slide.get('layout')!r}")
        facts = as_list(slide.get("source_fact_ids"))
        if require_facts and stype not in NAVIGATIONAL_SLIDE_TYPES and not facts:
            result.error(f"{label} is substantive but has no source_fact_ids.")
        for fid in facts:
            if fact_ids and fid not in fact_ids:
                result.error(f"{label} references unknown fact_id: {fid}")
        body = as_list(slide.get("body"))
        if len(body) > max_bullets and stype not in {"references", "appendix"}:
            result.error(f"{label} has {len(body)} body items; max is {max_bullets}.")
        count = word_count([str(slide.get("title", "")), str(slide.get("takeaway", "")), *[str(x) for x in body]])
        if count > max_words and not (allow_appendix_over and stype in {"references", "appendix"}):
            result.error(f"{label} has {count} words; max is {max_words}.")
        hits = marketing_hits(text_values(slide))
        if hits:
            result.error(f"{label} contains banned marketing language: {', '.join(hits)}")
        if isinstance(slide.get("visual_ref"), str) and slide["visual_ref"].strip():
            visual_refs.add(slide["visual_ref"])
    return visual_refs


def svg_problem(svg: str) -> str | None:
    lower = svg.lower()
    if "<script" in lower:
        return "SVG contains <script>."
    if re.search(r"\son[a-z]+\s*=", lower):
        return "SVG contains event handler attributes."
    if "<foreignobject" in lower:
        return "SVG contains foreignObject."
    if "data:" in lower or "base64" in lower:
        return "SVG contains embedded data/base64."
    if not re.search(r"<svg\b", lower):
        return "SVG visual_type requires an <svg> element."
    if "viewbox" not in lower:
        return "SVG should include a viewBox."
    return None


def validate_visual_plan(visual_plan: Any, fact_ids: set[str], storyboard_refs: set[str], config: dict[str, Any] | None, result: ValidationResult) -> set[str]:
    visual_ids: set[str] = set()
    if not isinstance(visual_plan, dict):
        result.error("visual_plan must be a JSON object.")
        return visual_ids
    visuals = visual_plan.get("visuals")
    if not isinstance(visuals, list):
        result.error("visual_plan.visuals must be an array.")
        return visual_ids
    require_caption = bool((config or {}).get("validation", {}).get("fail_on_uncaptioned_visuals", (config or {}).get("require_visual_caption", True)))
    for idx, visual in enumerate(visuals, start=1):
        if not isinstance(visual, dict):
            result.error(f"visual #{idx} must be an object.")
            continue
        vid = visual.get("visual_id")
        label = vid or f"visual #{idx}"
        if not isinstance(vid, str) or not re.match(r"^V[0-9]{3,}$", vid):
            result.error(f"{label} has invalid visual_id.")
        elif vid in visual_ids:
            result.error(f"Duplicate visual_id: {vid}")
        else:
            visual_ids.add(vid)
        if visual.get("visual_type") not in {"inline_svg", "table", "cards", "none"}:
            result.error(f"{label} has invalid visual_type: {visual.get('visual_type')!r}")
        for key in ["purpose", "caption", "alt_text"]:
            if require_caption and not str(visual.get(key, "")).strip():
                result.error(f"{label} missing {key}.")
        for fid in as_list(visual.get("source_fact_ids")):
            if fact_ids and fid not in fact_ids:
                result.error(f"{label} references unknown fact_id: {fid}")
        if visual.get("visual_type") == "inline_svg":
            svg = visual.get("svg")
            if not isinstance(svg, str):
                result.error(f"{label} inline_svg missing svg string.")
            else:
                problem = svg_problem(svg)
                if problem:
                    result.error(f"{label}: {problem}")
    for ref in storyboard_refs:
        if ref not in visual_ids:
            result.error(f"storyboard references missing visual: {ref}")
    return visual_ids


class IdCollector(html.parser.HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: list[str] = []
        self.slide_count = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        d = dict(attrs)
        if d.get("id"):
            self.ids.append(d["id"] or "")
        if tag == "section" and "slide" in (d.get("class") or "").split():
            self.slide_count += 1


def validate_html(html_path: Path, config: dict[str, Any] | None, storyboard: Any, result: ValidationResult) -> None:
    if not html_path.exists():
        result.error(f"HTML file not found: {html_path}")
        return
    text = html_path.read_text(encoding="utf-8")
    low = text.lower()
    if "<!doctype html" not in low[:200]:
        result.error("HTML missing <!doctype html>.")
    for required in ["<meta charset", "<meta name=\"viewport\"", "<title>"]:
        if required not in low:
            result.error(f"HTML missing required head element: {required}")
    if "```" in text:
        result.error("HTML contains raw Markdown fences.")
    if re.search(r"\b(todo|lorem ipsum)\b", low):
        result.error("HTML contains TODO or lorem ipsum placeholder text.")
    for token in ["Fraunces", "Newsreader", "IBM Plex Mono", "--bg", "--ink", "--gold"]:
        if token not in text:
            result.error(f"HTML missing locked style token/font: {token}")
    for token in ["addEventListener('keydown'", "toc", "prog", "counter"]:
        if token not in text:
            result.error(f"HTML missing expected navigation/progress token: {token}")
    parser = IdCollector()
    parser.feed(text)
    duplicates = sorted({x for x in parser.ids if parser.ids.count(x) > 1})
    if duplicates:
        result.error(f"HTML contains duplicate ids: {', '.join(duplicates[:10])}")
    expected_count = len(storyboard.get("slides", [])) if isinstance(storyboard, dict) and isinstance(storyboard.get("slides"), list) else None
    if expected_count is not None and parser.slide_count != expected_count:
        result.warn(f"HTML has {parser.slide_count} slides; expected {expected_count} from storyboard/config.")
    if parser.slide_count == 0:
        result.error("HTML contains no <section class=\"slide\"> elements.")
    if contains_tex([text]) and "MathJax" not in text:
        result.error("HTML contains TeX-like math but no MathJax configuration.")
    hits = marketing_hits([text])
    if hits and (not config or config.get("validation", {}).get("fail_on_marketing_language", True)):
        result.error(f"HTML contains banned marketing language: {', '.join(hits)}")


def validate_run(
    config_path: Path,
    project_root: Path,
    fact_map_path: Path | None = None,
    storyboard_path: Path | None = None,
    visual_plan_path: Path | None = None,
    html_path: Path | None = None,
    json_out: Path | None = None,
) -> dict[str, Any]:
    root = project_root.resolve()
    result = ValidationResult()
    config = validate_config(load_json(resolve_path(root, config_path), result), root, result)
    fact_ids: set[str] = set()
    refs: set[str] = set()
    storyboard: Any = None
    if fact_map_path:
        fact_ids = validate_fact_map(load_json(resolve_path(root, fact_map_path), result), root, result)
    if storyboard_path:
        storyboard = load_json(resolve_path(root, storyboard_path), result)
        refs = validate_storyboard(storyboard, config, fact_ids, result)
    if visual_plan_path:
        validate_visual_plan(load_json(resolve_path(root, visual_plan_path), result), fact_ids, refs, config, result)
    if html_path:
        validate_html(resolve_path(root, html_path), config, storyboard, result)
    report = result.report()
    if json_out:
        write_json(resolve_path(root, json_out), report)
    return report

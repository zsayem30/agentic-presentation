"""Render warm academic HTML decks from storyboard artifacts."""

from __future__ import annotations

import html
import json
import re
from importlib import resources
from pathlib import Path
from typing import Any

from .io import load_json_object, relative_or_absolute, resolve_path


def package_template_text() -> str:
    return resources.files("agentic_presentation.templates").joinpath("warm-academic-deck.template.html").read_text(encoding="utf-8")


def esc(value: Any) -> str:
    return html.escape(str(value), quote=True)


def inline_markup(text: str) -> str:
    out = esc(text)
    code_spans: list[str] = []

    def stash_code(match: re.Match[str]) -> str:
        code_spans.append(f"<code>{match.group(1)}</code>")
        return f"@@CODE{len(code_spans)-1}@@"

    out = re.sub(r"`([^`]+)`", stash_code, out)
    out = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", out)
    for i, code in enumerate(code_spans):
        out = out.replace(f"@@CODE{i}@@", code)
    return out


def strip_math_delimiters(eq: str) -> str:
    text = eq.strip()
    if text.startswith("$$") and text.endswith("$$"):
        return text[2:-2].strip()
    if text.startswith("\\[") and text.endswith("\\]"):
        return text[2:-2].strip()
    return text


def safe_svg(svg: str) -> bool:
    lower = svg.lower()
    return "<svg" in lower and "viewbox" in lower and "<script" not in lower and "<foreignobject" not in lower and not re.search(r"\son[a-z]+\s*=", lower) and "base64" not in lower


def visual_index(visual_plan: dict[str, Any]) -> dict[str, dict[str, Any]]:
    visuals = visual_plan.get("visuals", [])
    return {str(v.get("visual_id")): v for v in visuals if isinstance(v, dict) and v.get("visual_id")} if isinstance(visuals, list) else {}


def facts_attr(slide: dict[str, Any]) -> str:
    facts = slide.get("source_fact_ids") or []
    return " ".join(esc(x) for x in facts) if isinstance(facts, list) else ""


def slide_classes(slide: dict[str, Any]) -> str:
    classes = ["slide"]
    if slide.get("slide_number") == 1:
        classes.append("active")
    if slide.get("slide_type"):
        classes.append(str(slide["slide_type"]))
    if slide.get("slide_type") in {"references", "appendix"}:
        classes.append("compact")
    return " ".join(classes)


def render_eyebrow(slide: dict[str, Any]) -> str:
    number = int(slide.get("slide_number", 0) or 0)
    section = slide.get("section") or slide.get("slide_type") or ""
    return f'<div class="eyebrow"><span class="pnum">{number:02d}</span><span>{inline_markup(str(section))}</span></div>'


def render_sources(slide: dict[str, Any]) -> str:
    citations = slide.get("citations") or []
    facts = slide.get("source_fact_ids") or []
    parts = []
    if citations:
        parts.append("citations: " + ", ".join(esc(x) for x in citations))
    if facts:
        parts.append("facts: " + ", ".join(esc(x) for x in facts))
    return f'<div class="sources">{" · ".join(parts)}</div>' if parts else ""


def render_body_items(slide: dict[str, Any]) -> str:
    body = slide.get("body") or []
    if isinstance(body, str):
        body = [body]
    if not body:
        return ""
    if slide.get("layout") == "cards":
        cards = []
        for item in body:
            text = str(item)
            head, desc = text.split(" — ", 1) if " — " in text else (text, "")
            cards.append(f'<div class="card"><h3>{inline_markup(head)}</h3><p>{inline_markup(desc)}</p></div>')
        return '<div class="cards">' + "\n".join(cards) + "</div>"
    items = "\n".join(f"<li>{inline_markup(str(item))}</li>" for item in body)
    return f'<ul class="clean">{items}</ul>'


def render_equations(slide: dict[str, Any]) -> str:
    equations = slide.get("equations") or []
    if isinstance(equations, str):
        equations = [equations]
    return "\n".join(f'<div class="mathblock">\\[{esc(strip_math_delimiters(str(eq)))}\\]</div>' for eq in equations)


def render_visual(slide: dict[str, Any], visuals: dict[str, dict[str, Any]]) -> str:
    ref = slide.get("visual_ref")
    if not ref or ref not in visuals:
        return ""
    visual = visuals[ref]
    caption = inline_markup(str(visual.get("caption", "")))
    alt = esc(visual.get("alt_text", visual.get("caption", "visual")))
    if visual.get("visual_type") == "inline_svg":
        svg = str(visual.get("svg", ""))
        if not safe_svg(svg):
            return f'<div class="box limitation"><span class="tag">visual omitted</span><p>Invalid SVG for {esc(ref)}.</p></div>'
        return f'<figure class="figure" role="img" aria-label="{alt}">{svg}<figcaption class="caption"><b>{esc(ref)}</b> · {caption}</figcaption></figure>'
    return ""


def render_title_slide(slide: dict[str, Any], config: dict[str, Any]) -> str:
    chips = "".join(f'<span class="chip">{inline_markup(str(item))}</span>' for item in (slide.get("body") or [])[:4]) if isinstance(slide.get("body") or [], list) else ""
    return f'<div class="slide-content"><div class="eyebrow"><span>{inline_markup(str(config.get("audience", "Academic presentation")))}</span></div><h1>{inline_markup(str(slide.get("title") or config.get("title", "Untitled")))}</h1><div class="takeaway">{inline_markup(str(slide.get("takeaway", "")))}</div><div class="chips">{chips}</div></div>'


def render_section_slide(slide: dict[str, Any]) -> str:
    return f'<div class="slide-content"><div class="eyebrow"><span>{inline_markup(str(slide.get("section", "Section")))}</span></div><h2 class="section-title">{inline_markup(str(slide.get("title", "")))}</h2><div class="takeaway">{inline_markup(str(slide.get("takeaway", "")))}</div></div>'


def render_regular_slide(slide: dict[str, Any], visuals: dict[str, dict[str, Any]]) -> str:
    heading = f'{render_eyebrow(slide)}<h2 class="title">{inline_markup(str(slide.get("title", "")))}</h2><div class="takeaway">{inline_markup(str(slide.get("takeaway", "")))}</div>'
    body = render_equations(slide) + render_body_items(slide)
    visual = render_visual(slide, visuals)
    sources = render_sources(slide)
    if visual and slide.get("layout") in {"figure-right", "two-column"}:
        return f'<div class="slide-content"><div class="cols figure-right"><div>{heading}{body}</div><div>{visual}</div></div>{sources}</div>'
    return f'<div class="slide-content">{heading}{body}{visual}{sources}</div>'


def render_slide(slide: dict[str, Any], config: dict[str, Any], visuals: dict[str, dict[str, Any]]) -> str:
    sid = esc(slide.get("slide_id", f"S{int(slide.get('slide_number', 0) or 0):02d}"))
    section = esc(slide.get("section", slide.get("slide_type", "")))
    if slide.get("slide_type") == "title":
        content = render_title_slide(slide, config)
    elif slide.get("slide_type") == "section":
        content = render_section_slide(slide)
    else:
        content = render_regular_slide(slide, visuals)
    return f'<section class="{slide_classes(slide)}" id="{sid}" data-section="{section}" data-facts="{facts_attr(slide)}">\n{content}\n</section>'


def mathjax_head(enabled: bool) -> str:
    if not enabled:
        return ""
    return """<script>
window.MathJax = { tex: { inlineMath: [['\\\\(','\\\\)']], displayMath: [['\\\\[','\\\\]']], processEscapes: true }, svg: { fontCache: 'global' } };
</script>
<script defer src="https://cdnjs.cloudflare.com/ajax/libs/mathjax/3.2.2/es5/tex-svg.min.js"></script>"""


def render_menu(slides: list[dict[str, Any]]) -> str:
    items = []
    for i, slide in enumerate(slides):
        num = int(slide.get("slide_number", i + 1) or i + 1)
        items.append(f'<div class="tlink" data-goto="{i}"><span class="tn">{num:02d}</span><span class="tt">{inline_markup(str(slide.get("title", f"Slide {num}")))}</span></div>')
    return "\n".join(items)


def render_deck(
    config_path: Path,
    storyboard_path: Path,
    project_root: Path,
    visual_plan_path: Path | None = None,
    output_path: Path | None = None,
    template_path: Path | None = None,
) -> dict[str, Any]:
    root = project_root.resolve()
    config = load_json_object(resolve_path(root, config_path), "Config")
    storyboard = load_json_object(resolve_path(root, storyboard_path), "Storyboard")
    visual_plan = load_json_object(resolve_path(root, visual_plan_path), "Visual plan") if visual_plan_path and resolve_path(root, visual_plan_path).exists() else {"visuals": []}
    template = resolve_path(root, template_path).read_text(encoding="utf-8") if template_path else package_template_text()
    slides = storyboard.get("slides", [])
    if not isinstance(slides, list) or not slides:
        raise SystemExit("storyboard.slides must be a non-empty array")
    visuals = visual_index(visual_plan)
    deck_title = str(storyboard.get("deck", {}).get("title") or config.get("title") or "Academic Deck")
    has_equations = any(isinstance(slide, dict) and slide.get("equations") for slide in slides)
    rendered = "\n".join(render_slide(slide, config, visuals) for slide in slides if isinstance(slide, dict))
    html_out = template.replace("__TITLE__", esc(deck_title))
    html_out = html_out.replace("__MATHJAX_HEAD__", mathjax_head(config.get("math") == "mathjax-svg" or has_equations))
    html_out = html_out.replace("__DECK_TITLE__", esc(deck_title))
    html_out = html_out.replace("__INITIAL_SECTION__", esc(str(slides[0].get("section") or slides[0].get("slide_type") or "")))
    html_out = html_out.replace("__SLIDES__", rendered)
    html_out = html_out.replace("__SLIDE_COUNT__", str(len(slides)))
    html_out = html_out.replace("__MENU_ITEMS__", render_menu(slides))
    output = resolve_path(root, output_path or config.get("output_html"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(html_out, encoding="utf-8")
    return {"output_html": relative_or_absolute(output, root), "slide_count": len(slides)}

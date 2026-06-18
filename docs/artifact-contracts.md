# Artifact Contracts

The workflow is built around small JSON contracts. These contracts are simple
enough for humans and agents to repair, and strict enough for deterministic
validation to catch common failures.

## Run Directory

By default, artifacts live under:

```text
build/visualizer/<run-id>/
```

The configured `build_root` can change the parent directory.

## `source_manifest.json`

Created by `agentic-presentation prepare`.

| Field | Meaning |
|---|---|
| `run_id` | Stable run identifier. |
| `config_path` | Config path relative to the project root when possible. |
| `created_at` | ISO timestamp of manifest creation. |
| `source_files` | Array of source records. |

Each source record includes:

- `path`
- `sha256`
- `line_count`
- `char_count`
- `frontmatter`

Use this file to confirm exactly which source revision a deck was generated
from.

## `fact_map.json`

The fact map extracts atomic, source-linked claims from the Markdown sources.

Minimal shape:

```json
{
  "facts": [
    {
      "fact_id": "F001",
      "claim_type": "source_claim",
      "text": "Generated slides should preserve source traceability.",
      "source_file": "examples/source/mini-academic-talk.md",
      "source_lines": [5, 6],
      "citations": ["[1]"]
    }
  ],
  "warnings": []
}
```

Validation expects:

- IDs like `F001`, `F002`, ...;
- unique IDs;
- a non-empty `facts` array;
- `claim_type` from the allowed set;
- non-empty `text`;
- a `source_file` string;
- `source_lines` as `[start, end]` with positive ordered integers.

Allowed claim types:

- `definition`
- `paper_result`
- `source_claim`
- `synthesis`
- `hypothesis`
- `limitation`
- `open_question`
- `reference`

If a source file is not available locally, validation warns rather than failing
the fact map, because some review workflows use copied artifacts.

## `storyboard.json`

The storyboard maps facts into slides.

Minimal shape:

```json
{
  "deck": {
    "title": "A Small Traceable Academic Talk",
    "audience": "academic audience"
  },
  "slides": [
    {
      "slide_id": "S01",
      "slide_number": 1,
      "slide_type": "title",
      "section": "Title",
      "title": "A Small Traceable Academic Talk",
      "takeaway": "A source-grounded deck keeps claims traceable.",
      "body": ["academic audience"],
      "layout": "title",
      "source_fact_ids": []
    },
    {
      "slide_id": "S02",
      "slide_number": 2,
      "slide_type": "concept",
      "section": "Traceability",
      "title": "Every claim points back to a source fact",
      "takeaway": "Fact IDs make review and repair local.",
      "body": ["The source states that generated slides should preserve traceability."],
      "layout": "single",
      "source_fact_ids": ["F001"],
      "citations": ["[1]"]
    }
  ],
  "warnings": []
}
```

Allowed slide types:

- `title`
- `section`
- `concept`
- `definition`
- `equation`
- `comparison`
- `process`
- `diagram`
- `evidence`
- `limitation`
- `summary`
- `references`
- `appendix`

Allowed layouts:

- `title`
- `section`
- `single`
- `two-column`
- `figure-right`
- `full-figure`
- `cards`
- `table`
- `quote`

Rules to preserve:

- IDs should look like `S01`, `S02`, ...;
- slide numbers should be sequential;
- substantive slides should list `source_fact_ids` when citation enforcement is
  enabled;
- body item count must respect `max_bullets_per_slide` except for references and
  appendix slides;
- word count must respect `max_words_per_slide` unless appendix density overflow
  is allowed;
- banned marketing language is rejected.

## `visual_plan.json`

The visual plan describes visuals referenced by the storyboard.

Minimal shape:

```json
{
  "visuals": [
    {
      "visual_id": "V001",
      "visual_type": "inline_svg",
      "purpose": "Show the source-to-slide provenance path.",
      "caption": "Traceability connects source facts to slides.",
      "alt_text": "A simple pipeline from source text to facts to slides.",
      "source_fact_ids": ["F001"],
      "svg": "<svg viewBox=\"0 0 640 220\" xmlns=\"http://www.w3.org/2000/svg\"></svg>"
    }
  ],
  "warnings": []
}
```

Allowed visual types:

- `inline_svg`
- `table`
- `cards`
- `none`

Inline SVG validation rejects:

- `<script>` tags;
- inline event handler attributes such as `onclick`;
- `<foreignObject>`;
- embedded `data:` or base64 payloads;
- missing `<svg>`;
- missing `viewBox`.

Every storyboard `visual_ref` must resolve to a `visual_id` in this file.

## Generated HTML

The deterministic renderer writes the configured `output_html`. Validation checks
for:

- `<!doctype html>`;
- `<meta charset>`, viewport metadata, and `<title>`;
- no raw Markdown fences;
- no TODO or lorem ipsum placeholders;
- locked warm-deck style tokens and fonts;
- expected navigation/progress tokens;
- unique element IDs;
- slide count consistency;
- MathJax when TeX-like math is present;
- banned marketing language when enabled.

## `deck_review.json`

The reviewer artifact is optional but recommended when using OpenCode.

Typical shape:

```json
{
  "status": "pass",
  "summary": "The deck is source-grounded and readable.",
  "blocking_findings": [],
  "nonblocking_findings": [],
  "scores": {
    "source_fidelity": 5,
    "academic_tone": 5,
    "density": 5,
    "visual_clarity": 5,
    "math_citations": 5,
    "html_functionality": 5
  },
  "repair_instructions": []
}
```

Use `status: revise` for targeted repairs and `status: fail` when the storyboard
or fact map is fundamentally unsupported by the source.

# Config Reference

The visualizer config is a JSON object. Starter projects receive a
`visualizer.config.example.json`; local projects usually copy it to
`visualizer.config.json` and edit it.

## Example

```json
{
  "$schema": "visualizer/schemas/visualizer_config.schema.json",
  "title": "A Small Traceable Academic Talk",
  "slug": "mini-academic-talk",
  "source_files": ["examples/source/mini-academic-talk.md"],
  "output_html": "examples/outputs/mini-academic-talk.html",
  "audience": "academic audience",
  "duration_minutes": 8,
  "target_slide_count": 3,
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
```

## Required Fields

| Field | Type | Rule |
|---|---|---|
| `title` | string | Human-readable deck title. |
| `slug` | string | Lowercase kebab-case, such as `my-talk`. |
| `source_files` | array of strings | One or more Markdown source paths. |
| `output_html` | string | Path ending in `.html`. |
| `audience` | string | Audience description used by planners and title slides. |
| `duration_minutes` | integer | Intended talk length. |
| `target_slide_count` | integer | Target slide budget. |
| `style` | enum | Currently `warm-academic-deck`. |
| `math` | enum | `none` or `mathjax-svg`. |
| `max_words_per_slide` | integer | Density cap for title/takeaway/body text. |
| `max_bullets_per_slide` | integer | Body item cap for non-appendix content. |
| `require_citations` | boolean | Enables source-fact enforcement by default. |
| `require_visual_caption` | boolean | Requires purpose/caption/alt text for visuals. |
| `review_iterations` | integer | Maximum targeted repair loops; hard cap is 5. |

Additional properties are allowed, so projects can add local metadata for agents
or scripts. Deterministic validation only enforces known fields.

## Optional Common Fields

| Field | Meaning |
|---|---|
| `build_root` | Parent directory for run artifacts; defaults to `build/visualizer` when absent. |
| `allowed_external_assets` | Policy hint for fonts, MathJax, or other external resources. |
| `validation.fail_on_marketing_language` | Rejects promotional language in slides and HTML. |
| `validation.fail_on_missing_fact_ids` | Requires source facts on substantive slides. |
| `validation.fail_on_uncaptioned_visuals` | Requires visual purpose, caption, and alt text. |
| `validation.allow_appendix_over_density_limit` | Allows references and appendix slides to exceed normal density limits. |

## Paths

Paths are resolved relative to the project root supplied to the CLI, defaulting
to the current working directory. Absolute paths are allowed but should be used
carefully because they make runs less portable.

## Source Files

Source files should be Markdown and should contain enough citation or reference
context for the requested deck. If the source lacks enough material for the
target slide count, reduce `target_slide_count` or add source material rather
than asking the agent to invent content.

## Density Settings

Good starting values:

| Setting | Conservative | Typical | Dense |
|---|---:|---:|---:|
| `max_words_per_slide` | 45 | 75 | 110 |
| `max_bullets_per_slide` | 3 | 5 | 6 |

For conference talks, prefer conservative or typical settings. For reading-group
appendices, dense settings may be acceptable when readability is still reviewed.

## Math Settings

Use `mathjax-svg` when sources contain TeX equations. The renderer also enables
MathJax when storyboard slides include equations, but setting the config
explicitly makes the intent clear.

Use `none` for non-mathematical talks that should avoid external MathJax assets.

## Review Iterations

`review_iterations` controls targeted repair loops in the agent workflow. The
validator rejects values greater than five. A value of two is a good default:
enough to fix localized issues without encouraging full rewrites.

# User Prompt Guide

This guide explains how to use Agentic Presentation by prompting OpenCode and the
visualizer agents. It intentionally focuses on **what to ask for**, not on the
low-level Python commands. The agents and command templates handle deterministic
validation, preparation, rendering, and review.

The short rule:

```text
You provide a source-grounded presentation goal and Markdown sources.
Agentic Presentation agents turn them into validated JSON artifacts and an HTML deck.
You keep each prompt scoped to one workflow phase or one targeted repair.
```

## Before You Start

Open OpenCode from the project that contains your presentation sources and
`visualizer.config.json`.

A normal project has:

```text
source/<your-source>.md
visualizer.config.json
build/visualizer/<run-id>/
presentations/<slug>.html
```

The most important artifact names are:

- `source_manifest.json`
- `fact_map.json`
- `storyboard.json`
- `visual_plan.json`
- `validation_report.json`
- optional `deck_review.json`

Do not prompt the agent to free-write a full HTML deck directly from Markdown.
Ask it to use the artifact workflow.

## 1. Check Whether The Project Is Ready

Use this when you open a new checkout or are unsure whether the visualizer files
are installed:

```text
Please inspect this project for Agentic Presentation readiness. Tell me whether a
visualizer config exists, whether the configured source files exist, whether the
OpenCode visualizer agents and skills are installed, and what the next safest
prompt should be. Do not generate a deck yet.
```

If you want the standalone profile:

```text
Initialize this folder as a standalone Agentic Presentation project. Preserve any
existing user files. Create starter config and output folders only if they are
missing. Then tell me what to edit before generating a deck.
```

If you want OpenCode orchestration:

```text
Initialize this folder with the Agentic Presentation OpenCode profile. Preserve
existing user files unless I explicitly approve overwriting. Install the
visualizer agents, skills, and `/visualize` command, then summarize what changed
and what prompt I should use next.
```

If your project already uses compatible project memory:

```text
Initialize this folder with the Agentic Presentation OpenCode plus agent-wiki
profile. Keep the core package boundary intact. Add only the optional memory
overlay files and tell me how handoffs should work after a durable deck run.
```

## 2. Prepare A Source Markdown File

Use this when you have a report, paper notes, lecture notes, or research memo but
are not sure whether it is deck-ready:

```text
Review `source/my-talk.md` for presentation readiness. Do not create artifacts
yet. Tell me whether it has enough source-grounded content for a talk, whether
citations or references are clear, whether equations need MathJax, and whether
any private or unpublished material should be kept out of the final deck.
```

If the source is too long:

```text
Read `source/my-report.md` and propose a scoped presentation slice for a
20-minute academic talk. Do not write artifacts yet. Give me three possible deck
angles, each with a target audience, likely slide count, and risks around missing
citations or unsupported claims.
```

If the source is too short:

```text
Assess whether `source/brief-notes.md` supports a 10-slide academic deck. If it
does not, tell me exactly what additional source material is needed. Do not fill
gaps with invented claims.
```

If you need citation cleanup:

```text
Check `source/my-talk.md` for citation and reference clarity. Identify claims
that need citations, references that are ambiguous, and places where a slide
would need to say "hypothesis" or "open question" rather than presenting a claim
as established.
```

## 3. Create Or Repair `visualizer.config.json`

Ask for a config before running the full workflow:

```text
Create a `visualizer.config.json` for an academic presentation from
`source/my-talk.md`.

Presentation goal:
- title: "<title>"
- audience: "<audience>"
- duration: <minutes> minutes
- target slide count: <count>
- output: `presentations/<slug>.html`

Use the warm academic deck style, MathJax SVG if equations are present, citations
required, visual captions required, no more than five bullets per slide, and two
review iterations. Keep generated artifacts under `build/visualizer/`. After
writing the config, validate it and tell me any issues.
```

For a thesis-defense style talk:

```text
Create a visualizer config for a thesis-defense style deck from
`source/dissertation-summary.md`. The audience is a mixed committee of domain
experts and adjacent researchers. Aim for 25 minutes, about 18 slides, modest
academic tone, MathJax SVG, citations required, and an appendix for extra detail.
```

For a paper-reading-group talk:

```text
Create a visualizer config for a reading-group presentation from
`source/paper-notes.md`. Aim for 12 slides in 30 minutes. Emphasize motivation,
method, key equations, evidence, limitations, and discussion questions. Require
source facts and citations for every substantive slide.
```

For a short conference-style talk:

```text
Create a compact config for a 10-minute conference talk from `source/talk.md`.
Aim for 8 slides, low density, one key takeaway per slide, and no unsupported
claims. Use citations where the source provides them and preserve open questions
as open questions.
```

If validation fails:

```text
Repair only the config validation failures in `visualizer.config.json`. Preserve
my intended title, audience, source files, and output path unless a field is
invalid. Explain each change and recheck the config.
```

## 4. Run The Complete Visualizer Workflow

Use the main command when the config and sources are ready:

```text
/visualize visualizer.config.json
```

If you want a careful dry preflight first:

```text
Before running the full visualizer workflow, validate `visualizer.config.json`,
confirm all source files exist, summarize the expected output path and run
directory, and ask me for approval before creating fact maps, storyboards, or
visuals.
```

If you want the run to be conservative:

```text
/visualize visualizer.config.json

Be conservative: do not infer facts beyond the source text, do not copy figures,
prefer simple original diagrams, keep slide density below the configured limits,
and stop to ask me if a claim, citation, or visual would require domain judgment.
```

If you want a lecture-style deck:

```text
/visualize visualizer.config.json

Shape the deck like a teaching lecture: begin with motivation, introduce needed
definitions before equations, use one concept per slide, include a short summary
near the end, and place extra technical detail in an appendix rather than dense
main slides.
```

If you want a research-pitch deck without hype:

```text
/visualize visualizer.config.json

Shape the deck as a modest academic research pitch. Emphasize the problem,
evidence, method, limitations, and next steps. Avoid marketing language. Mark
speculation as hypothesis and unknowns as open questions.
```

## 5. Create `fact_map.json` Only

Use this when you want to review facts before storyboarding:

```text
Read only the source files listed in `visualizer.config.json` and create
`fact_map.json` in the current run directory. Extract atomic facts with stable
IDs like `F001`, source file paths, source line ranges, claim types, exact or
tightly paraphrased text, and citations when present. Do not create a storyboard
or deck yet. If something is ambiguous, add a warning instead of inventing a
fact.
```

For a source with mixed claim types:

```text
Create the fact map and carefully distinguish definitions, paper results, source
claims, synthesis, hypotheses, limitations, open questions, and references. Do
not flatten hypotheses or open questions into established results.
```

For a math-heavy source:

```text
Create the fact map for this math-heavy source. Preserve theorem names,
assumptions, variable definitions, equation references, and citation markers.
If an equation is too long for a slide, record the underlying fact and warn that
it may need a simplified slide explanation.
```

To repair fact-map validation:

```text
Repair only `fact_map.json` validation failures. Keep existing valid fact IDs
stable. Fix malformed IDs, missing line ranges, duplicate facts, or invalid claim
types. Do not add unsupported facts. Revalidate the artifact when done.
```

To audit fact fidelity:

```text
Audit `fact_map.json` against the source Markdown. Find any fact whose wording is
too strong, missing a citation, assigned the wrong claim type, or unsupported by
the listed line range. Return a concise list of targeted fixes before editing.
```

## 6. Create `storyboard.json` Only

Use this after the fact map is acceptable:

```text
Using the validated `fact_map.json`, create `storyboard.json` for the deck
specified by `visualizer.config.json`. Every substantive slide must list
`source_fact_ids`; title, section, references, and appendix slides may be
navigational. Keep slide IDs stable like `S01`, use only allowed slide types and
layouts, respect the configured word and bullet limits, and include citations
where the facts have citations. Do not create final HTML yet.
```

For a stronger narrative arc:

```text
Revise only the storyboard narrative arc. Keep source facts and claims unchanged.
Make the slide sequence flow from motivation to core idea to evidence to
limitations to summary. Keep one main idea per slide and preserve all slide IDs
that do not need to move.
```

For a lower-density deck:

```text
Repair the storyboard to reduce slide density. Split or simplify overloaded
content slides, keep wording academic and concise, preserve citations and source
fact IDs, and avoid moving detail into unsupported claims.
```

For better sectioning:

```text
Improve storyboard sectioning without changing the factual content. Add or adjust
section divider slides only where they help the audience follow the argument.
Keep the target slide count close to the config.
```

For storyboard validation failures:

```text
Repair only storyboard validation failures. Keep fact IDs and slide IDs stable
where possible. Fix invalid slide types, invalid layouts, missing source facts,
unknown fact references, excessive bullets, or excessive words. Then revalidate
the storyboard with the fact map.
```

## 7. Create `visual_plan.json` Only

Use this after the storyboard has stable `visual_ref` needs:

```text
Create `visual_plan.json` for the current storyboard. Use original visuals only:
simple inline SVG diagrams, tables, cards, timelines, pipelines, or comparison
sketches. Every visual must have a stable ID like `V001`, a purpose, caption,
alt text, source fact IDs, and safe SVG when applicable. Do not copy paper
figures, screenshots, or externally licensed images.
```

For conceptual diagrams:

```text
Design simple original visuals that explain the main concepts in the storyboard.
Prefer clean pipelines, boxes-and-arrows diagrams, timelines, or state diagrams.
Use restrained labels and make each caption explain what the viewer should learn.
```

For math or model architecture:

```text
Create visuals for the math/model slides that clarify structure rather than
decorating the slide. Use source-linked labels, avoid overcrowding, and keep any
equations in text where MathJax can render them instead of embedding large TeX in
SVG.
```

For visual validation failures:

```text
Repair only `visual_plan.json` validation failures. Keep visual IDs stable. Fix
missing captions, missing alt text, unknown fact IDs, missing referenced visuals,
or unsafe SVG. Do not redesign the entire deck.
```

For accessibility review:

```text
Review `visual_plan.json` for accessibility. Make sure every visual has useful
alt text, captions explain the point, color is not the only encoding, and labels
are readable at presentation distance. Suggest targeted fixes only.
```

## 8. Render And Review The Deck

After the fact map, storyboard, and visual plan are valid:

```text
Render the deck from the validated storyboard and visual plan. Then validate the
HTML and produce a validation report. Do not hand-edit the HTML unless the
deterministic renderer cannot express a required, source-supported visual.
```

To request a reviewer pass:

```text
Ask `visualizer-reviewer` to review the rendered deck and produce
`deck_review.json`. The review should evaluate source fidelity, academic tone,
density, visual clarity, math and citations, HTML functionality, and professional
style. Separate blocking findings from nonblocking findings.
```

If the deck passes:

```text
Summarize the final deck path, run directory, validation status, reviewer status,
remaining nonblocking findings, and any publication risks. Do not create another
repair loop unless I ask.
```

If the reviewer requests revisions:

```text
Apply only the blocking repairs from `deck_review.json`. Change the smallest
artifact that caused each issue, rerender only if needed, rerun validation, and
update the review status. Do not rewrite the deck from scratch.
```

## 9. Targeted Repair Prompts

Use these instead of broad "make it better" prompts.

### Missing Source Facts

```text
Fix slides that validation says are missing `source_fact_ids`. For each affected
substantive slide, either attach existing supporting facts or rewrite the slide
to be navigational. Do not create new facts unless the source text directly
supports them.
```

### Unknown Fact IDs

```text
Repair unknown fact references in the storyboard or visual plan. Prefer matching
to existing fact IDs when the support is clear. If support is not clear, remove
or rewrite the unsupported claim and add a warning.
```

### Overloaded Slides

```text
Reduce density on slides flagged for too many words or body items. Keep the main
takeaway, preserve citations, and move secondary detail to an appendix only when
the source supports it.
```

### Marketing Language

```text
Replace any marketing or promotional language with precise academic wording. Do
not change the underlying claim strength. If the source is speculative, label it
as a hypothesis or open question.
```

### Math Rendering

```text
Repair math rendering issues. Keep equations in MathJax-compatible notation,
avoid oversized equations on content slides, define variables before use, and
preserve source facts and citations.
```

### Unsafe SVG

```text
Repair unsafe SVG in `visual_plan.json`. Remove scripts, event handlers,
foreignObject, embedded data, or base64 content. Keep a `viewBox`, preserve the
visual's explanatory purpose, and revalidate.
```

### Broken Navigation Or HTML

```text
Repair HTML validation failures without changing factual content. Preserve the
warm academic deck template tokens, slide IDs, data-facts attributes, navigation,
progress indicator, and responsive behavior.
```

### Reviewer Disagreement

```text
Compare `deck_review.json` against the validation report. Apply deterministic
validation failures first. For reviewer suggestions that are subjective, list the
tradeoff and ask me before changing the deck.
```

## 10. Prompt Recipes By Use Case

### Paper Summary Deck

```text
Create an academic paper-summary deck from `source/paper-summary.md`. The deck
should explain the problem, prior gap, method, core equation or mechanism,
evidence, limitations, and discussion questions. Preserve citations exactly as
given. Treat any critique not in the source as an open question, not a fact.
```

### Literature Review Deck

```text
Create a literature-review deck from `source/lit-review.md`. Organize by themes
rather than paper-by-paper unless the source requires chronology. Distinguish
paper results, synthesis, limitations, and open questions. Include a references
slide and cite source facts on every substantive slide.
```

### Lecture Deck

```text
Create a teaching lecture deck from `source/lecture-notes.md`. Assume the
audience knows the prerequisites listed in the source. Introduce definitions
before equations, include intuition slides, use simple original diagrams, and
finish with a summary and optional exercises if the source supports them.
```

### Thesis Proposal Deck

```text
Create a thesis-proposal deck from `source/proposal.md`. Emphasize motivation,
research questions, related work gap, proposed method, feasibility evidence,
risks, evaluation plan, and timeline. Mark unproven ideas as hypotheses or plans,
not established results.
```

### Lab Meeting Update

```text
Create a lab-meeting update deck from `source/update.md`. Keep it concise and
honest: what changed, what evidence exists, what failed, what is uncertain, and
what decisions are needed. Avoid polishing uncertainty into claims.
```

### Conference Talk

```text
Create a conference-style talk from `source/conference.md`. Use low slide
density, strong section transitions, one takeaway per slide, and simple visuals.
Keep the academic tone precise and avoid promotional language.
```

### Tutorial Or Workshop

```text
Create a tutorial deck from `source/tutorial.md`. Break the content into a
sequence of concepts, examples, and checkpoints. Use visuals to explain process
flow. Include practice prompts only if the source contains enough material.
```

## 11. Privacy And Publication Prompts

Before sharing a generated deck:

```text
Audit the deck and artifacts for publication hygiene. Check for private paths,
local-only notes, unpublished data, TODOs, placeholders, accidental source dumps,
and generated artifacts that should not be committed. Report risks and targeted
fixes only.
```

For sanitized examples:

```text
Prepare this deck as a sanitized public example. Remove private or unpublished
material, keep only source-supported claims, verify third-party attribution, and
ensure any committed output belongs under `examples/outputs/`.
```

For final release notes:

```text
Summarize this presentation run for release: source files used, output deck path,
run directory, validation status, reviewer status, known limitations, and files
that should not be committed.
```

## 12. Optional Agent-Wiki Handoff Prompts

Use these only when the project has the optional project-memory overlay.

After a durable deck run:

```text
Create a concise agent-wiki handoff for this presentation run. Include the final
deck path, run directory, validation report path, reviewer report path if present,
what changed, what evidence supports it, and what remains uncertain. Do not copy
the entire deck into compact project memory.
```

When the deck changes project truth:

```text
Prepare a curator handoff saying that this deck may change project truth. Link
the source files, fact map, validation report, reviewer report, and final deck.
List the claims that may need compact wiki updates and mark any unsupported or
ambiguous claims as open-question candidates.
```

When the deck is only a transient draft:

```text
Do not preserve this draft in project memory. Keep the generated artifacts local
and summarize only the current validation status and next repair step in the
conversation.
```

## 13. Good Follow-Up Questions To Ask The Agent

```text
Which slides are weakest from a source-fidelity perspective?
```

```text
Which claims are hypotheses or open questions rather than established results?
```

```text
Which visuals are necessary for comprehension, and which are decorative?
```

```text
What is the smallest repair that would make validation pass?
```

```text
What should I inspect manually before presenting this deck?
```

```text
What generated files are safe to commit, and which should remain local?
```

## 14. Prompts To Avoid

Avoid broad prompts that bypass the artifact workflow:

```text
Make me a beautiful HTML deck from this paper.
```

Better:

```text
Use the Agentic Presentation artifact workflow to create a source-grounded deck
from this paper. Validate each artifact, preserve citations, and repair only
targeted failures.
```

Avoid unsupported synthesis:

```text
Add whatever background is needed to make the story stronger.
```

Better:

```text
If background is missing from the source, add a warning and ask me for source
material. Do not invent background claims.
```

Avoid overbroad repair:

```text
Redo the deck until it looks great.
```

Better:

```text
Repair only the validation and reviewer failures. Keep IDs stable and summarize
each targeted change.
```

Avoid unlicensed visual copying:

```text
Use the figures from the paper in the deck.
```

Better:

```text
Create original explanatory diagrams that summarize the source-supported ideas.
Do not copy figures unless the source license explicitly permits it.
```

## 15. Final Completion Prompt

Use this when you think the deck is ready:

```text
Give me a final completion summary for this Agentic Presentation run. Include:
- final HTML deck path;
- run directory;
- source files used;
- fact map, storyboard, visual plan, validation report, and review paths;
- validation status and reviewer status;
- remaining uncertainties or manual review items;
- files that are safe to commit;
- files that should stay local or ignored.

Do not perform another repair loop unless validation or reviewer status is still
blocking publication.
```

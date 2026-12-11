# XJTLU Template Skill — English Guide

[中文](README.zh-CN.md) · [Home](README.md)

This skill helps an AI assistant create or revise editable presentations in an approved personal XJTLU HSS style. It combines template assets, agent instructions, and small checking tools. It does not generate slides on its own.

## Requirements

| Task | Requirement |
|---|---|
| Author/edit presentations | A host assistant with a supported presentation authoring tool |
| Audit, workspace, notes, source records | Python 3.9+; standard library only |
| Local rendering | Existing LibreOffice (`soffice`) and Poppler (`pdftoppm`) |
| Optional scientific plotting | An existing Matplotlib environment |
| Branded output | Authorized template, logo, watermark, and image files |

The supplied design uses Helvetica Neue and Hiragino Sans GB. Other devices may substitute fonts; render and inspect the result. Scripts do not install software, fonts, or change global settings.

## Installation

### Codex: ask the assistant

```text
Install the skill from https://github.com/sunfanglu/xjtlu-ppt-template-skill
in my personal Codex skills directory. Inspect any existing installation first,
back it up, and preserve my customizations. Do not install fonts or optional dependencies.
```

A private repository requires access from your GitHub account. Installation does not grant access to someone else's private repository.

### Codex: manual installation

Clone into a temporary location, inspect the files, then copy the repository's skill files into a new directory named `xjtlu-template-skill` under `~/.codex/skills/`. `SKILL.md` must be directly inside that directory. Exclude `.git` when copying.

For a **fresh installation only**:

```bash
git clone https://github.com/sunfanglu/xjtlu-ppt-template-skill.git /tmp/xjtlu-template-skill-review
mkdir -p "$HOME/.codex/skills"
test ! -e "$HOME/.codex/skills/xjtlu-template-skill" && \
  mkdir "$HOME/.codex/skills/xjtlu-template-skill" && \
  tar -C /tmp/xjtlu-template-skill-review --exclude=.git -cf - . | \
  tar -C "$HOME/.codex/skills/xjtlu-template-skill" -xf -
```

If the destination already exists, stop and back it up; do not merge blindly. The temporary clone path must also be new. If the skill is not discovered immediately, start a new Codex chat or restart the application.

### ChatGPT

Upload a ZIP of the skill and your source material. Ask ChatGPT to extract it, read `SKILL.md` and `references/style-contract.md`, and use the available presentation tools. Uploading a ZIP does not permanently install a global ChatGPT skill. A session without file execution or PPTX export cannot promise a finished PowerPoint file.

## Copy-and-use prompts

### New presentation

```text
Use $xjtlu-template-skill to create an eight-slide 16:9 teaching presentation
from the attached outline. Use Chinese–English text, preserve all supplied facts
and citations, and add concise speaker notes. Keep charts native and editable.
Save a new PPTX and render every page before delivery. Clearly mark illustrative data.
```

### Restyle an existing PPTX

```text
Use $xjtlu-template-skill to restyle the attached deck.
Preserve its content, slide order, images, chart data/workbooks, speaker notes,
and current dimensions. Change only branding and layout needed for the XJTLU style.
Keep native editable objects. Save a new file without overwriting the source;
compare content and notes, render every page, and state any unsupported elements.
```

### Focused edits

```text
Use $xjtlu-template-skill to change only slides 3 and 5 in the latest attached deck.
Preserve all other pages and my manual edits. Do not rewrite speaker notes.
Save a new version and review the changed pages plus the overall deck.
```

### Speaker notes

```text
Use $xjtlu-template-skill to add a five-minute English speaking script.
Preserve my existing notes verbatim; add notes only to slides that currently have none.
Put the script in native speaker notes, then check it in the exported PPTX.
```

### Four-page smoke test

```text
Use $xjtlu-template-skill to create exactly four 16:9 slides:
a cover, a section divider, a native editable data chart, and a photo/text page.
Mix Chinese and English. Label test data as fictional. Deliver a PPTX and inspect every slide.
```

## Fixed design

The first cover has a campus photo above a centered title, subtitle/presenter information, and the university logo underneath. Full logos appear only on title covers. Other pages have a bottom-right crest; every page has a pale far-right watermark. The blue–purple footer is **18 pt high**, reserved for **one line of 10 pt white text** and left empty unless requested. The crest stays **at least 9 pt above the footer**. There are no automatic page numbers or lower-left school-name labels.

Both 16:9 and 4:3 use the same visual language. Existing decks retain their dimensions. The ten-page sample is a menu of layouts, not a required slide count. See [style contract](references/style-contract.md) and [template map](references/template-map.md).

## Optional command-line helpers

Run from the skill directory; quote paths containing spaces. These commands prepare/check files; an assistant or presentation editor still authors the deck.

```bash
# Read-only asset and style checks
python3 scripts/style_guard.py
python3 scripts/style_guard.py --pptx "/path/final.pptx" --cover-slides 1

# New task or non-destructive revision; output directory must not exist
python3 scripts/prepare_workspace.py "/path/new-task" --ratio 16x9 --profile teaching
python3 scripts/prepare_workspace.py "/path/revision-task" --source "/path/latest.pptx"

# Inventory and preservation comparison
python3 scripts/deck_audit.py snapshot "/path/final.pptx" --output "/path/final-audit.json"
python3 scripts/deck_audit.py compare "/path/revision-task/planning/baseline.json" "/path/final.pptx"

# Export notes; existing destination is refused
python3 scripts/notes_export.py "/path/final.pptx" "/path/notes.md"

# Render; requires existing tools and a fresh output directory
python3 scripts/render_deck.py "/path/final.pptx" "/path/new-previews"

# Record a source already obtained elsewhere; no network access
python3 scripts/source_log.py "/path/sources.json" --url "https://example.edu/page" \
  --title "Source title" --usage pending --rights "To verify"

# Behavioral tests
python3 tests/test_functionality.py
```

`deck_audit compare` exits **2** when differences need review. Authorized edits also cause differences. It is not an automatic semantic error verdict. `style_guard` checks asset hashes and recognizable geometry; it cannot certify visual identity or text fit. `render_deck` reports `rendered_not_visually_reviewed` until a human/assistant actually checks the images.

## Preservation and privacy

The latest user-supplied deck is the baseline. Workspaces keep a source copy, audit, optional slide locks, revision record, and separate output folders. Existing workspaces and audit/notes/render destinations are not overwritten. Keep student data, unpublished research, credentials, and personal decks outside this repository; use ignored `workspaces/` or a separate private directory.

Images remain images unless intentionally rebuilt. Simple charts and diagrams should remain native. External scientific figures require retained data/code and are not described as native editable PowerPoint charts. Cross-deck copying can lose inherited layouts: verify titles, masters, logos, watermark, and footer after copying.

## Troubleshooting

| Symptom | What to do |
|---|---|
| Skill not found | Confirm `~/.codex/skills/xjtlu-template-skill/SKILL.md`; start a new chat/restart |
| Missing assets | Read ASSET_NOTICE; obtain authorized files and retain the expected paths |
| Chinese squares/missing glyphs | Check installed fonts, record substitution, and rerender; do not install fonts silently |
| `soffice`/`pdftoppm` missing | Use an existing supported renderer or explicitly arrange installation separately |
| Audit exits 2 | Read each difference; distinguish authorized edits from unintended loss |
| Text falls into a narrow column after copying | Check inherited layout and explicitly restore title bounds before rendering again |
| Online deck opens but no download file appears | Verify the actual export; online save is not a PPTX file |
| PPTX won't open in PowerPoint | Keep the original, return to the latest baseline, inspect relationships, and test a new copy in an actual application |

## Status and scope

The project has eleven behavioral tests and dual-ratio rendering checks. A four-page bilingual test exercised a cover, section page, native chart, and photo/text page. Native PowerPoint application opening and all ChatGPT hosts are not certified; animation, EMF/WMF, embedded objects, and fonts require additional review. Matplotlib configuration helpers exist, but real Matplotlib plotting was not tested in the initial bundled runtime because the dependency was absent.

This is not an official university product. Source-code licensing and asset permissions are separate; see [ASSET_NOTICE.md](ASSET_NOTICE.md). No general open-source license is implied where none is supplied.

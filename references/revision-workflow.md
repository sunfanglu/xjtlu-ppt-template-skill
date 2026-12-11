# Conservative revision

## Establish the baseline

Use the latest user-supplied or explicitly approved file. Timestamps help locate candidates but do not prove approval. Confirm the source path/attachment, count and dimensions. If a path is missing, use an authorized attachment connection where available; do not guess a substitute from an older similarly named file.

`prepare_workspace.py TASK --source SOURCE.pptx` audits the source before creating a fresh workspace. It retains a source copy, `planning/baseline.json`, a manifest, and optional slide locks. Existing workspaces are refused. A proposed output path is not an authored presentation.

## Scope changes

Restyling authorizes branding/layout changes, not rewriting arguments or discarding evidence. Preserve text, order, values, images, chart workbooks, notes, manual changes, and dimensions unless the user requests otherwise. Keep a focused edit focused.

Record authorized removal of old logos/watermarks separately from content images. Check groups, layers, hyperlinks, hidden slides, embeddings, animation and transitions. Unsupported objects must be preserved when feasible or disclosed; do not quietly flatten the deck.

## Audit and locks

`deck_audit.py` follows presentation relationships for actual page order. It records text, notes, media hashes, chart cache/formula references, workbook hashes, tables, external links and basic geometry.

`compare` accepts PPTX or snapshot JSON files. Reparagraphing and image re-encoding may cause differences. Review each finding; authorized changes are not errors. Positional comparison cannot independently establish semantic correspondence after reordering. Changed IDs/order require manual mapping.

Explicit user locks may be recorded with the stable `slide_key` from the audit:

```json
{"slides":[{"slide_key":"256","content":true,"layout":true,"reason":"Preserve user corrections"}]}
```

Do not apply old page-number locks after insertions/deletions without mapping. A new explicit request to edit a locked page authorizes that edit; record the exception rather than asking for permission again. Preserve unrelated locks.

## Save and recover

Keep source copies separate from drafts, previews and finished versions. Use a fresh date/revision filename; never overwrite the user's source or a previous delivery. Record source hash, user request, changed pages, media/notes changes, font substitutions, comparison results and actual output.

If a revision damages approved work, return to the latest baseline and repair from there rather than stacking changes on the damaged result.

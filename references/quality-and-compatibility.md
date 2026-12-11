# Quality and compatibility

Keep four checks distinct: readable package, preserved content, readable rendering, and actual target-application opening.

1. Audit dimensions, count, notes, media, tables, chart workbooks, links and risk flags. Missing relationships are errors. A comparison after import cannot detect every object already lost during import; disclose that boundary.
2. Compare the source baseline and result. Review every authorized change and unexpected loss. Map slides manually when IDs or order change.
3. Run `style_guard` for approved asset hashes and recognized footer/crest geometry. Its geometry detection targets this template, not arbitrary groups or layouts; it does not certify colors, glyphs or visual identity.
4. Render every final page. Inspect bilingual text, clipping, image edges, chart/table labels, notes correspondence, and crest/footer clearance. Fix the source and render affected pages again, then scan the deck for side effects.

## Mac rendering

`render_deck.py INPUT NEW_OUTPUT_DIR --check-only` locates existing tools. Actual rendering uses a temporary source copy and isolated LibreOffice profile. On Mac it supplies process-local Fontconfig paths to existing fonts, without installing fonts or changing global settings. Optional `--soffice PATH --pdftoppm PATH` selects explicit installed executables.

The output report remains `rendered_not_visually_reviewed` until the images are actually reviewed. Failures/timeouts produce a failed report and nonzero exit. Source files are not repaired or saved in place. Do not run Windows COM instructions on Mac and claim validation.

LibreOffice rendering is not PowerPoint certification. If PowerPoint validation is requested, open a copy in the actual application with supported tools. Treat animations, EMF/WMF, embedded objects and fonts as separate compatibility concerns.

## Export failures

An online save is not a local PPTX. Before presenting a download, verify the file exists, is nonempty and readable. If only an online deck exists, say so. Check current tool export support and asset references before retrying. Never invent a download or hide export failure with full-slide screenshots.

Local exports may require image bytes to be embedded rather than retaining session-only paths. Verify the final PPTX contains the crest, watermark and content images after export—not only in the live viewer. When copying slides, explicitly verify inherited title bounds and branding; restore any missing layout geometry and rerender.

Record actual output, source/final hashes, render engine, review scope, differences, substitutions and remaining limitations. Temporary audits need not all be attached to the user, but keep them in the task workspace.

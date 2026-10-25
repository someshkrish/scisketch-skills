# Diagrams, pen drawings and protein structures for a poster

Source of truth: `get_poster_guide` section `diagrams` (4b). If this file disagrees with the guide, the guide wins.

A poster holds only text, pictures and graphs, but **a picture can be a diagram you draw** on an illustration slide and import. Use it for pathways, mechanisms, study designs and timelines, workflows, graphical abstracts, schematics, annotated figures (arrows over a graph), legends, call-to-action panels, protein structures.

## Recipe

1. `create_sketch` (kind `illustration`), name it "<poster> figure: <what>", same folder as the poster. The canvas is 960 x 672 px. The first `add_slide` (or `add_shapes` without `slideId`) creates the first slide. One diagram per slide; several figures can share one illustration as separate slides.
2. Draw: `add_shapes` (rect, rounded_rect, circle, ellipse, triangle, diamond, star, pentagon, hexagon, text, line, arrow; up to 25 per call), `draw_paths` (the pen tool: `svgPath` or `points` with Bezier handles, up to 25 strokes per call, `scale` / `x` / `y`, `group: yes`), `update_nodes` to adjust. Protein: `search_pdb`, `get_pdb_entry`, `render_protein` (look at styles and angles), `add_protein`.
3. `render_slide` and look; fix overlaps, arrows that miss, overflowing text; up to 3 cycles.
4. Import: `add_poster_image` with `sourceSketchId` + `sourceSlideId`, `fit: contain`, `dpi` 200-300, into the figure's **own section** (takeaway in the header). `render_poster` to check it reads at poster scale.

The illustration skill (`scisketch-illustration`) has the full drawing, pen and protein-style references.

## Pen tool and PDB essentials

- Pen: draw in a small box and place with `scale` / `x` / `y`; closed strokes take `fill` (`#RRGGBB00` = none), open ones are outlines; keep to a handful of strokes; a pen drawing is a schematic, label it so when accuracy matters.
- Protein styles (`render_protein`, `add_protein`, `update_protein`): `structureStyle` ribbon (fold), tube, trace, lines, licorice, ball-stick (binding site), vdw, sas, ses, quick-surface, contact-surface (surfaces); `colorStyle` sequence (default), secondary-str, hydrophobicity, temperature, molecule, chain (complexes), element, residue, uniform (+ `overlayColor`); `borderStyle` none/thin/thick; `shadingStyle` flat/toon; `depthShadow`; camera `rotateX/Y/Z`, `zoom`. Cite the PDB id in the caption; label an analog as an analog.

## Diagram rules

- Same palette as the poster theme (reuse the header colour as the accent), same font family, white or very light background.
- **The whole slide is imported, blank margins included**: fill the 960 x 672 canvas, margins about 40 px, **no title inside the diagram**.
- Labels at least 28 px (24 px for secondary notes), strokes and arrows at least 4 px, 3-8 labelled nodes. Shorten a label rather than shrink the font.
- One idea, left-to-right or top-to-bottom, direct labels instead of a legend, one shape per entity type, colour-blind safe.
- **Only draw what the user supplied.** If unsure how two things connect, ask; never invent biology.
- Import is a **snapshot**. Refresh with `add_poster_image` + `replaceNodeId`.
- Image resolution is capped by the user's plan (Free = 150 dpi).

## Gaps and workarounds

QR codes are not generated (ask for an uploaded PNG; never invent a URL). No icon library (draw with shapes or the pen, or the user adds icons in the illustration editor and you re-import). Images from the web or chat cannot be passed through. Exports are made by the user in the app.

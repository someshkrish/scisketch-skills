# Diagrams, pen drawings and protein structures for a poster

Source of truth: `poster-playbook.md` section 4b, plus the tool schemas of `draw_paths` and the protein tools. If this file disagrees with the playbook, the playbook wins.

A poster holds only text, pictures and graphs, but **a picture can be a diagram you draw** on an illustration slide and import. Use it for pathways, mechanisms, study designs and timelines, workflows, graphical abstracts, schematics, annotated figures (arrows over a graph), legends, call-to-action panels, protein structures.

## Recipe

1. `create_sketch` (kind `illustration`), name it "<poster> figure: <what>", same folder as the poster. The canvas is 960 x 672 px. The first `add_slide` (or `add_shapes` without `slideId`) creates the first slide. One diagram per slide; several figures can share one illustration as separate slides.
2. Draw: `add_shapes` (rect, rounded_rect, circle, ellipse, triangle, diamond, star, pentagon, hexagon, text, line, arrow; up to 25 per call), `draw_paths` (the pen tool: `svgPath` or `points` with Bezier handles, up to 25 strokes per call, `scale` / `x` / `y`, `group: yes`), `update_nodes` to adjust. Protein: `search_pdb`, `get_pdb_entry`, `render_protein` (look at styles and angles), `add_protein`.
3. `render_slide` and look; fix overlaps, arrows that miss, overflowing text; up to 3 cycles.
4. Import: `add_poster_image` with `sourceSketchId` + `sourceSlideId`, `fit: contain`, `dpi` 200-300, into the figure's **own section** (takeaway in the header). `render_poster` to check it reads at poster scale.

The illustration skill (`scisketch-illustration`) has the full drawing, pen and protein-style references.

## Pen tool in full (`draw_paths`)

- Up to 25 strokes per call, layered in order (body first, details after); a stroke with no drawn segment rejects the whole batch.
- Each stroke is **either** `svgPath` (M L H V C S Q T A Z) **or** `points`: pen anchors in order, each `{x, y}` with optional Bezier handles `inX/inY` (incoming) and `outX/outY` (outgoing) as offsets from that anchor; two anchors without handles make a straight line. `closed: yes` joins the last anchor to the first.
- Style: `fill` (closed shapes default to soft lavender `#c8c8e8`, open ones to none; `#RRGGBB00` = none), `stroke` (default `#334155`), `strokeWidth` (default 2; 0 = no outline), `opacity`, `dash`.
- Placement: draw in a small box (for example 0-100) and use `scale`, then `x` / `y`; `group: yes` makes the drawing one movable object.
- The result is ordinary pen paths the user can reshape in the editor. Keep to a handful of strokes, check with `render_slide`, redraw rather than patch. Draw labels in a later call (z-order is call order). A pen drawing of anatomy or structure is a schematic: label it so when accuracy matters.

## Protein structures in full

1. `search_pdb` (free text, `rows` 1-10), then `get_pdb_entry` (title, method, resolution, molecules and chains, ligands). `search_pdb` is sometimes unreachable: retry later.
2. `render_protein` (heavy) to look at styles and angles; `size` 256-1600 px, `background` white or transparent.
3. `add_protein` onto the slide (`slideId`, `x`, `y`, `width`; height follows; default fitted to 480 px). `update_protein` (give `nodeId`) restyles in place keeping position and width. `list_proteins` shows saved ones.

Options, the same on all three: `structureStyle` ribbon (default, the fold), tube, trace, lines, licorice, ball-stick (binding site), vdw, sas, ses, quick-surface, contact-surface (surfaces); `colorStyle` sequence (default rainbow), secondary-str, hydrophobicity, temperature, molecule, chain (complexes), element, residue, uniform (+ `overlayColor` hex); `borderStyle` none, thin, thick; `shadingStyle` flat, toon; `depthShadow` yes/no; camera `rotateX`, `rotateY`, `rotateZ` (-360 to 360) and `zoom` (0.2-5). Ligands are always ball-and-stick. `add_protein` crops to the content, so a structure can be very tall or wide: resize with `update_nodes`. Cite the PDB id in the caption; use and label a named analog when no structure exists for the real protein; never invent an id.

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

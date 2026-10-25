# Moving pictures between graphs, illustrations and posters

Source of truth: the playbooks (`illustration-playbook.md`, `poster-playbook.md`, `graph-playbook.md`, in the skills that carry them) and the tool schemas on the server. If this file disagrees with a playbook, the playbook wins; if it disagrees with a tool's own schema, the schema wins.

There is no copy-paste of live objects. Everything crosses as a **picture (a snapshot)**: later edits to the source do not update the destination.

## The matrix

| From | To an illustration slide | To a poster section |
| :--- | :--- | :--- |
| **Graph** (`graphId`) | `add_image` with `graphId` | `add_poster_image` with `graphId` |
| **Illustration slide** (`sourceSketchId` + `sourceSlideId`) | `add_image` with `sourceSketchId` + `sourceSlideId` | `add_poster_image` with `sourceSketchId` + `sourceSlideId` |
| **Upload** (`fileId` from `list_uploads`) | `add_image` with `fileId` | `add_poster_image` with `fileId`; or `set_poster_background_image` for a poster background |
| **Protein structure** | `add_protein` (draws and places it, keeps it restylable with `update_protein`) | draw it on an illustration slide with `add_protein`, then import that slide |
| **Poster** | not available | not available |
| **Web URL, chat attachment** | not possible: ask the user to upload it in SciSketch first | same |

Give **exactly one** source per call. The graph can belong to another of the user's sketches. A poster frame can also come from any illustration slide of the user's.

## Graph to illustration slide (`add_image`)

- Finish the graph's styling first (`create_graph` / `update_graph`, check with `render_graph`). A placed picture cannot be restyled, only replaced.
- The chart is drawn **at the size you place it** (`graphFit: placement`, the default): give `width` (and optionally `height`; with both, the picture sits inside that box with its own proportions). 480 px wide if omitted. Its text keeps its real point size (1 pt = 1.33 px), so on a 960 px slide use tick 11-13, axis 12-14, title 14-16 pt. Preview the same drawing with `render_graph` and `placeWidth`.
- `graphFit: native` draws about 9 in wide and scales down (text shrinks with it); only for the editor's own look.
- `showChartTitle: "no"` when the slide has its own heading (a title of `" "` does not hide it).
- `graphImage: saved` uses the stored preview instead of redrawing. `dpi` 72-300 (default 200), capped by the user's plan.
- Move or resize afterwards with `update_nodes`; check with `render_slide`.

## Graph to poster (`add_poster_image`)

- Poster graphs need big text: `tickFontSize` 16-18, `axisFontSize` 18-20, `titleFontSize` 22-24 (set on `create_graph` / `update_graph`), same `fontFamily` and the same colour per condition on every graph. Leave the title short or empty: the section header carries the takeaway.
- `graphImage`: `redraw` (default, at `dpi`) or `saved`.
- Frame: `fit: contain` for charts and diagrams (never crop data), `cover` only for photos. Give the figure a section of its own, as wide as the layout allows; its text size and its frame size together decide whether it is readable from a distance.
- Crop or pan inside the frame afterwards with `style_poster_node` `imageScale` + `imageOffsetX/Y`.

## Illustration slide to poster (`add_poster_image`)

- Use this for diagrams, pathways, workflows, graphical abstracts, annotated figures, legends, and protein figures. Build and check the slide first (`render_slide`, `lint_slide`).
- **The whole slide is imported, blank margins included.** Fill the canvas, keep about 40 px margins, no title inside the drawing (the section header carries it).
- Legible at poster scale: labels at least 28 px, strokes and arrows at least 4 px, 3-8 labelled nodes.
- `dpi` 200-300; the user's plan caps it (Free = 150).

## Replacing a placed picture

- Poster: `add_poster_image` with `replaceNodeId` swaps the picture and keeps the frame's fit, zoom and offset.
- Illustration: add the new picture with `add_image`, then `remove_nodes` the old one (needs the delete permission) or move it off the canvas with `update_nodes`.
- Protein: `update_protein` swaps it in place.

## Upload sources

`list_uploads` (filter with `search`) shows the user's uploaded images, including pictures saved as IMAGE notes (a note's `fileId` is an ordinary upload). Logos, QR codes and photos must be uploaded first; chat attachments cannot be passed through.

## Cites and notes

A slide or graph built from notes still needs `link_sources` for each slide the notes fed.

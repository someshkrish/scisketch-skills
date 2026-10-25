# Poster canvas size and layout

Source of truth: `get_poster_guide` (sections `tools`, `build`). If this file disagrees with the guide, the guide wins.

## Canvas: set it first

`get_poster_settings` reads it; `set_poster_canvas` changes it. **Do it before any text**: fonts, padding and gaps are px and do not rescale with the canvas. Default: 48 x 36 in (4608 x 3456 px).

| Category | `preset` | Size |
| :--- | :--- | :--- |
| Standard portrait | `24x36in`, `36x48in`, `A0-portrait`, `A1-portrait` | 24x36 in, 36x48 in, 841x1189 mm, 594x841 mm |
| Standard landscape | `48x36in` (default), `56x36in`, `60x36in`, `A0-landscape` | 48x36, 56x36, 60x36 in, 1189x841 mm |
| Other | `20x30in`, `30x40in`, `42x60in`, `B0-portrait`, `B1-portrait` | 20x30, 30x40, 42x60 in, 1000x1414 mm, 707x1000 mm |

Custom: `width` and/or `height` with `unit` (`in` default, `cm`, `mm`, `px`); `aspect` (16:9, 10:7, 4:3, 1:1, 2:3) derives the other side; each side 90-20000 px. `backgroundColor` can be set in the same call.

Choosing: follow the conference's instructions; otherwise 48x36 landscape (most US/EU meetings), A0 (European standard), 36x48 portrait (US clinical and medical), 24x36 (small boards, e-posters). Portrait boards are narrow: use 2 columns, not 3. The result reports `typeScaleVs48in` (width / 4608): multiply every font size, padding and gap by it and re-check with `render_poster`.

## Layout physics (verified by render)

1. A new section takes **half** of the existing space at its `placement` edge. `placement: right` three times = three equal columns. A `bottom` band is 50 % of the height until resized.
2. `nextTo` splits one section in half; splitting again gives 50 / 25 / 25.
3. **Add the title banner last**: full width, about 15 % of the height. One title per poster.
4. Blocks in a section share its height equally whatever they hold. Prefer simple sections: **one text block** per text section (newline-separated bullets); a figure section = the picture with an attached caption, or the picture alone with the takeaway in the header.
5. An image in `contain` mode fills the section **width**: widen the section to enlarge the figure.
6. Resize with `resize_poster_sections` (`sectionId`, `edge` = the side that moves, which must face another section, `toPct` or `deltaPct`; it clamps at 80 px wide / 60 px high and says so) and `resize_poster_blocks` (weights, for example image 8, caption 1, text 1). Read the resulting `widthPct` / `heightPct` before the next move.
7. Limits: at most 30 sections, 20 blocks per section, text or caption 4000 characters.

## Recipes

- **Classic 3 columns:** Background -> `placement: right` Methods -> `right` Results -> `nextTo: Results, bottom` Conclusions -> `nextTo: Conclusions, bottom` Acknowledgements -> title last. Result: Background 100 % | Methods 100 % | Results 50 % / Conclusions 25 % / Acknowledgements 25 %.
- **Thin footer:** the 3 columns, then a `bottom` section, then `resize_poster_sections` (footer, `edge: top`, `toPct: 8`).
- **Billboard:** centre = one large key finding plus the main figure below it; narrow left "Background and methods"; narrow right "Details"; title last. Side columns are splits of a column, not bands. Unverified.
- Figure-heavy: a tall column of its own, one image per split section, takeaway in each header.

## Editing safely

Read `get_sketch_outline` / `list_nodes` for the `etag`; pass it to each edit; run edits in sequence. If the user has the poster open in the editor its autosave can overwrite your edits: ask them to close it first and reload after. `render_poster` (`maxSide` 600-2000) is heavy and rate-limited: use it at checkpoints, not after every edit. Delete with `remove_poster_node` only for what the user named.

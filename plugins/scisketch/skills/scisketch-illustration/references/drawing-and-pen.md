# Drawing: shapes, text, lines and the pen tool

Source of truth: `illustration-playbook.md` (sections 4 and 7), the `draw_paths` tool schema, and section 4b of the poster playbook. If this file disagrees with a playbook, the playbook wins.

## Preset shapes: `add_shapes` (up to 25 per call, atomic)

Types: `rect`, `rounded_rect`, `circle`, `ellipse`, `triangle`, `diamond`, `star`, `pentagon`, `hexagon`, `text`, `line`, `arrow` (arrow caps `arrowStart` / `arrowEnd`; `none` removes one).

- Coordinates are slide pixels from the top-left.
- Rect and text are anchored top-left; circle, polygon, star and diamond are anchored at their centre.
- **Text is a separate node** laid over a shape: set its `width` equal to the shape's and `align: center`, and put its `y` about (shape height - font size) / 2 below the shape's top.
- Plan a grid first: boxes on a regular pitch, arrows between box edges, one reading direction.
- `update_nodes` (up to 25 per call) moves, resizes, recolours (`fill`, `stroke`, `strokeWidth`, `cornerRadius`, `rotation`, `opacity`) and re-texts / restyles text. It refuses width and height on `path` and `group` nodes.
- `remove_nodes` is permanent and needs the delete permission. Without it, park the object off canvas (`x`/`y` = -3000) and tell the user.

## The pen tool: `draw_paths`

For anything a preset shape cannot do: a cell, organelle, leaf, neuron, molecule outline, curved arrow, silhouette.

- Up to 25 strokes per call, layered in order (body first, details after). A stroke with no drawn segment rejects the whole batch.
- Give each stroke **either** `svgPath` (M L H V C S Q T A Z) **or** `points`: pen anchors in order, each `{x, y}` with optional Bezier handles `inX/inY` (incoming) and `outX/outY` (outgoing), as offsets from that anchor. Two anchors without handles = a straight line. `closed: yes` joins the last anchor to the first (a fillable shape).
- Style per stroke: `fill` (closed shapes default to soft lavender `#c8c8e8`, open strokes to no fill; `#RRGGBB00` = no fill), `stroke` (default `#334155`), `strokeWidth` (default 2; 0 = no outline), `opacity`, `dash`.
- Placement: draw in a convenient small box (for example 0-100) and use `scale`, then `x` / `y` (they translate the whole stroke after scaling).
- `group: yes` puts everything drawn in the call into one group so it moves as a unit.
- The result is ordinary pen paths the user can reshape point by point in the editor.
- Keep each drawing to a handful of strokes, check with `render_slide`, and redraw (then remove the old strokes) rather than patching geometry. Later `draw_paths` covers earlier text: add labels in a later call.
- A pen drawing of anatomy or structure is a **schematic, not a measured figure**: label it as such when accuracy matters, and only draw what the user described.

## Colour and type reminders (960 x 672 canvas)

Slide title 30-40 px, body 18-24, figure labels 14-18, nothing under 12; one font family, at most two weights; margins 40 px or more; one accent plus neutrals, one meaning per colour; contrast 4.5:1 or better; never red versus green alone; at most about 40 words of body text per slide.

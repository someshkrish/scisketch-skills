# Slides, canvas size and backgrounds

Source of truth: `illustration-playbook.md` (sections 4 to 7) and the tool schemas (`set_slide_size`, `set_slide_background`, ...). If this file disagrees with the playbook, the playbook wins; the preset names and anchors below come from the tool schema.

## Slide setup order

`create_sketch` (kind `illustration`) -> **`set_slide_size` and `set_slide_background` before drawing anything** -> `create_revision` named "Start" -> build. A new illustration has no slides: the first `add_slide` (or an `add_shapes` call without `slideId`) creates the first slide, so call `add_slide` only once per extra slide.

## Canvas size: `set_slide_size`

The default canvas is **960 x 672 px** (10:7). The size is document-wide unless you say otherwise. Give one of:

| Way | Argument | Notes |
| :--- | :--- | :--- |
| Named size | `preset` | `Default` (960x672, the Reset button), `Presentation 16:9` (1920x1080), `Presentation 4:3` (1024x768), `1-Column Figure` (340x340), `2-Column Figure` (680x500), `A4 Document` (794x1123), `US Letter` (816x1056), `Instagram Square` (1080x1080), `Twitter/X Post` (1200x675) |
| Exact size | `width` + `height` with `unit` | `px` (default), `in`, `cm`; 96 px per inch |
| Aspect ratio | `aspectRatio` | `16:9`, `10:7`, `4:3`, `1:1`, `2:3`; give one side and the other follows (no side: the current width is kept and the height follows) |

Scope and content handling:
- `applyTo`: `all` (default, "Apply to all slides") or `slide` (only `slideId`, which then keeps its own size).
- `keepContent` says which point of the old canvas the existing objects stay attached to: `top-left` (default, nothing moves, the canvas grows right and down), `top-center`, `top-right`, `middle-left`, `center`, `middle-right`, `bottom-left`, `bottom-center`, `bottom-right` (content moves by the whole change).
- **Objects are never scaled or deleted.** Ones that no longer fit lie outside the canvas: check with `render_slide`. That is why you set the size first.
- The design sizes in the playbook (title 30-40 px, body 18-24, labels 14-18, minimum 12, margins 40 px) are for 960 x 672. For a 1920 x 1080 canvas scale them up accordingly and re-check.

## Background: `set_slide_background`

`colour` (hex) with a `slideId`, or `all: yes` for every slide. Light or dark is the user's choice from the question round; on a dark background keep contrast at 4.5:1 or better and check with `lint_slide` (it measures contrast).

## Slide operations

| Tool | Does |
| :--- | :--- |
| `add_slide` | new slide (give a `title`) |
| `rename_slide` | rename; keep numbering consistent with the final order |
| `duplicate_slide` | copy a slide (optional `title`, `position`); the way to keep title position, fonts and margins identical across the deck |
| `move_slide` | `position` (1..n) or `direction` (`up`, `down`, `beginning`, `end`) |
| `remove_slide` | needs the delete permission and `confirmTitle` (the exact title); the last slide cannot go; only on the user's request |

Deck structure: title slide first, content slides (one idea each, sentence-style titles), closing slide last (3-4 takeaways, references or funding). Build the title slide once and `duplicate_slide` it for the rest.

## Reading and editing objects

`get_sketch_outline` (slides, ids, per-slide size and colour, the `etag`) and `list_nodes` (ids, positions, sizes, colours, text; an object with `isPdb: true` is a protein). Every edit needs the latest `etag` and returns a new one; run edits one after another, never in parallel. `update_nodes` and `add_shapes` take up to 25 objects per call (atomic).

Z-order is call order: shapes first, labels after.

## Checking

`render_slide` after building each slide, then `lint_slide` (overlaps, clipped or spilling text, low contrast, tiny fonts, arrows touching nothing; numbered problems with ready `update_nodes` fixes). **If a render fails, stop** and report: do not keep building blind and do not make a local stand-in.

## Revisions

`create_revision` at milestones and always before reporting done; `list_revisions` (newest first), `restore_revision` to build on earlier work (it refuses to overwrite unsaved content: `create_revision` first, or `discardCurrent: yes` only when the user said so), `render_revision` to see an old state, `compare_revisions` for a diff. Marking a revision FINAL is the owner's action in the editor, never a tool.

# Poster styles: theme, colours, text, borders, images

Source of truth: `get_poster_guide` (sections `design`, `tools`, `build`). If this file disagrees with the guide, the guide wins. Sizes in tools are **inches** (96 px per inch in the file) unless stated; font sizes are px (pt x 1.333). Read current values with `list_nodes` (`style`) and `get_poster_settings`.

## Order of a style pass

1. `style_poster`: **theme first** (the baseline), then the user's specifics as overrides.
2. `update_nodes`: typography on every text block, in one batch of at most 25.
3. `style_poster_node`: exceptions (a highlight header, borders, image zoom).
4. `render_poster`, judge, fix. At most three render cycles.

## Themes (12)

Classic Blue, Navy Blue, Bright Blue, Classic Teal, Bright Teal, Forest Green, Classic Purple, Berry Purple, Classic Magenta, Classic Red, Bright Red, Sunset Orange. Blue, teal, green, navy for neutral science; red and orange for emphasis only. One theme, used consistently; highlight one section (usually Results) with a different header colour.

## `style_poster` (whole poster)

| Setting | Argument |
| :--- | :--- |
| Theme | `theme` |
| Canvas colour | `backgroundColor` |
| Title banner fill / text | `titleBackground`, `titleTextColor` |
| Section header bar / header text | `headerColor`, `headerTextColor` |
| Section background | `sectionBackground` |
| Spacing | `sectionGap` (0.5-0.75 in), `contentMargin` (0.3-0.5 in), `headerHeight` (about 1.1 in when headers are 72-80 px) |
| Text boxes | `textBackground` (transparent or white), `textPadding`, `textPaddingX`, `textPaddingY` (0.2-0.4 in) |

Bulk text styling skips title-banner text on purpose. Title-banner text is already coloured for contrast: **never recolour it by hand** (default black is invisible on a dark banner).

## `style_poster_node` (up to 25 nodes per call, atomic)

| Setting | Argument |
| :--- | :--- |
| Box / frame background | `background` |
| Header bar colour (`#RRGGBB00` = transparent), height 0.3-5 in | `headerColor`, `headerHeight` |
| Header text colour | `headerTextColor` (not by editing the header text) |
| Padding | `padding`, `paddingTop`, `paddingRight`, `paddingBottom`, `paddingLeft` |
| Content margin; this section's own gap | `contentMargin`, `sectionGap` |
| **Border** (title banner or section): colour (`#RRGGBB00` = none), width 0-10 px, edges (top / bottom / left / right), per-edge insets (-100 to 100 %) | `borderColor`, `borderWidth`, `borderEdges`, `borderInsets` |
| **Header border** | `headerBorderColor`, `headerBorderWidth`, `headerBorderEdges`, `headerBorderInsets` |
| **Picture fit** | `fit`: `contain`, `cover`, `fill` |
| **Picture pan and zoom inside its frame** | `imageOffsetX`, `imageOffsetY` (-500 to 500), `imageScale` (0.1-5): crop a figure to a region (scale 2 plus offsets), centre a micrograph, nudge a logo |

## Text: `update_nodes` (the editor's whole Text panel)

| Setting | Field |
| :--- | :--- |
| Wording | `text` (create with `add_poster_text`; title banner: title as `text`, authors as `caption`) |
| Font | `fontFamily`: **Roboto, Inter, Outfit, Helvetica** (anything else is refused) |
| Size | `fontSize` (up to 200) |
| Colour | `fill` (stored as `textColor`) |
| Bold / italic | `fontStyle`: `normal`, `bold`, `italic`, `bold italic`; **default is bold**; italic for species and gene symbols |
| Horizontal align | `align`: `left`, `center`, `right`, `justify`; **default for text is justify: set `left`** |
| Vertical align | `verticalAlign`: `top`, `middle`, `bottom` |
| Line spacing | `lineHeight` 0.8-3 |
| Lists | `listStyle`: `bullet`, `ordered`, `none` |
| Underline | `textDecoration`: `underline` / `none` |

`update_nodes` refuses non-text poster nodes (use `style_poster_node`). Headers restyle through `update_nodes` too.

## Type targets (48 in wide canvas)

| Element | Editor `fontSize` px | Floor px |
| :--- | :--- | :--- |
| Title | 135-160 (bold) | 115 |
| Section header | 72-80 | 48 |
| Body | 52-60 in a 3-column layout (64-72 in 2 columns) | 40 |
| Caption | 36-44 | 32 |

The tool defaults (text 30, caption 24, title 96, header 48) are **below** these: raise them after adding text. Same size for all blocks of a kind. Set body and captions `align: left`, body `fontStyle: normal` (captions and title stay bold). Pick body size by line length (45-65 characters). If text fills under half its box raise the size; if it overflows cut words, never shrink type. After `set_poster_canvas`, multiply sizes, padding and gaps by `typeScaleVs48in` from its result.

## Text budget

Classic: at most 800 words (intro 150-200, methods 150-200, results about 200 plus captions, conclusions 120-200, acknowledgements 40 or less). Billboard: at most 350 (headline 25, every other block 60). Sentence case, no ALL CAPS, 3-4 takeaways.

## Colour and contrast

Dark text on white or very light panels for body copy; 4.5:1 minimum (7:1 for body if possible); no red-versus-green; blue and orange are a safe pair; avoid gradients, textures, shadows. A brand colour that fails 4.5:1 with its text gets a lighter or darker text colour, and you tell the user.

## Backgrounds

- Canvas colour: `style_poster` / `set_poster_canvas` `backgroundColor`.
- Background **image**: `set_poster_background_image` (`action` `set` with an upload `fileId`, or `clear`). Use a very light, low-contrast picture **with the poster's aspect ratio** (the editor stretches it) and keep section backgrounds opaque.
- Logos and QR codes: the user uploads them first; place small with `add_poster_image`, `fit: contain`.

## Headers

Remove a header (`remove_poster_node` on the header id) when a section is a pure picture or a logo strip, and put the takeaway in an attached caption (`attach_poster_caption`). Bring it back with `add_poster_header`. Keep headers that name a section the reader must find. Never use filler text.

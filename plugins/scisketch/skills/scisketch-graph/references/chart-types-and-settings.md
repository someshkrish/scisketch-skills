# Chart types and every style setting

Source of truth: `get_graph_guide` (sections `charts`, `settings`, `design`, `build`, `limits`). If this file disagrees with the guide, the guide wins. Sizes are pt on the chart as drawn.

## Chart types (`chartType`, 13)

| `chartType` | For | Needs | Trap |
| :--- | :--- | :--- | :--- |
| `column` | one value per category (summary table) | `xAxis`, `yAxes`; `grouping` optional | one bar per row; **rows are not averaged**; same x + group twice: the later row replaces the earlier |
| `barh` | rankings, long category names | as `column` | first dataset row is drawn at the **top**: sort the CSV in reading order |
| `mean_point` | replicates by group: mean with error bars | `xAxis`, `yAxes`; `grouping` optional | draws mean +/- sample SD; the honest default for experiments |
| `mean_line` | every point plus the mean bar, small n | same | no error bars, no joining line |
| `box` | distribution, n of about 5+ per group | `xAxis` (groups), `yAxes` | needs several rows per group |
| `violin` | distribution shape, n of about 20+ | as `box` | |
| `scatter` | two numeric variables | numeric `xAxis`, `yAxes`; `grouping` | one point per row |
| `line` | trend over a continuous x | `xAxis`, `yAxes`; `grouping` | mean per x with SD bars |
| `doseresponse` | concentration-response | numeric `xAxis` (concentration), one `yAxes`; `grouping` | 4-parameter logistic fit, at least 4 points per group |
| `pie`, `donut` | parts of a whole, 5 slices or fewer | `category`, `value` | no axes; prefer `barh` for more |
| `heatmap` | a matrix | `xAxis`, one `yAxes`, `value` | |
| `well_plate` | plate readouts | `xAxis` (plate column), one `yAxes` (plate row), `value` | |

Replicates in `column` are the usual mistake: use `mean_point` / `box` / `violin` / `scatter`, or pre-average into a new dataset. Not available: histogram, bubble, radar.

## Data arguments

`name` (1-120 chars), `chartType`, `xAxis`, `yAxes` (up to 10), `grouping`, `category`, `value` (empty string clears one), `filters` on `update_graph`: `[{column, selectedValues: [...]}]` (up to 10; an empty list removes all). Leave `dataLayout` at `long`. `create_dataset` needs a `sketchId`, pasted CSV up to 5000 rows x 50 columns; write headers as final axis titles with units, or set `xLabel` / `yLabel`. Data cannot be edited in place: create a new dataset from corrected CSV.

## Style arguments (all on `create_graph` and `update_graph`; update merges)

| Panel | Argument | Values / default |
| :--- | :--- | :--- |
| Text & labels | `title`, `xLabel`, `yLabel` | `xLabel` titles the category axis even on `barh`; `categoryLabel`, `valueLabel` are stored for pie but draw nothing |
| Fonts | `fontFamily` | `sans-serif` (Arial-compatible, default), `Helvetica`, `Roboto`, `serif`, `monospace`, `Source Code Pro`, `DejaVu Sans` |
| | `fontStyle`, `textColor` | `normal`/`italic`; hex (default `#222222`) |
| | `titleFontSize` (8-24), `titleFontWeight` | 14, `bold` |
| | `axisFontSize` (7-20), `axisFontWeight` | 12, `normal` |
| | `tickFontSize` (6-18) | 10 |
| Colour | `palette` | scisketch, scisketch_ocean, scisketch_coral, scisketch_amber, pastel_candy, pastel_spring, pastel_forest, ocean, warm, muted, mono_blue, mono_green, mono_red, mono_purple, mono_amber, mono_grey |
| | `colors` | up to 12 hex in order; overrides `palette` |
| | `barColor` | one hex for a one-series bar chart; wins over both |
| Legend | `legendPosition` | `none`, `best`, `inside_<top\|center\|bottom>_<left\|center\|right>`, `outside_<top\|center\|bottom>_<left\|right>` |
| Background & grid | `bgColor`, `grid`, `gridColor` | `transparent` or hex; `show`/`hide`; hex (default `#DDDDDD`) |

A one-series bar chart is one colour by default. Series each get a distinct colour (palettes grow to the number of series; mono themes spread dark to light). Use a mono theme for ordered series (time, dose).

## Sizes by destination

| Destination | title / axis / tick | Other |
| :--- | :--- | :--- |
| Screen | 14 / 12 / 10 | defaults |
| Paper figure | 14-16 / 12-14 / 10-12 | `bgColor #FFFFFF` |
| Illustration slide drawn at its placement | 14-16 / 12-14 / 11-13 | real sizes; do not go bigger; `showChartTitle: no` if the slide has a heading |
| Slide at default size, scaled (`graphFit: native`) | 18-20 / 16-18 / 14-16 | |
| **Poster** | **22-24 / 18-20 / 16-18** | short or empty title; same font and colours across graphs |

## Checking

`create_graph` / `update_graph` draw and store a preview (`previewImage`). `render_graph` (with `placeWidth` / `placeHeight` to preview a slide placement, `showChartTitle`) returns the picture; judge it, fix with one `update_graph`, at most three rounds. `save_graph_preview` backfills older graphs. **If a render fails, stop** and report.

Checklist: right chart for the question; bars start at zero; error bars and n stated in the text beside it; readable at the destination; axis titles with units; one colour per series, distinct colours for distinct series, colour-blind safe; legend hidden for one series and clear of data; values match the dataset (spot-check two or three).

## Not available

Axis range, log scale, broken axes, second y axis, reference lines, significance stars or annotations (say significance in the text); choosing SD versus SEM versus CI (fixed: sample SD); bar width, bar order (sort the dataset), one custom bar colour, stacked bars, chart size or aspect ratio; uploading a workbook (the user uploads in SciSketch; pasted CSV works).

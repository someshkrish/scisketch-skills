# scisketch-skills

Installable [Agent Skills](https://agentskills.io/specification) that teach Claude to work with SciSketch. One plugin, four skills, plus the SciSketch connector:

| Skill | Use it to |
| :--- | :--- |
| `scisketch-illustration` | build, extend or restyle an illustration deck |
| `scisketch-graph` | create or restyle a chart from data |
| `scisketch-poster` | build or restyle a conference poster |
| `scisketch-notes` | save notes and notebooks, find what was saved |

The three build skills also know how to build from the user's saved notes (`get_notes_guide`, `list_notebooks`, `get_notebook`, `read_note`, `link_sources`).

## Design: thin skills, one source of truth

The skills do not copy the playbooks. Each one checks the connection (`whoami`), then tells Claude to call the server's guide tool (`get_illustration_guide`, `get_graph_guide`, `get_poster_guide`, `get_notes_guide`). The guides live in `scisketch-server/src/main/resources/mcp/*.md`; editing one updates every user at once, with nothing to reinstall. Update a skill only when a trigger phrase, the setup help, or the notes flow changes.

A skill cannot reach SciSketch by itself. The SciSketch connector must be connected, which the plugin bundles (`plugins/scisketch/.mcp.json`, URL `https://scisketch-client.vercel.app/mcp`; it must equal the server's `OAUTH_ISSUER` + `/mcp`).

Saving notes needs the `notes:write` permission when the user approves the connector.

## Reference files

Each build skill keeps its detail in `references/`, read only when the job needs it (so `SKILL.md` stays short). Every reference names the server guide section it comes from; the guide wins if they disagree.

| Skill | References |
| :--- | :--- |
| `scisketch-illustration` | `slides-and-canvas.md` (canvas size, presets, slide settings, revisions), `drawing-and-pen.md` (shapes, pen tool), `proteins-pdb.md` (PDB search, structure and colour styles, camera), `cross-import.md` |
| `scisketch-graph` | `chart-types-and-settings.md` (13 chart types, every style setting, sizes per destination), `cross-import.md` |
| `scisketch-poster` | `canvas-and-layout.md`, `styles-and-text.md` (themes, colours, text, borders, images), `diagrams-and-structures.md`, `cross-import.md` |

`cross-import.md` (graph, slide and upload to illustration or poster) is the same file in all three skills, because a skill uploaded to claude.ai alone must be self-contained; `scripts/package.py` fails if the copies differ. It also fails if a reference is not linked from its `SKILL.md`.

Some facts here are not in the server guides (they come from the tool schemas): the PDB style options, the slide-size presets and the canvas anchors. If a tool's arguments change, update the matching reference; the guides themselves are the better place for them long term.

## Install

### Claude Code

```bash
claude plugin marketplace add https://gitlab.com/sciketch/scisketch-skills.git
claude plugin install scisketch@scisketch
```

(or `/plugin marketplace add …` and `/plugin install scisketch@scisketch` inside a session). Then `/mcp` to authenticate the `scisketch` server. Skills appear as `/scisketch:scisketch-poster` etc. and trigger on their own from what the user asks.

### claude.ai and Claude Desktop

1. Run `python3 scripts/package.py`.
2. **Customize > Plugins > Add > Upload plugin**, choose `dist/scisketch-plugin.zip`; open the plugin's **Connectors** tab and connect SciSketch.
   Or one skill at a time: **Customize > Skills > + > Upload a skill**, choose `dist/skills/<skill>.zip`, and add the connector under **Customize > Connectors** (URL above).
3. Code execution and file creation must be enabled for skills to run.

### Team or Enterprise organisations

Owners: **Organization settings > Plugins & skills > Inventory > Add**, upload `dist/scisketch-plugin.zip` and choose the default access (available, installed by default, or required).

## Rules for editing a skill

- Folder name = `name` in the frontmatter; lowercase letters, digits, hyphens; `description` at most 1024 characters.
- Frontmatter keys only from `name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`. claude.ai and the Skills API reject other keys (Claude Code-only keys such as `when_to_use` would break the upload).
- Refer to tools by their plain names (`get_poster_guide`), not `mcp__…` ids, which differ per client.
- Keep `SKILL.md` under 500 lines.
- Run `python3 scripts/package.py` (validates, then builds `dist/`) and `claude plugin validate .` before pushing. Bump `version` in `plugin.json` and the skills' `metadata.version` for a release.

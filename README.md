# scisketch-skills

Installable [Agent Skills](https://agentskills.io/specification) that teach Claude to work with SciSketch. One plugin, four skills, plus the SciSketch connector:

| Skill | Use it to |
| :--- | :--- |
| `scisketch-illustration` | build, extend or restyle an illustration deck |
| `scisketch-graph` | create or restyle a chart from data |
| `scisketch-poster` | build or restyle a conference poster |
| `scisketch-notes` | save notes and notebooks, find what was saved |

The three build skills also know how to build from the user's saved notes (`list_notebooks`, `get_notebook`, `read_note`, `link_sources`, following `notes-playbook.md`).

## Design: the skills are the playbooks

The server no longer serves guides (`get_*_guide` tools and `mcp/*.md` were removed on 2026-10-25). Each skill is self-contained: `SKILL.md` has the workflow and the rules that always hold, and `references/` holds the full playbook plus per-feature detail. A skill uploaded to claude.ai on its own therefore works without the other skills.

A skill cannot reach SciSketch by itself. The SciSketch connector must be connected, which the plugin bundles (`plugins/scisketch/.mcp.json`, URL `https://scisketch-client.vercel.app/mcp`; it must equal the server's `OAUTH_ISSUER` + `/mcp`). Notes need the `notes:write` permission (reading: `notes:read`) when the user approves the connector.

Trade-offs to know: a client that connects without these skills gets the tools and a few short tips but not the playbooks, and a playbook change reaches users when they update the plugin.

Keeping skills and server in step: run `python3 scripts/check_server.py` after changing server tools. It reads `../scisketch-server` and fails if a skill names a tool that does not exist, a server tool is in no skill, or an option (chart type, palette, graph style argument, PDB style, slide preset, canvas anchor, poster canvas preset, notes scope) is undocumented.

## Reference files

| Skill | References |
| :--- | :--- |
| `scisketch-illustration` | `illustration-playbook.md` (the full playbook), `slides-and-canvas.md` (canvas size, the 9 presets, anchors, slide settings, revisions), `drawing-and-pen.md` (shapes, pen tool), `proteins-pdb.md` (PDB search, structure and colour styles, camera), plus the shared files below |
| `scisketch-graph` | `graph-playbook.md` (13 chart types, every style setting, sizes per destination), plus the shared files |
| `scisketch-poster` | `poster-playbook.md` (design rules, layout physics, every element setting, 13 canvas presets, build phases), `diagrams-and-structures.md` (pen tool and PDB styles for poster figures), plus the shared files |
| `scisketch-notes` | `notes-playbook.md` |

Shared files, identical in every skill that carries them (a skill uploaded to claude.ai alone must be self-contained; `scripts/package.py` fails if the copies differ, or if a reference is not linked from its `SKILL.md`): `cross-import.md` (graph, slide and upload to illustration or poster), `graph-playbook.md` (illustration, poster), `notes-playbook.md` (all four), `workspace-and-permissions.md` (finding, organising, permissions, deleting; illustration, graph, poster).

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
- Refer to tools by their plain names (`create_graph`), not `mcp__…` ids, which differ per client.
- Keep `SKILL.md` under 500 lines.
- Run `python3 scripts/package.py` (validates, then builds `dist/`) and `claude plugin validate .` before pushing. Bump `version` in `plugin.json` and the skills' `metadata.version` for a release.

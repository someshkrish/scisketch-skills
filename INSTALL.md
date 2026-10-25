# Install the SciSketch skills (demo pack)

The SciSketch skills teach Claude to build SciSketch illustrations, graphs and posters, and to save and use your notes. They work through the **SciSketch connector**, so you need a SciSketch account.

You received a folder (or zip) with this layout:

```
scisketch-demo-pack/
  INSTALL.md                      this file
  claude-ai/scisketch-plugin.zip  everything in one upload (claude.ai and Claude Desktop)
  claude-ai/skills/*.zip          the same skills one at a time (optional)
  claude-code/scisketch-skills/   the same thing as a folder, for Claude Code
```

## Before you start

- A SciSketch account (you will sign in to it when Claude asks to connect).
- Claude on a plan that allows custom skills or plugins (Pro, Max, Team or Enterprise), signed in to claude.ai, Claude Desktop or Claude Code.
- On claude.ai and Desktop, **Code execution and file creation** must be switched on (Settings > Capabilities). Skills do not run without it.
- The SciSketch connector address: `https://scisketch-client.vercel.app/mcp`

## Option A: claude.ai or Claude Desktop

1. Open **Customize > Plugins** and choose **Add**, then **Upload plugin**.
2. Select `claude-ai/scisketch-plugin.zip`. Do not unzip it first.
3. Open the plugin's **Connectors** tab and connect **SciSketch**. A SciSketch page opens: sign in, choose your workspace, and approve. The connector should show **Connected**.
4. Start a new chat and try: *"Using SciSketch, make a 4-slide illustration deck about how CRISPR works."*

If your account has no **Plugins** page, install the skills one at a time instead: **Customize > Skills > + > Upload a skill**, choose each zip from `claude-ai/skills/` (four uploads), then add the connector under **Customize > Connectors > Add custom connector** with the address above.

Menu names change between app versions. If you cannot find an item, look for "Plugins", "Skills" or "Connectors" under Settings or Customize.

## Option B: Claude Code

1. Unzip the pack somewhere permanent (Claude Code reads the folder when you install and again when it updates).
2. In a terminal:

   ```bash
   claude plugin marketplace add /full/path/to/scisketch-demo-pack/claude-code/scisketch-skills
   claude plugin install scisketch@scisketch
   ```

3. Start `claude`, run `/mcp`, choose **scisketch**, and **Authenticate**. Sign in to SciSketch and approve.
4. Check that the skills loaded: they appear as `/scisketch:scisketch-poster`, `/scisketch:scisketch-graph`, `/scisketch:scisketch-illustration`, `/scisketch:scisketch-notes`. Claude also uses them on its own when you ask for a poster, graph, deck or notes.

To try the plugin for one session without installing it: `claude --plugin-dir /full/path/to/scisketch-demo-pack/claude-code/scisketch-skills/plugins/scisketch`.

## What to ask

- *"Make a poster in SciSketch from this abstract: ..."*
- *"Plot this CSV as a dose-response curve in SciSketch."*
- *"Build a slide deck from my SciSketch notebook 'Wnt paper'."*
- *"Save this to my SciSketch notes."*

Claude will usually ask one round of questions first (audience, size, colours). Work lands in your SciSketch account; open it there to review. If the sketch is open in the SciSketch editor while Claude edits it, close it first, or your editor's autosave can overwrite Claude's changes.

## Notes permission

Reading notes needs the notes permission, and saving notes needs the notes write permission. Approve it on the SciSketch consent page when you connect. If Claude says it cannot read or save notes, disconnect and connect again, and allow it.

## Updating

You will get a new pack when the skills change. Remove the old one first, then install again.

- claude.ai / Desktop: **Customize > Plugins**, remove SciSketch, upload the new `scisketch-plugin.zip`.
- Claude Code: `claude plugin uninstall scisketch@scisketch`, `claude plugin marketplace remove scisketch`, then repeat Option B with the new folder.

## Troubleshooting

| What you see | What to do |
| :--- | :--- |
| Claude says the SciSketch tools are not available | The connector is not connected. Connect it (Option A step 3, Option B step 3), then start a new chat. |
| A tool is missing, or "tool not available" after a SciSketch update | Your session has an old tool list. Reconnect the connector or start a new chat / session. |
| Claude says a permission is missing | Reconnect and approve all the permissions on the SciSketch page. Delete permissions are never granted to Claude. |
| Upload error such as "SKILL.md not found" or "unexpected key" | You uploaded the wrong file or an unzipped copy. Upload `scisketch-plugin.zip` or a zip from `claude-ai/skills/` exactly as given. |
| Skills never seem to trigger | Check that code execution is on (claude.ai), and that the plugin shows as enabled. Name the product in your request ("in SciSketch"). |
| Sign-in page does not open | Allow pop-ups for claude.ai, or try again in another browser. |

## For the person handing out the pack

Run `python3 scripts/package.py` in the `scisketch-skills` repo. It validates the skills and writes `dist/scisketch-demo-pack.zip`, the file to send. Org owners on Team or Enterprise can instead upload `claude-ai/scisketch-plugin.zip` once under **Organization settings > Plugins & skills > Inventory > Add** and set it to "installed by default" or "available to install", so demo users get it without uploading anything.

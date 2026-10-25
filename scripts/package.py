#!/usr/bin/env python3
"""Validate every skill, then build the zips for claude.ai into dist/.

dist/scisketch-demo-pack.zip       everything for demo users (INSTALL.md, both upload paths)
dist/scisketch-plugin.zip         the whole plugin (Customize > Plugins > Upload plugin)
dist/skills/<skill-name>.zip      one zip per skill (Customize > Skills > Upload a skill)

Frontmatter is limited to the keys claude.ai and the Skills API accept.
"""
import json, re, sys, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "scisketch"
ALLOWED = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
SHARED = {"cross-import.md", "graph-playbook.md", "notes-playbook.md", "workspace-and-permissions.md"}  # same text in every skill that carries it
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
errors = []


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append(f"{path}: no frontmatter")
        return {}, text
    keys, block = {}, m.group(1)
    for line in block.splitlines():
        if re.match(r"^[A-Za-z][\w-]*:", line):
            k, _, v = line.partition(":")
            keys[k] = v.strip()
    return keys, text


skills = sorted(p for p in (PLUGIN / "skills").iterdir() if p.is_dir())
for d in skills:
    md = d / "SKILL.md"
    if not md.exists():
        errors.append(f"{d}: missing SKILL.md")
        continue
    fm, text = frontmatter(md)
    extra = set(fm) - ALLOWED
    if extra:
        errors.append(f"{md}: keys not accepted outside Claude Code: {sorted(extra)}")
    name = fm.get("name", "")
    if not NAME_RE.match(name) or len(name) > 64:
        errors.append(f"{md}: bad name {name!r}")
    if name != d.name:
        errors.append(f"{md}: name {name!r} != folder {d.name!r}")
    desc = fm.get("description", "")
    if not (1 <= len(desc) <= 1024):
        errors.append(f"{md}: description is {len(desc)} chars (1-1024)")
    if text.count("\n") > 500:
        errors.append(f"{md}: over 500 lines")

# every reference file must be linked from its SKILL.md, and cross-import.md must be identical everywhere
shared = {}
for d in skills:
    refs = d / "references"
    if not refs.is_dir():
        continue
    body = (d / "SKILL.md").read_text(encoding="utf-8")
    for r in sorted(refs.glob("*.md")):
        if r.name not in body:
            errors.append(f"{d.name}: references/{r.name} is not linked from SKILL.md")
        if r.name in SHARED:
            shared.setdefault(r.name, {}).setdefault(r.read_text(encoding="utf-8"), []).append(d.name)
for fname, variants in shared.items():
    if len(variants) > 1:
        errors.append(f"references/{fname} differs between skills: " + "; ".join(",".join(v) for v in variants.values()))

for f in (ROOT / ".claude-plugin" / "marketplace.json", PLUGIN / ".claude-plugin" / "plugin.json", PLUGIN / ".mcp.json"):
    try:
        json.loads(f.read_text())
    except Exception as e:
        errors.append(f"{f}: {e}")

if errors:
    print("\n".join(errors))
    sys.exit(1)

dist = ROOT / "dist"
(dist / "skills").mkdir(parents=True, exist_ok=True)


def add_tree(z, base, arc_root):
    for p in sorted(base.rglob("*")):
        if p.is_file() and p.name != ".DS_Store":
            z.write(p, (arc_root / p.relative_to(base)).as_posix())


with zipfile.ZipFile(dist / "scisketch-plugin.zip", "w", zipfile.ZIP_DEFLATED) as z:
    add_tree(z, PLUGIN, Path("."))
for d in skills:
    with zipfile.ZipFile(dist / "skills" / f"{d.name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        add_tree(z, d, Path(d.name))
# demo pack: one zip to hand to users who cannot reach the (private) repo
pack = "scisketch-demo-pack"
with zipfile.ZipFile(dist / f"{pack}.zip", "w", zipfile.ZIP_DEFLATED) as z:
    z.write(ROOT / "INSTALL.md", f"{pack}/INSTALL.md")
    z.write(dist / "scisketch-plugin.zip", f"{pack}/claude-ai/scisketch-plugin.zip")
    for d in skills:
        z.write(dist / "skills" / f"{d.name}.zip", f"{pack}/claude-ai/skills/{d.name}.zip")
    add_tree(z, ROOT / ".claude-plugin", Path(pack) / "claude-code" / "scisketch-skills" / ".claude-plugin")
    add_tree(z, PLUGIN, Path(pack) / "claude-code" / "scisketch-skills" / "plugins" / "scisketch")
print(f"ok: {len(skills)} skills validated, zips in {dist} (send {pack}.zip)")

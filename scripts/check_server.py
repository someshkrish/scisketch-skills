#!/usr/bin/env python3
"""Check that the skills cover what the server actually offers.

Reads the Java sources of ../scisketch-server and fails when:
  - a tool name used in the skills does not exist on the server (the skills would send a model to call nothing), or
  - a server tool is mentioned in no skill, or
  - an option the server accepts (chart types, palettes, graph style arguments, PDB styles, slide presets,
    canvas anchors, poster canvas presets, notes scopes) is missing from the skills' text.

The server no longer serves guides, so this is the drift guard the old guide tests were. Run it after changing
tools: python3 scripts/check_server.py [path/to/scisketch-server]
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SERVER = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT.parent / "scisketch-server"
MCP = SERVER / "src/main/java/com/scisketch/render/mcp"
if not MCP.is_dir():
    sys.exit(f"server sources not found at {MCP}")

java = {p: p.read_text(encoding="utf-8", errors="ignore") for p in MCP.rglob("*.java")}
all_java = "\n".join(java.values())
skills_text = "\n".join(p.read_text(encoding="utf-8") for p in (ROOT / "plugins").rglob("*.md"))

tools = set(re.findall(r'McpTool\.(?:readOnly|write)\(\s*"([a-z_]+)"', all_java))
errors = []
EXAMPLES = {"peak_temp_c"}  # sample column names used in the poster text, not tools

# 1. every snake_case name in backticks that looks like a tool must exist
for tok in sorted(set(re.findall(r"`([a-z][a-z0-9]*(?:_[a-z0-9]+)+)`", skills_text))):
    if tok not in tools and tok not in all_java and tok not in EXAMPLES:
        errors.append(f"skills name `{tok}`, which is not in the server")

# 2. every tool is mentioned somewhere
for t in sorted(tools):
    if f"`{t}`" not in skills_text:
        errors.append(f"tool `{t}` is mentioned in no skill")


def block(src, start, end=");"):
    i = src.index(start)
    return src[i:src.index(end, i)]


def need(label, values):
    for v in sorted(set(values)):
        if v not in skills_text:
            errors.append(f"{label} `{v}` is not documented in any skill")


g = (MCP / "GraphMcpTools.java").read_text()
need("graph style argument", re.findall(r'ToolArg\.\w+\("(\w+)"', block(g, "STYLE_ARGS = List.of(", "\n    );") if "\n    );" in g[g.index("STYLE_ARGS = List.of("):] else block(g, "STYLE_ARGS = List.of(")))
need("chart type", re.findall(r'"(\w+)"', block(g, "CHART_TYPES = {", "};")))
need("palette", re.findall(r'BY_ID\.put\("(\w+)"', (MCP / "GraphPalettes.java").read_text()))

p = (MCP / "ProteinMcpTools.java").read_text()
for name in ("STRUCTURE_STYLES", "COLOR_STYLES", "BORDER_STYLES", "SHADING_STYLES"):
    need("protein option", re.findall(r'"([\w-]+)"', block(p, f"{name} = List.of(")))

s = (MCP / "scene/SlideOps.java").read_text()
need("slide size preset", re.findall(r'm\.put\("([^"]+)", new int', s))
need("aspect ratio", re.findall(r'm\.put\("([^"]+)", \d', block(s, "private static Map<String, Double> aspects()", "return m;")))
need("canvas anchor", re.findall(r'"([a-z]+-[a-z]+|center)"', block(s, "KEEP = List.of(")))

po = (MCP / "scene/PosterOps.java").read_text()
need("poster canvas preset", re.findall(r'new CanvasPreset\("([^"]+)"', po))

ap = (SERVER / "src/main/java/com/scisketch/render/security/apitoken/ApiScope.java")
if ap.exists():
    need("API scope", [x for x in re.findall(r'"([a-z]+:[a-z]+)"', ap.read_text()) if x.startswith("notes:")])

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"ok: {len(tools)} server tools, all named in the skills; options documented")

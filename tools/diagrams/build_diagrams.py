"""Build every diagram in assets/images from one place, in one style.

Usage (from the repository root):

    python tools/diagrams/build_diagrams.py

Style rules:
- Two colors only: navy #2a2b86 for text and lines, gold #fcaf16 as a fill
  for the one or two things the reader must notice.
- Right-angle connectors with rounded corners, labels above the line.
- No shadows, no gradients, no emoji.
- Fonts fall back to system fonts, because GitHub shows SVG files as images.
- Every SVG has a <title> and a <desc> for screen readers.
"""
import sys
from pathlib import Path

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2] / "assets" / "images"

SANS = "Montserrat, 'Segoe UI', 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', Consolas, 'Courier New', monospace"
SERIF = "'Playfair Display', Georgia, 'Times New Roman', serif"

PAPER, PAPER2 = "#fcfcff", "#f3f3fb"
INK, MUTED, SOFT = "#2a2b86", "#5153c9", "#8b8cdb"
RULE, RULE_SOLID = "rgba(42,43,134,0.12)", "#d9daf3"
ACC, ACC_TINT, ACC_STROKE = "#fcaf16", "rgba(252,175,22,0.22)", "#c78503"

KIND = {  # fill, stroke, dash
    "focal": (ACC_TINT, ACC_STROKE, None),
    "step": ("#ffffff", INK, None),
    "store": ("rgba(42,43,134,0.05)", MUTED, None),
    "external": ("rgba(42,43,134,0.03)", "rgba(42,43,134,0.30)", None),
    "input": ("rgba(81,83,201,0.10)", SOFT, None),
    "optional": ("rgba(42,43,134,0.02)", "rgba(42,43,134,0.20)", "4,3"),
    "security": ("rgba(252,175,22,0.05)", ACC_STROKE, "4,4"),
}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class Svg:
    def __init__(self, slug, w, h, title, desc, bg=PAPER):
        self.slug, self.w, self.h = slug, w, h
        self.back, self.front = [], []  # connectors/labels first, nodes after
        self.head = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-labelledby="{slug}-title {slug}-desc">\n'
            f'  <title id="{slug}-title">{esc(title)}</title>\n'
            f'  <desc id="{slug}-desc">{esc(desc)}</desc>\n'
            "  <defs>\n"
            f'    <marker id="{slug}-arrow" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0, 8 3, 0 6" fill="{MUTED}"/></marker>\n'
            f'    <marker id="{slug}-arrow-ink" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0, 8 3, 0 6" fill="{INK}"/></marker>\n'
            f'    <marker id="{slug}-arrow-gold" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0, 8 3, 0 6" fill="{ACC}"/></marker>\n'
            f'    <marker id="{slug}-start" markerWidth="8" markerHeight="6" refX="1" refY="3" orient="auto"><polygon points="8 0, 0 3, 8 6" fill="{MUTED}"/></marker>\n'
            "  </defs>\n"
            f'  <rect width="{w}" height="{h}" fill="{bg}"/>\n'
        )

    # ---- primitives -------------------------------------------------------
    def text(self, x, y, s, size=12, color=INK, weight=400, family=SANS, anchor="start",
             spacing=None, italic=False, layer="front"):
        attrs = f'x="{x}" y="{y}" fill="{color}" font-size="{size}" font-family="{family}"'
        if weight != 400:
            attrs += f' font-weight="{weight}"'
        if anchor != "start":
            attrs += f' text-anchor="{anchor}"'
        if spacing:
            attrs += f' letter-spacing="{spacing}"'
        if italic:
            attrs += ' font-style="italic"'
        (self.front if layer == "front" else self.back).append(f"  <text {attrs}>{esc(s)}</text>")

    def rect(self, x, y, w, h, fill, stroke=None, rx=6, dash=None, sw=1, layer="front", opacity=None):
        a = f'x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"'
        if stroke:
            a += f' stroke="{stroke}" stroke-width="{sw}"'
        if dash:
            a += f' stroke-dasharray="{dash}"'
        if opacity is not None:
            a += f' opacity="{opacity}"'
        if layer == "bottom":
            self.back.insert(0, f"  <rect {a}/>")
        else:
            (self.front if layer == "front" else self.back).append(f"  <rect {a}/>")

    def node(self, x, y, w, h, kind, name, sub=None, tag=None, name2=None, center=True,
             name_size=12, dark=False):
        fill, stroke, dash = KIND[kind]
        self.rect(x, y, w, h, PAPER if not dark else "#2a2b86", rx=6)  # opaque mask
        self.rect(x, y, w, h, fill, stroke, rx=6, dash=dash)
        cx = x + w // 2
        lines = [name] + ([name2] if name2 else [])
        n = len(lines) + (1 if sub else 0)
        body_h = len(lines) * (name_size + 4) + (16 if sub else 0)
        top = y + (h - body_h) // 2 + (6 if tag else 0)
        if tag:
            tw = max(28, len(tag) * 5 + 12)
            tw += tw % 4 and 4 - tw % 4
            tstroke = SOFT if kind in ("optional", "external") else stroke
            tcolor = INK if kind == "focal" else (MUTED if kind in ("optional", "external") else stroke)
            self.rect(x + 8, y + 6, tw, 12, "none", tstroke, rx=2, sw=0.8)
            self.text(x + 8 + tw / 2, y + 15, tag, 7, tcolor,
                      family=MONO, anchor="middle", spacing="0.08em")
        ty = top + name_size
        for ln in lines:
            self.text(cx, ty, ln, name_size, INK if not dark else PAPER, 600, anchor="middle")
            ty += name_size + 4
        if sub:
            self.text(cx, ty + 4, sub, 9, MUTED if not dark else "#d9daf3", family=MONO, anchor="middle")

    def path(self, d, color=MUTED, dash=None, marker="arrow", start=False, sw=1.2):
        a = f'd="{d}" fill="none" stroke="{color}" stroke-width="{sw}"'
        if dash:
            a += f' stroke-dasharray="{dash}"'
        if marker:
            a += f' marker-end="url(#{self.slug}-{marker})"'
        if start:
            a += f' marker-start="url(#{self.slug}-start)"'
        self.back.append(f"  <path {a}/>")

    def label(self, cx, line_y, s, above=True, color=SOFT, bg=PAPER, side=None, gold=False):
        """Mono caps label with an opaque mask and a 6-8px gap from the line."""
        w = int(len(s) * 5.4 + 12)
        w += w % 4 and 4 - w % 4
        if side == "right":  # vertical segment at x=cx
            x, y = cx + 8, line_y - 6
            self.rect(x, y, w, 12, ACC_TINT if gold else bg, rx=2, layer="back")
            self.text(x + w / 2, y + 9, s, 8, INK if gold else color, family=MONO, anchor="middle",
                      spacing="0.06em", layer="back")
            return
        y = line_y - 20 if above else line_y + 8
        self.rect(cx - w / 2, y, w, 12, ACC_TINT if gold else bg, rx=2, layer="back")
        self.text(cx, y + 9, s, 8, INK if gold else color, family=MONO, anchor="middle",
                  spacing="0.06em", layer="back")

    def elbow(self, x1, y1, x2, y2, xm, r=8, **kw):
        """Horizontal, vertical at xm, horizontal. Rounded corners."""
        if y1 == y2:
            return self.path(f"M {x1} {y1} H {x2}", **kw)
        sx1 = 1 if xm > x1 else -1
        sy = 1 if y2 > y1 else -1
        sx2 = 1 if x2 > xm else -1
        d = (f"M {x1} {y1} H {xm - sx1 * r} Q {xm} {y1} {xm} {y1 + sy * r} "
             f"V {y2 - sy * r} Q {xm} {y2} {xm + sx2 * r} {y2} H {x2}")
        self.path(d, **kw)

    def uturn(self, x1, y1, x2, y2, ym, r=8, **kw):
        """Vertical from (x1,y1) to ym, horizontal to x2, vertical to (x2,y2)."""
        sy1 = 1 if ym > y1 else -1
        sx = 1 if x2 > x1 else -1
        sy2 = 1 if y2 > ym else -1
        d = (f"M {x1} {y1} V {ym - sy1 * r} Q {x1} {ym} {x1 + sx * r} {ym} "
             f"H {x2 - sx * r} Q {x2} {ym} {x2} {ym + sy2 * r} V {y2}")
        self.path(d, **kw)

    def legend(self, y, items, x0=32, step=200):
        self.front.append(f'  <line x1="{x0}" y1="{y - 12}" x2="{self.w - x0}" y2="{y - 12}" stroke="{RULE}" stroke-width="0.8"/>')
        self.text(x0, y + 8, "LEGEND", 8, MUTED, family=MONO, spacing="0.14em")
        x = x0 + 72
        for kind, s in items:
            if kind == "dash":
                self.front.append(f'  <line x1="{x}" y1="{y + 5}" x2="{x + 24}" y2="{y + 5}" stroke="{MUTED}" stroke-width="1.2" stroke-dasharray="5,4"/>')
            elif kind == "line":
                self.front.append(f'  <line x1="{x}" y1="{y + 5}" x2="{x + 24}" y2="{y + 5}" stroke="{MUTED}" stroke-width="1.2"/>')
            else:
                fill, stroke, dash = KIND[kind]
                self.rect(x, y, 24, 12, fill, stroke, rx=2, dash=dash)
            self.text(x + 32, y + 10, s, 9, MUTED, family=MONO)
            x += step

    def save(self, name):
        body = self.head + "\n".join(self.back) + "\n" + "\n".join(self.front) + "\n</svg>\n"
        (OUT / name).write_text(body, encoding="utf-8", newline="\n")


# =========================================================================
# 1. Banner
# =========================================================================
def banner():
    s = Svg("banner", 1280, 320, "AI Agent Playbook",
            "Banner: use AI Agents in daily Business Analyst work. You ask Claude Code, which uses Skills and MCP to reach Jira, Confluence, GitHub, Google Workspace, Microsoft 365, Figma and the browser.",
            bg="#2a2b86")
    s.text(64, 92, "A PLAYBOOK FOR IT BUSINESS ANALYSTS", 12, ACC, 600, MONO, spacing="0.16em")
    s.text(60, 156, "AI Agent Playbook", 56, PAPER, 800)
    s.text(64, 200, "Use AI Agents in your daily BA work, step by step.", 24, "#d9daf3")
    x = 64
    for chip in ["Claude Code", "MCP", "Skills", "No coding needed"]:
        w = int(len(chip) * 8.4 + 32)
        w += w % 4 and 4 - w % 4
        s.rect(x, 232, w, 36, "none", "rgba(252,252,255,0.40)", rx=4)
        s.text(x + w / 2, 255, chip, 14, PAPER, 600, anchor="middle")
        x += w + 12
    # schematic: You -> Claude Code -> MCP zone with tools; Skills below agent
    s.path("M 876 156 H 916", color=ACC, marker="arrow-gold")
    s.path("M 1068 156 H 1084", color=ACC, marker="arrow-gold")
    s.path("M 992 228 V 196", color="#9798de", marker="arrow")
    s.rect(760, 128, 112, 56, "rgba(252,252,255,0.06)", "rgba(252,252,255,0.40)")
    s.text(816, 161, "You", 14, PAPER, 600, anchor="middle")
    s.rect(920, 116, 144, 80, "rgba(252,175,22,0.18)", ACC, sw=1.2)
    s.text(992, 152, "Claude Code", 16, PAPER, 700, anchor="middle")
    s.text(992, 172, "AI Agent", 10, "#fde3a8", family=MONO, anchor="middle")
    s.rect(920, 232, 144, 36, "rgba(252,252,255,0.06)", "rgba(252,252,255,0.30)", dash="4,3")
    s.text(992, 255, "Skills", 13, PAPER, 600, anchor="middle")
    s.rect(1088, 36, 168, 252, "none", "rgba(252,175,22,0.70)", rx=8, dash="4,4")
    s.rect(1100, 28, 44, 16, "#2a2b86", rx=2)
    s.text(1122, 40, "MCP", 10, ACC, 600, MONO, anchor="middle", spacing="0.1em")
    y = 52
    for tool in ["Jira", "Confluence", "GitHub", "Google Workspace", "Microsoft 365", "Figma", "Browser (/chrome)"]:
        s.rect(1104, y, 136, 24, "rgba(252,252,255,0.08)", "rgba(252,252,255,0.22)", rx=4)
        s.text(1116, y + 16, tool, 11, PAPER, 500)
        y += 32
    s.save("banner.svg")


# =========================================================================
# 2. How it works (architecture)
# =========================================================================
def how_it_works():
    s = Svg("how-it-works", 960, 480, "How it works: you, the agent, Skills and MCP",
            "You ask Claude Code in plain English. It loads Skills for know-how, uses MCP connectors to read and update your tools, uses Claude in Chrome for web apps without a connector, and asks you before it changes anything.")
    s.text(32, 32, "HOW IT WORKS", 8, MUTED, 500, MONO, spacing="0.18em")
    # connectors
    s.path("M 152 212 H 232", color=INK, marker="arrow-ink")
    s.label(192, 212, "ASK")
    s.path("M 232 236 H 152", dash="5,4")
    s.label(192, 236, "PREVIEW", above=False)
    s.path("M 320 112 V 176")
    s.label(320, 144, "LOADS", side="right")
    s.elbow(408, 204, 488, 168, 448)
    s.elbow(408, 236, 488, 288, 448)
    s.path("M 616 168 H 696")
    s.label(656, 168, "READ, WRITE")
    s.elbow(616, 288, 712, 336, 664)
    s.label(640, 288, "CLICK", above=True)
    # nodes
    s.node(32, 184, 120, 72, "input", "You", sub="plain English", tag="BA")
    s.node(232, 48, 176, 64, "store", "Skills", sub="SKILL.md recipes", tag="KNOW-HOW")
    s.node(232, 176, 176, 88, "focal", "Claude Code", sub="model + harness", tag="AI AGENT", name_size=16)
    s.node(488, 136, 128, 64, "step", "MCP", sub="connectors", tag="PLUG")
    s.node(488, 256, 128, 64, "optional", "Claude in Chrome", sub="/chrome", tag="BROWSER")
    s.rect(696, 40, 232, 328, PAPER2, RULE, rx=8, layer="bottom")
    s.text(716, 64, "YOUR TOOLS", 8, MUTED, 500, MONO, spacing="0.18em")
    y = 76
    for t, sub in [("Jira", "work items"), ("Confluence", "pages"), ("GitHub", "PRs, issues"),
                   ("Google Workspace", "Gmail, Docs"), ("Microsoft 365", "Outlook, Teams"),
                   ("Figma", "designs")]:
        s.rect(716, y, 192, 28, "#ffffff", "rgba(42,43,134,0.30)", rx=4)
        s.text(728, y + 18, t, 12, INK, 600)
        s.text(896, y + 18, sub, 9, MUTED, family=MONO, anchor="end")
        y += 36
    s.front.append(f'  <line x1="716" y1="300" x2="908" y2="300" stroke="{RULE}" stroke-width="0.8"/>')
    s.text(716, 316, "WITHOUT A CONNECTOR", 8, MUTED, 500, MONO, spacing="0.14em")
    s.rect(716, 324, 192, 28, "#ffffff", "rgba(42,43,134,0.30)", rx=4, dash="4,3")
    s.text(728, 342, "Any web app", 12, INK, 600)
    s.text(896, 342, "UAT, dashboards", 9, MUTED, family=MONO, anchor="end")
    s.text(320, 300, "Asks you before it changes anything.", 14, INK, family=SERIF, anchor="middle", italic=True)
    s.legend(416, [("focal", "AI agent"), ("input", "you"), ("store", "know-how"), ("optional", "browser"), ("dash", "reply to you")], step=168)
    s.save("how-it-works.svg")


# =========================================================================
# 3. Setup journey (process)
# =========================================================================
def setup_journey():
    s = Svg("setup-journey", 984, 200, "Setup journey in four steps",
            "Four steps: install Claude Code, connect your tools with MCP, add Skills, then ask in plain English and approve the result.")
    steps = [("STEP 1", "Install Claude Code", "claude --version", "step", "about 15 min"),
             ("STEP 2", "Connect your tools", "/mcp", "step", "10 to 15 min per tool"),
             ("STEP 3", "Add Skills", "/plugin install", "step", "about 10 min"),
             ("STEP 4", "Ask in plain English", "\"Show me first\"", "focal", "every day")]
    for i, (tag, name, cmd, kind, t) in enumerate(steps):
        x = 32 + i * 240
        if i < 3:
            s.path(f"M {x + 200} 96 H {x + 240}", color=INK, marker="arrow-ink")
        s.node(x, 48, 200, 96, kind, name, sub=cmd, tag=tag, name_size=16)
        s.text(x + 100, 168, t, 9, SOFT if kind != "focal" else MUTED, family=MONO, anchor="middle", spacing="0.06em")
    s.save("setup-journey.svg")


# =========================================================================
# 4. BA lifecycle (stage framework with slots)
# =========================================================================
def ba_lifecycle():
    s = Svg("ba-lifecycle", 1200, 436, "AI Agents across the BA delivery lifecycle",
            "Seven BA phases from discovery to reporting. For each phase: the tools the agent connects to and the skills to start with. Requirements is the focal phase.")
    phases = [
        ("Discovery", ["Confluence, Jira", "Gmail, Outlook", "Teams, Drive"], ["synthesize-research", "search-company-", "  knowledge", "decision-trace", "capture-tasks-", "  from-meeting-notes"]),
        ("Requirements", ["Confluence", "Jira"], ["write-spec", "user-story-writer", "spec-to-backlog"]),
        ("Design", ["Figma"], ["figma-screen-spec"]),
        ("Build follow-up", ["GitHub", "Jira"], ["sprint-planning", "pr-explainer"]),
        ("Testing, UAT", ["Claude in Chrome", "Jira"], ["triage-issue", "Chrome prompts"]),
        ("Release", ["GitHub", "Jira"], ["release-notes-writer", "assess-release"]),
        ("Reporting", ["Jira, Confluence", "Sheets, Excel"], ["stakeholder-update", "generate-status-", "  report", "jira-sprint-", "  dashboard", "catch-up"]),
    ]
    # loop back (dashed) above the phase boxes
    s.uturn(20 + 6 * 168 + 76, 64, 20 + 76, 64, 32, dash="5,4")
    s.label(600, 32, "NEXT ITERATION")
    for i, (name, tools, skills) in enumerate(phases):
        x = 20 + i * 168
        if i < 6:
            s.path(f"M {x + 152} 96 H {x + 168}", color=INK, marker="arrow-ink")
        s.node(x, 64, 152, 64, "focal" if i == 1 else "step", name, tag=f"PHASE {i + 1}")
        s.rect(x, 144, 152, 224, PAPER2, RULE, rx=6)
        s.text(x + 12, 164, "TOOLS", 8, MUTED, 500, MONO, spacing="0.16em")
        y = 184
        for t in tools:
            s.text(x + 12, y, t, 12, INK, 500)
            y += 18
        y = max(y + 8, 248)
        s.front.append(f'  <line x1="{x + 12}" y1="{y - 16}" x2="{x + 140}" y2="{y - 16}" stroke="{RULE}" stroke-width="0.8"/>')
        s.text(x + 12, y, "START WITH", 8, MUTED, 500, MONO, spacing="0.16em")
        y += 18
        for k in skills:
            s.text(x + 12, y, k, 9, INK, family=MONO)
            y += 14
    s.legend(400, [("focal", "core BA phase"), ("step", "phase"), ("dash", "next iteration")], x0=20, step=200)
    s.text(1180, 410, "Skills: Atlassian, product-management and ba-skills plugins", 9, SOFT, family=MONO, anchor="end")
    s.save("ba-lifecycle.svg")


# =========================================================================
# 5. Agent loop (harness)
# =========================================================================
def agent_loop():
    s = Svg("agent-loop", 1000, 420, "The agent loop inside Claude Code",
            "You ask. Claude Code gathers context, takes an action, checks permission before any change, verifies the result, and repeats until done, then answers with a summary.")
    s.text(24, 32, "THE AGENT LOOP", 8, MUTED, 500, MONO, spacing="0.18em")
    s.rect(168, 56, 656, 320, "none", RULE_SOLID, rx=8, layer="bottom")
    s.text(184, 80, "CLAUDE CODE HARNESS: TOOLS, CONTEXT, PERMISSIONS", 8, MUTED, 500, MONO, spacing="0.14em", layer="back")
    s.path("M 136 200 H 200", color=INK, marker="arrow-ink")
    s.path("M 344 200 H 424")
    s.path("M 568 200 H 648")
    s.label(608, 200, "READ ONLY")
    s.path("M 496 240 V 288")
    s.label(496, 264, "CHANGE", side="right")
    s.path("M 568 320 H 712 Q 720 320 720 312 V 240")
    s.label(640, 320, "YOU APPROVE", gold=True)
    s.uturn(720, 160, 272, 160, 112, dash="5,4")
    s.label(496, 112, "NOT DONE YET")
    s.path("M 792 200 H 856", color=INK, marker="arrow-ink")
    s.label(824, 200, "DONE")
    s.node(24, 168, 112, 64, "input", "Your request", tag="YOU")
    s.node(200, 160, 144, 80, "step", "Gather context", sub="files, pages, tickets", tag="STEP 1")
    s.node(424, 160, 144, 80, "step", "Take action", sub="edit, search, MCP", tag="STEP 2")
    s.node(648, 160, 144, 80, "step", "Verify results", sub="check the output", tag="STEP 3")
    s.node(424, 288, 144, 64, "focal", "Permission check", sub="Shift+Tab: modes")
    s.node(856, 168, 120, 64, "store", "Answer", sub="with a summary")
    s.text(24, 404, "Press Esc to stop at any time. Press Esc twice to rewind to a checkpoint.", 9, MUTED, family=MONO)
    s.save("agent-loop.svg")


def talk_to_figma():
    s = Svg("talk-to-figma", 1040, 320, "How Talk to Figma connects Claude Code to Figma",
            "Claude Code talks to the Talk to Figma MCP server, which sends messages through a local relay server on port 3055 to a Figma plugin that reads and changes your open Figma file. Everything except the file runs on your computer.")
    s.rect(24, 40, 784, 184, "rgba(252,175,22,0.05)", ACC_STROKE, rx=8, dash="4,4", layer="bottom")
    s.text(44, 64, "YOUR COMPUTER", 8, INK, 600, MONO, spacing="0.18em", layer="back")
    for x1, x2, lab in [(184, 248, "STDIO"), (384, 448, "WEBSOCKET"), (584, 648, "CHANNEL")]:
        s.path(f"M {x1 + 4} 136 H {x2 - 4}", start=True)
        s.label((x1 + x2) // 2, 136, lab)
    s.path("M 788 136 H 868")
    s.label(828, 136, "PLUGIN API")
    s.node(48, 88, 136, 96, "step", "Claude Code", sub="your terminal", tag="AGENT")
    s.node(248, 88, 136, 96, "step", "TalkToFigma", name2="MCP server", sub="bunx, from npm", tag="MCP")
    s.node(448, 88, 136, 96, "focal", "Relay server", sub="bun socket :3055", tag="KEEP OPEN")
    s.node(648, 88, 136, 96, "step", "Figma plugin", sub="Connect, channel", tag="PLUGIN")
    s.node(872, 88, 144, 96, "external", "Your Figma file", sub="figma.com", tag="FILE")
    s.text(24, 264, "Figma's MCP tool-call limits do not apply: the plugin works on the file you have open.", 14, INK, family=SERIF, italic=True)
    s.legend(292, [("security", "runs on your computer"), ("focal", "must stay running"), ("external", "cloud")], x0=24, step=232)
    s.save("talk-to-figma.svg")


def claude_in_chrome():
    s = Svg("claude-in-chrome", 1040, 304, "How Claude in Chrome works from Claude Code",
            "You ask Claude Code. It sends browser tool requests to the Claude in Chrome extension. Before acting on a new website it asks your permission, then works in new tabs with your existing logins and returns page text, console errors and screenshots.")
    s.path("M 120 96 H 184", color=INK, marker="arrow-ink")
    s.label(152, 96, "ASK")
    s.path("M 328 96 H 416")
    s.label(372, 96, "TOOLS")
    s.path("M 560 96 H 624")
    s.label(592, 96, "NEW SITE")
    s.path("M 768 96 H 832")
    s.label(800, 96, "ALLOWED")
    s.uturn(920, 144, 256, 144, 192, dash="5,4")
    s.label(588, 192, "PAGE TEXT, ERRORS")
    s.node(24, 64, 96, 64, "input", "You", tag="BA")
    s.node(184, 48, 144, 96, "step", "Claude Code", sub="claude --chrome", tag="AGENT")
    s.node(416, 48, 144, 96, "step", "Claude in Chrome", sub="extension 1.0.36+", tag="EXTENSION")
    s.node(624, 48, 144, 96, "focal", "Site permission", sub="you allow per site", tag="CHECK")
    s.node(832, 48, 184, 96, "external", "Your Chrome tabs", sub="your logins, visible", tag="BROWSER")
    s.text(24, 244, "At a login page or CAPTCHA, Claude stops and asks you to do it.", 14, INK, family=SERIF, italic=True)
    s.legend(276, [("focal", "you decide"), ("external", "your browser"), ("dash", "results back")], x0=24, step=200)
    s.save("claude-in-chrome.svg")


def sequence():
    s = Svg("ba-agent-sequence", 960, 612, "Example: from a Confluence spec to Jira stories",
            "Sequence: you ask the agent to turn a Confluence spec into Jira stories. The agent reads the page, writes stories with a skill, shows them to you, creates them in Jira only after you say yes, and returns the links.")
    band = "#fcf2e1"
    lanes = [("You (BA)", 120, "input"), ("AI Agent", 400, "focal"), ("Confluence", 640, "external"), ("Jira", 860, "external")]
    s.rect(32, 340, 896, 100, band, rx=4, layer="bottom")
    s.text(656, 360, "YOU STAY IN CONTROL", 8, INK, 600, MONO, spacing="0.14em", layer="back")
    for name, x, kind in lanes:
        s.back.append(f'  <line x1="{x}" y1="80" x2="{x}" y2="564" stroke="{RULE_SOLID}" stroke-width="1" stroke-dasharray="4,4"/>')
    msgs = [
        (120, 400, "Turn the Checkout spec into Jira stories", False),
        (400, 640, "Read the spec page (MCP)", False),
        (640, 400, "Page content", True),
        (400, 400, "Write stories with the user-story skill", False),
        (400, 120, "Here are 6 stories. Create them in PROJ?", True),
        (120, 400, "Yes", False),
        (400, 860, "Create 6 stories (MCP)", False),
        (860, 400, "PROJ-101 to PROJ-106", True),
        (400, 120, "Done. Here are the links.", True),
    ]
    y = 128
    for a, b, txt, dashed in msgs:
        bg = band if 340 < y < 440 else PAPER
        if a == b:
            s.path(f"M {a} {y - 8} H {a + 40} Q {a + 48} {y - 8} {a + 48} {y} V {y + 8} Q {a + 48} {y + 16} {a + 40} {y + 16} H {a + 4}")
            w = int(len(txt) * 6.6 + 16)
            s.rect(a + 56, y - 8, w, 16, bg, rx=2, layer="back")
            s.text(a + 60, y + 4, txt, 12, INK, layer="back")
            y += 56
            continue
        color = INK if not dashed else MUTED
        s.path(f"M {a} {y} H {b + (-4 if b > a else 4)}", color=color, dash="5,4" if dashed else None,
               marker="arrow-ink" if not dashed else "arrow")
        cx = (a + b) // 2
        w = int(len(txt) * 6.6 + 16)
        s.rect(cx - w // 2, y - 24, w, 16, ACC_TINT if txt == "Yes" else bg, rx=2, layer="back")
        s.text(cx, y - 12, txt, 12, INK, 600 if txt == "Yes" else 400, anchor="middle", layer="back")
        y += 48
    for name, x, kind in lanes:
        s.node(x - 72, 32, 144, 48, kind, name)
    s.text(32, 596, "The agent creates nothing in Jira until you say yes.", 14, INK, family=SERIF, italic=True)
    s.save("ba-agent-sequence.svg")




def option_card(s, x, y, tag, name, sub, focal=False, w=320, h=64):
    s.node(x, y, w, h, "focal" if focal else "step", name, sub=sub, tag=tag)


def decision(slug, w, title, desc, question, qsub, opts, qtag="QUESTION"):
    """opts: list of (answer_label, tag, name, sub, focal). Rows 88px apart."""
    n = len(opts)
    rows = [56 + 88 * i for i in range(n)]          # option top y
    h = rows[-1] + 64 + 48
    s = Svg(slug, w, h, title, desc)
    qh = 64 + 32 * (n - 1)
    qy = (rows[0] + rows[-1] + 64) // 2 - qh // 2
    qy -= qy % 4
    attach = [qy + qh * (k + 1) // (n + 1) for k in range(n)]
    attach = [a - a % 4 for a in attach]
    ox = 432
    for (lab, tag, name, sub, focal), top, ay in zip(opts, rows, attach):
        cy = top + 32
        s.elbow(240, ay, ox, cy, 272, color=INK if focal else MUTED, marker="arrow-ink" if focal else "arrow")
        s.label((272 + ox) // 2 + 4, cy, lab, gold=focal)
    s.node(24, qy, 216, qh, "input", question[0], name2=question[1] if len(question) > 1 else None, sub=qsub, tag=qtag)
    for (lab, tag, name, sub, focal), top in zip(opts, rows):
        option_card(s, ox, top, tag, name, sub, focal, w=w - ox - 24)
    s.text(24, 32, "WHICH OPTION?", 8, MUTED, 500, MONO, spacing="0.18em")
    s.save(f"{slug}.svg")
    return s


def jira_choice():
    decision("choose-jira-confluence", 880, "Which Jira and Confluence setup?",
             "If you use the Claude app, use Option A, the Claude app connector. If you use Claude Code, Option B, the Atlassian plugin with MCP and Skills, is recommended. Option C adds only the MCP server by hand.",
             ["Do you use", "Claude Code?"], "the terminal app",
             [("NO, CLAUDE APP", "OPTION A", "Claude app connector", "MCP, no terminal", False),
              ("YES", "OPTION B RECOMMENDED", "Atlassian plugin", "MCP + Skills in one step", True),
              ("YES, MCP ONLY", "OPTION C", "Manual MCP", "claude mcp add", False)])


def google_choice():
    decision("choose-google-workspace", 880, "Which Google Workspace setup?",
             "Most people use Option A, the Claude connectors for Google in the Claude app and Claude Code. IT teams that want their own Google Cloud project and OAuth app use Option B, Google's official Workspace MCP servers.",
             ["What do", "you need?"], None,
             [("THE EASY WAY", "OPTION A RECOMMENDED", "Claude connectors for Google", "Claude app + Claude Code", True),
              ("OWN OAUTH APP", "OPTION B ADVANCED", "Google Workspace MCP servers", "your Google Cloud project", False)])


def figma_choice():
    s = Svg("choose-figma", 880, 288, "Official Figma MCP or Talk to Figma?",
            "With a Dev or Full seat on a paid Figma plan, start with the official Figma MCP server. Without one, or if you hit the daily limit or need more edit tools, use Talk to Figma, which has no Figma MCP limits.")
    s.text(24, 32, "WHICH OPTION?", 8, MUTED, 500, MONO, spacing="0.18em")
    # question 24..240, y 80..176 ; options at x 432
    s.elbow(240, 112, 432, 88, 272)
    s.label(352, 88, "YES")
    s.elbow(240, 144, 432, 216, 272, color=INK, marker="arrow-ink")
    s.label(352, 216, "NO OR NOT SURE", gold=True)
    s.path("M 760 120 V 184")
    s.label(760, 152, "HIT THE LIMIT", side="right")
    s.node(24, 80, 216, 96, "input", "Dev or Full seat", name2="on a paid plan?", sub="ask your Figma admin", tag="QUESTION")
    s.node(432, 56, 424, 64, "step", "Official Figma MCP", sub="200 to 600 calls a day", tag="BY FIGMA")
    s.node(432, 184, 424, 64, "focal", "Talk to Figma", sub="no Figma MCP limits", tag="COMMUNITY")
    s.save("choose-figma.svg")


def github_steps():
    s = Svg("choose-github", 1000, 248, "GitHub setup: token first, then choose an option",
            "Step 1, create a GitHub token. Step 2, save it as an environment variable. Then choose Option A, the official GitHub plugin, which is recommended, or Option B, a manual .mcp.json file to share with a team.")
    s.text(24, 32, "SETUP PATH", 8, MUTED, 500, MONO, spacing="0.18em")
    s.path("M 224 120 H 272", color=INK, marker="arrow-ink")
    s.elbow(472, 108, 576, 88, 512, color=INK, marker="arrow-ink")
    s.elbow(472, 132, 576, 184, 512)
    s.node(24, 80, 200, 80, "step", "Create a token", sub="fine-grained token", tag="STEP 1")
    s.node(272, 80, 200, 80, "step", "Save it safely", sub="environment variable", tag="STEP 2")
    s.node(576, 56, 400, 64, "focal", "Official GitHub plugin", sub="one command", tag="OPTION A RECOMMENDED")
    s.node(576, 152, 400, 64, "step", "Manual .mcp.json file", sub="share the setup with a team", tag="OPTION B")
    s.save("choose-github.svg")


def pm_plugin():
    s = Svg("pm-plugin", 1000, 380, "Inside the product-management plugin",
            "The product-management plugin from Anthropic adds eight skills, such as write-spec and stakeholder-update, and sixteen MCP connectors grouped by category. You ask Claude Code, the skills do the work, and the connectors read and update only the tools you choose to sign in to.")
    s.text(24, 32, "INSIDE THE PLUGIN", 8, MUTED, 500, MONO, spacing="0.18em")
    s.rect(184, 56, 480, 300, PAPER2, RULE, rx=8, layer="bottom")
    s.text(204, 80, "PRODUCT-MANAGEMENT@KNOWLEDGE-WORK-PLUGINS", 8, INK, 600, MONO, spacing="0.12em", layer="back")
    s.path("M 136 196 H 184", color=INK, marker="arrow-ink")
    s.label(160, 196, "ASK")
    s.path("M 664 196 H 712")
    s.label(688, 196, "MCP")
    s.node(24, 164, 112, 64, "input", "You", sub="plain English", tag="BA")
    s.text(204, 104, "SKILLS: KNOW-HOW", 8, MUTED, 500, MONO, spacing="0.14em")
    skills = ["write-spec", "synthesize-research", "stakeholder-update", "sprint-planning",
              "roadmap-update", "competitive-brief", "metrics-review", "product-brainstorming"]
    y = 116
    for i, k in enumerate(skills):
        focal = i == 0
        s.rect(204, y, 208, 22, ACC_TINT if focal else "#ffffff", ACC_STROKE if focal else "rgba(42,43,134,0.30)", rx=4)
        s.text(216, y + 15, k, 11, INK, 500 if focal else 400, family=MONO)
        y += 26
    s.text(436, 104, "CONNECTORS: MCP", 8, MUTED, 500, MONO, spacing="0.14em")
    cats = [("Project tracker", "Jira, Linear, Asana"), ("Knowledge base", "Confluence, Notion"),
            ("Design", "Figma"), ("Chat", "Slack"), ("Product analytics", "Amplitude, Pendo"),
            ("User feedback", "Intercom"), ("Meeting notes", "Fireflies"), ("Email, calendar", "add your own")]
    y = 116
    for name, sub in cats:
        s.rect(436, y, 208, 22, "#ffffff", "rgba(42,43,134,0.30)", rx=4)
        s.text(448, y + 15, name, 11, INK, 600)
        s.text(636, y + 15, sub, 8, MUTED, family=MONO, anchor="end")
        y += 26
    s.text(204, 340, "Also: the /brainstorm command", 9, MUTED, family=MONO, layer="back")
    s.node(712, 148, 264, 96, "external", "Your tools", sub="sign in only to what you use", tag="TOOLS")
    s.text(712, 284, "No tool connected? Paste your notes.", 14, INK, family=SERIF, italic=True)
    s.text(712, 304, "The skills still work.", 14, INK, family=SERIF, italic=True)
    s.save("pm-plugin.svg")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for fn in (banner, how_it_works, setup_journey, ba_lifecycle, agent_loop, talk_to_figma,
               claude_in_chrome, sequence, figma_choice, github_steps, jira_choice, google_choice, pm_plugin):
        fn()
    print("written:", ", ".join(sorted(p.name for p in OUT.glob("*.svg"))))


if __name__ == "__main__":
    main()

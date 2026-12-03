#!/usr/bin/env python3
"""Generate the profile SVGs (paper-style header and research metro map).

Writes light and dark variants to profile/assets/. Pure stdlib; rerun after
editing STATIONS / LINES:

    python3 tools/build_svgs.py
"""

from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "profile" / "assets"

THEMES = {
    "light": {"text": "#1f2328", "muted": "#59636e", "rule": "#d1d9e0", "fill": "#ffffff", "rail": "#1f2328"},
    "dark": {"text": "#e6edf3", "muted": "#9198a1", "rule": "#3d444d", "fill": "#0d1117", "rail": "#e6edf3"},
}

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
SERIF = "Charter, 'Bitstream Charter', 'Sitka Text', Cambria, Georgia, 'Times New Roman', serif"

# ---------------------------------------------------------------- metro map

W, H = 1320, 660
ROW_A, ROW_B, ROW_C, ROW_D, ROW_DATA = 130, 250, 370, 490, 600

# id: (x, y, label, label position, available online in the AMiner web app)
STATIONS = {
    "aminer-daily-paper": (130, ROW_A, "Daily Paper", "above", False),
    "aminer-deep-search": (260, ROW_A, "Deep Search", "above", False),
    "scientific-taxonomy": (640, ROW_A, "Taxonomy", "above", False),
    "deep-research": (900, ROW_A, "Deep Research", "above", False),
    "aminer-contribution-dossier": (1060, ROW_A, "Contribution Dossier", "above", False),
    "aminer-patent-tech-intelligence": (1220, ROW_A, "Patent Intelligence", "above", True),
    "aminer-topic-selection": (130, ROW_B, "Topic Selection", "below", True),
    "aminer-paper-deep-reading": (400, ROW_B, "Deep Reading", "below", True),
    "aminer-experiment-to-paper": (620, ROW_B, "Experiment to Paper", "below", True),
    "aminer-paper-writing": (840, ROW_B, "Paper Writing", "below", True),
    "aminer-pdf-ocr": (220, ROW_C, "PDF to Markdown", "below", False),
    "aminer-exp-extraction": (420, ROW_C, "Experiment Extraction", "below", False),
    "sota-finder": (620, ROW_C, "SOTA Finder", "below", False),
    "baseline-finder": (790, ROW_C, "Baseline Finder", "below", False),
    "related-work-audit": (960, ROW_C, "Related-Work Audit", "below", False),
    "aminer-advisor-selection": (130, ROW_D, "Advisor Selection", "below", True),
    "aminer-thesis-writing": (310, ROW_D, "Thesis Writing", "below", True),
    "aminer-grant-application": (490, ROW_D, "Grant Application", "below", True),
    "pdf-citation-verifier": (660, ROW_D, "Citation Verifier", "below", False),
    "structured-reference-audit": (880, ROW_D, "Reference Audit", "below", False),
    "citation-faithfulness": (1100, ROW_D, "Citation Faithfulness", "below", False),
    "paper-source-trace": (1240, ROW_D, "Source Trace", "below", False),
    "aminer-free-academic": (420, ROW_DATA, "Free Academic", "above", False),
    "aminer-academic-search": (900, ROW_DATA, "Academic Search", "above", False),
}

# name, colour, path points (station ids or (x, y) waypoints). Segments are
# horizontal, vertical or 45 degrees so the map reads like a transit diagram.
LINES = [
    ("Survey", "#0ea5a4", ["aminer-daily-paper", "aminer-deep-search", (280, ROW_A),
                           "aminer-paper-deep-reading", (520, ROW_A), "scientific-taxonomy", "deep-research"]),
    ("Paper", "#1f6feb", ["aminer-topic-selection", "aminer-paper-deep-reading", "aminer-experiment-to-paper",
                          "aminer-paper-writing", (1100, ROW_B), "citation-faithfulness"]),
    ("Intelligence", "#22a06b", ["deep-research", "aminer-contribution-dossier", "aminer-patent-tech-intelligence"]),
    ("Evidence", "#e8890c", ["aminer-pdf-ocr", "aminer-exp-extraction", "sota-finder", "baseline-finder",
                             "related-work-audit"]),
    ("Integrity", "#e5484d", ["pdf-citation-verifier", "structured-reference-audit", "citation-faithfulness",
                              "paper-source-trace"]),
    ("Thesis & Grant", "#8e4ec6", ["aminer-advisor-selection", "aminer-thesis-writing",
                                   "aminer-grant-application"]),
]


def _points(path):
    return [STATIONS[p][:2] if isinstance(p, str) else p for p in path]


def _rounded(points, radius=26):
    """SVG path through points with rounded corners at direction changes."""
    d = [f"M{points[0][0]},{points[0][1]}"]
    for i in range(1, len(points) - 1):
        (x0, y0), (x1, y1), (x2, y2) = points[i - 1], points[i], points[i + 1]
        v1, v2 = (x1 - x0, y1 - y0), (x2 - x1, y2 - y1)
        if v1[0] * v2[1] == v1[1] * v2[0]:  # collinear: no corner
            d.append(f"L{x1},{y1}")
            continue
        l1, l2 = (v1[0] ** 2 + v1[1] ** 2) ** 0.5, (v2[0] ** 2 + v2[1] ** 2) ** 0.5
        r = min(radius, l1 / 2, l2 / 2)
        a = (x1 - v1[0] / l1 * r, y1 - v1[1] / l1 * r)
        b = (x1 + v2[0] / l2 * r, y1 + v2[1] / l2 * r)
        d.append(f"L{a[0]:.1f},{a[1]:.1f} Q{x1},{y1} {b[0]:.1f},{b[1]:.1f}")
    d.append(f"L{points[-1][0]},{points[-1][1]}")
    return " ".join(d)


def _text(x, y, s, size, fill, weight=400, anchor="middle", family=SANS, extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}"{extra}>{escape(s)}</text>')


def metro(theme):
    t = THEMES[theme]
    usage = {}
    for _, _, path in LINES:
        for p in path:
            if isinstance(p, str):
                usage[p] = usage.get(p, 0) + 1

    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
           f'role="img" aria-label="AMiner research metro map: 24 skills arranged as transit lines">']

    # legend
    out.append(_text(40, 44, "THE RESEARCH METRO", 15, t["text"], 700, "start", extra=' letter-spacing="2"'))
    x = 270
    for name, colour, _ in LINES:
        out.append(f'<rect x="{x}" y="34" width="26" height="8" rx="4" fill="{colour}"/>')
        out.append(_text(x + 34, 43, name, 13, t["muted"], 500, "start"))
        x += 50 + len(name) * 6.7
    out.append(f'<circle cx="{x + 8}" cy="38" r="6" fill="{t["fill"]}" stroke="{t["text"]}" stroke-width="2.5"/>')
    out.append(f'<circle cx="{x + 8}" cy="38" r="2.6" fill="{t["text"]}"/>')
    out.append(_text(x + 20, 43, "online in AMiner", 13, t["muted"], 500, "start"))

    # data line: a double rail every other line ultimately runs on
    out.append(f'<line x1="70" y1="{ROW_DATA}" x2="1270" y2="{ROW_DATA}" stroke="{t["rail"]}" '
               f'stroke-width="12" stroke-linecap="round"/>')
    out.append(f'<line x1="70" y1="{ROW_DATA}" x2="1270" y2="{ROW_DATA}" stroke="{t["fill"]}" '
               f'stroke-width="4" stroke-linecap="round" stroke-dasharray="14 10"/>')
    out.append(_text(660, ROW_DATA + 38, "AMiner DATA LINE  ·  papers · scholars · institutions · venues · patents  "
                     "·  every line above runs on it", 13, t["muted"], 500))

    # transit lines
    for name, colour, path in LINES:
        d = _rounded(_points(path))
        out.append(f'<path id="line-{name.split()[0].lower()}" d="{d}" fill="none" stroke="{colour}" '
                   f'stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>')

    # trains: small capsules running along two lines
    for line_id, colour, dur in (("line-paper", "#1f6feb", "11s"), ("line-survey", "#0ea5a4", "9s")):
        out.append(f'<rect x="-11" y="-5" width="22" height="10" rx="5" fill="{t["fill"]}" stroke="{colour}" '
                   f'stroke-width="2.5"><animateMotion dur="{dur}" repeatCount="indefinite" rotate="auto">'
                   f'<mpath href="#{line_id}"/></animateMotion></rect>')

    # stations and labels
    for sid, (x, y, label, pos, online) in STATIONS.items():
        interchange = usage.get(sid, 0) > 1 or y == ROW_DATA
        r, sw = (10, 3.5) if interchange else (7.5, 3)
        stroke = t["text"] if interchange else next(c for _, c, p in LINES if sid in p)
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{t["fill"]}" stroke="{stroke}" stroke-width="{sw}"/>')
        if online:
            out.append(f'<circle cx="{x}" cy="{y}" r="3.4" fill="{t["text"]}"/>')
        ly = y - 20 if pos == "above" else y + 30
        weight = 650 if interchange else 500
        out.append(_text(x, ly, label, 13.5, t["text"], weight))

    out.append("</svg>")
    return "\n".join(out)


# ---------------------------------------------------------------- header

def header(theme):
    t = THEMES[theme]
    w, h = 1320, 330
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
           f'aria-label="AMiner Research Skills: Real Academic Data for AI Agents. AMiner Team, Z.ai.">']
    out.append(_text(40, 34, "OPEN RESEARCH SKILLS  ·  MIT LICENSE", 12.5, t["muted"], 600, "start",
                     extra=' letter-spacing="1.6"'))
    out.append(_text(w - 40, 34, "github.com/AMinerOrg", 12.5, t["muted"], 600, "end", extra=' letter-spacing="1.6"'))
    out.append(f'<line x1="40" y1="50" x2="{w - 40}" y2="50" stroke="{t["rule"]}" stroke-width="1.5"/>')

    # title, typeset like a paper
    out.append(_text(w // 2, 128, "AMiner Research Skills:", 52, t["text"], 600, family=SERIF))
    out.append(_text(w // 2, 188, "Real Academic Data for AI Agents", 52, t["text"], 600, family=SERIF))
    out.append(f'<text x="{w // 2}" y="238" font-family="{SERIF}" font-size="22" fill="{t["text"]}" '
               f'text-anchor="middle">AMiner Team<tspan dy="-9" font-size="14">1</tspan></text>')
    out.append(f'<text x="{w // 2}" y="268" font-family="{SERIF}" font-size="17" font-style="italic" '
               f'fill="{t["muted"]}" text-anchor="middle"><tspan dy="-7" font-size="12">1</tspan>'
               f'<tspan dy="7">Z.ai / AMiner  ·  www.aminer.cn</tspan></text>')

    # blinking caret after the keywords line: the "paper" is still being written
    kw = "Keywords: AI agents · academic knowledge graph · research workflows · verifiable citations"
    out.append(f'<text x="{w // 2}" y="312" font-family="{SERIF}" font-size="14.5" font-style="italic" '
               f'fill="{t["muted"]}" text-anchor="middle">{escape(kw)}<tspan dx="3" font-style="normal">▍'
               f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="1.1s" '
               f'repeatCount="indefinite"/></tspan></text>')
    out.append("</svg>")
    return "\n".join(out)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for theme in THEMES:
        (OUT / f"metro-{theme}.svg").write_text(metro(theme) + "\n", encoding="utf-8")
        (OUT / f"header-{theme}.svg").write_text(header(theme) + "\n", encoding="utf-8")
    print(f"wrote {len(THEMES) * 2} SVGs to {OUT}")


if __name__ == "__main__":
    main()

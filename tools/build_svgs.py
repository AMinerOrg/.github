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

W, H = 1320, 790
ROW_A, ROW_B, ROW_C, ROW_D, ROW_DATA = 190, 320, 450, 580, 700
LABEL = 20  # px in the 1320-wide canvas; GitHub shows it at ~0.64x

# id: (x, y, label, label position, available online in the AMiner web app)
STATIONS = {
    "aminer-daily-paper": (110, ROW_A, "Daily Paper", "above", False),
    "aminer-deep-search": (260, ROW_A, "Deep Search", "above", False),
    "scientific-taxonomy": (640, ROW_A, "Taxonomy", "above", False),
    "deep-research": (880, ROW_A, "Deep Research", "above", False),
    "aminer-contribution-dossier": (1050, ROW_A, "Contribution Dossier", "below", False),
    "aminer-patent-tech-intelligence": (1210, ROW_A, "Patent Intelligence", "above-left", True),
    "aminer-topic-selection": (130, ROW_B, "Topic Selection", "below", True),
    "aminer-paper-deep-reading": (400, ROW_B, "Deep Reading", "below", True),
    "aminer-experiment-to-paper": (620, ROW_B, "Experiment to Paper", "below", True),
    "aminer-paper-writing": (840, ROW_B, "Paper Writing", "below", True),
    "aminer-pdf-ocr": (200, ROW_C, "PDF to Markdown", "below", False),
    "aminer-exp-extraction": (430, ROW_C, "Experiment Extraction", "above", False),
    "sota-finder": (630, ROW_C, "SOTA Finder", "below", False),
    "baseline-finder": (800, ROW_C, "Baseline Finder", "above", False),
    "related-work-audit": (960, ROW_C, "Related-Work Audit", "below", False),
    "aminer-advisor-selection": (130, ROW_D, "Advisor Selection", "below", True),
    "aminer-thesis-writing": (320, ROW_D, "Thesis Writing", "above", True),
    "aminer-grant-application": (500, ROW_D, "Grant Application", "below", True),
    "pdf-citation-verifier": (680, ROW_D, "Citation Verifier", "above", False),
    "structured-reference-audit": (880, ROW_D, "Reference Audit", "below", False),
    "citation-faithfulness": (1100, ROW_D, "Citation Faithfulness", "below", False),
    "paper-source-trace": (1240, ROW_D, "Source Trace", "above", False),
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


def _label_pos(x, y, pos):
    """Anchor point for a station label: above / below, optionally pushed left or right."""
    dy = -26 if pos.startswith("above") else 42
    if pos.endswith("-left"):
        return x + 12, y + dy, "end"
    if pos.endswith("-right"):
        return x - 12, y + dy, "start"
    return x, y + dy, "middle"


def _label_boxes():
    """Rough label bounding boxes, used to fail the build on overlapping labels."""
    boxes = []
    for sid, (x, y, label, pos, _) in STATIONS.items():
        lx, ly, anchor = _label_pos(x, y, pos)
        w = len(label) * LABEL * 0.56
        x0 = {"middle": lx - w / 2, "end": lx - w, "start": lx}[anchor]
        boxes.append((sid, x0, ly - LABEL, x0 + w, ly + 4))
    return boxes


def check_labels():
    problems = []
    boxes = _label_boxes()
    for i, (a, ax0, ay0, ax1, ay1) in enumerate(boxes):
        if ax0 < 8 or ax1 > W - 8:
            problems.append(f"{a} runs off the canvas")
        for b, bx0, by0, bx1, by1 in boxes[i + 1:]:
            if ax0 < bx1 + 10 and bx0 < ax1 + 10 and ay0 < by1 and by0 < ay1:
                problems.append(f"{a} overlaps {b}")
    return problems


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
    out.append(_text(40, 50, "THE RESEARCH METRO", 22, t["text"], 700, "start", extra=' letter-spacing="3"'))
    x = 40
    for name, colour, _ in LINES:
        out.append(f'<rect x="{x}" y="86" width="34" height="11" rx="5.5" fill="{colour}"/>')
        out.append(_text(x + 44, 97, name, 18, t["muted"], 500, "start"))
        x += 70 + len(name) * 9.4
    out.append(f'<circle cx="{x + 10}" cy="91.5" r="8.5" fill="{t["fill"]}" stroke="{t["text"]}" stroke-width="3"/>')
    out.append(f'<circle cx="{x + 10}" cy="91.5" r="3.8" fill="{t["text"]}"/>')
    out.append(_text(x + 27, 97, "online in AMiner", 18, t["muted"], 500, "start"))

    # data line: a double rail every other line ultimately runs on
    out.append(f'<line x1="70" y1="{ROW_DATA}" x2="1270" y2="{ROW_DATA}" stroke="{t["rail"]}" '
               f'stroke-width="14" stroke-linecap="round"/>')
    out.append(f'<line x1="70" y1="{ROW_DATA}" x2="1270" y2="{ROW_DATA}" stroke="{t["fill"]}" '
               f'stroke-width="5" stroke-linecap="round" stroke-dasharray="16 11"/>')
    out.append(_text(660, ROW_DATA + 52, "AMiner DATA LINE  ·  papers · scholars · institutions · venues · patents",
                     18, t["muted"], 500, extra=' letter-spacing="0.5"'))

    # transit lines
    for name, colour, path in LINES:
        d = _rounded(_points(path))
        out.append(f'<path id="line-{name.split()[0].lower()}" d="{d}" fill="none" stroke="{colour}" '
                   f'stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>')

    # trains: small capsules running along two lines
    for line_id, colour, dur in (("line-paper", "#1f6feb", "11s"), ("line-survey", "#0ea5a4", "9s")):
        out.append(f'<rect x="-14" y="-6.5" width="28" height="13" rx="6.5" fill="{t["fill"]}" stroke="{colour}" '
                   f'stroke-width="2.5"><animateMotion dur="{dur}" repeatCount="indefinite" rotate="auto">'
                   f'<mpath href="#{line_id}"/></animateMotion></rect>')

    # stations and labels
    for sid, (x, y, label, pos, online) in STATIONS.items():
        interchange = usage.get(sid, 0) > 1 or y == ROW_DATA
        r, sw = (13, 4) if interchange else (9.5, 3.5)
        stroke = t["text"] if interchange else next(c for _, c, p in LINES if sid in p)
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{t["fill"]}" stroke="{stroke}" stroke-width="{sw}"/>')
        if online:
            out.append(f'<circle cx="{x}" cy="{y}" r="4.2" fill="{t["text"]}"/>')
        lx, ly, anchor = _label_pos(x, y, pos)
        weight = 650 if interchange else 500
        out.append(_text(lx, ly, label, LABEL, t["text"], weight, anchor))

    out.append("</svg>")
    return "\n".join(out)


# ---------------------------------------------------------------- header

STATS = [("330M+", "PAPERS"), ("68M+", "SCHOLARS"), ("180M+", "PATENTS"), ("2006", "FOUNDED")]


def header(theme):
    t = THEMES[theme]
    w, h = 1320, 340
    label = "Powering AI for Scientific Discovery. AMiner, Tsinghua KEG × Z.ai. " + ", ".join(
        f"{n} {l.lower()}" for n, l in STATS)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
           f'aria-label="{escape(label)}">']
    out.append(_text(w // 2, 92, "Powering AI for Scientific Discovery", 64, t["text"], 600, family=SERIF))
    out.append(f'<text x="{w // 2}" y="148" font-family="{SERIF}" font-size="31" fill="{t["muted"]}" '
               f'text-anchor="middle"><tspan font-weight="700" fill="{t["text"]}">AMiner</tspan>'
               f'<tspan font-style="italic">  ·  Tsinghua KEG × Z.ai</tspan></text>')

    # stat row: big serif numerals, small-caps labels, hairline dividers
    out.append(f'<line x1="150" y1="196" x2="{w - 150}" y2="196" stroke="{t["rule"]}" stroke-width="1.5"/>')
    col = 265
    x0 = w // 2 - col * (len(STATS) - 1) / 2
    for i, (num, lab) in enumerate(STATS):
        cx = x0 + i * col
        out.append(_text(cx, 268, num, 50, t["text"], 600, family=SERIF))
        out.append(_text(cx, 306, lab, 16, t["muted"], 600, extra=' letter-spacing="3"'))
        if i:
            out.append(f'<line x1="{cx - col / 2}" y1="228" x2="{cx - col / 2}" y2="306" stroke="{t["rule"]}" '
                       f'stroke-width="1.5"/>')
    out.append("</svg>")
    return "\n".join(out)


def main():
    problems = check_labels()
    if problems:
        raise SystemExit("label layout problems:\n  " + "\n  ".join(problems))
    OUT.mkdir(parents=True, exist_ok=True)
    for theme in THEMES:
        (OUT / f"metro-{theme}.svg").write_text(metro(theme) + "\n", encoding="utf-8")
        (OUT / f"header-{theme}.svg").write_text(header(theme) + "\n", encoding="utf-8")
    print(f"wrote {len(THEMES) * 2} SVGs to {OUT}")


if __name__ == "__main__":
    main()

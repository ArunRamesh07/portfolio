#!/usr/bin/env python3
"""Generates the placeholder project illustrations in assets/images/projects/.

They are original, brand-neutral diagrams. To use your own pictures instead, just
save a JPG/PNG/WebP in that folder and change the <img src> of the project in index.html
(see README.md, section "Replacing project images").

Run:  python3 tools/make_project_svgs.py
"""
import os

OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "images", "projects")
os.makedirs(OUT, exist_ok=True)

NAVY, BLUE, CYAN, GREY, WHITE = "#0B1D2C", "#176B87", "#58C4D5", "#9FB3C2", "#FFFFFF"
FONT = "font-family=\"Segoe UI, Roboto, Helvetica, Arial, sans-serif\""


def frame(title, body, subtitle=""):
    """Common 800x450 canvas: navy background, faint blueprint grid, title block."""
    grid = "".join(
        f'<path d="M{x} 0V450" /><path d="M0 {x * 450 // 800}H800" />' for x in range(0, 801, 40)
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 450" role="img" aria-label="{title}">
<title>{title}</title>
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0B1D2C"/><stop offset="1" stop-color="#12364A"/></linearGradient></defs>
<rect width="800" height="450" fill="url(#bg)"/>
<g stroke="{CYAN}" stroke-opacity=".08" stroke-width="1">{grid}</g>
<text x="40" y="58" {FONT} font-size="15" font-weight="700" letter-spacing="2" fill="{CYAN}">{title.upper()}</text>
<text x="40" y="82" {FONT} font-size="14" fill="{GREY}">{subtitle}</text>
{body}
</svg>
'''


def before_after(name, title, subtitle, pairs, big, small):
    """pairs: list of (label, before_text, after_text, after_share 0..1)."""
    body, y = [], 130
    for label, b, a, share in pairs:
        aw = max(14, round(440 * share))
        body.append(
            f'<text x="40" y="{y}" {FONT} font-size="14" font-weight="600" fill="{WHITE}">{label}</text>'
            f'<rect x="40" y="{y + 12}" width="440" height="26" rx="4" fill="{GREY}" fill-opacity=".45"/>'
            f'<text x="492" y="{y + 31}" {FONT} font-size="15" fill="{GREY}">{b}</text>'
            f'<rect x="40" y="{y + 46}" width="{aw}" height="26" rx="4" fill="{CYAN}"/>'
            f'<text x="{40 + aw + 12}" y="{y + 65}" {FONT} font-size="15" font-weight="700" fill="{WHITE}">{a}</text>'
        )
        y += 112
    body.append(
        f'<text x="760" y="380" text-anchor="end" {FONT} font-size="76" font-weight="800" fill="{CYAN}">{big}</text>'
        f'<text x="760" y="408" text-anchor="end" {FONT} font-size="15" fill="{GREY}">{small}</text>'
    )
    write(name, frame(title, "".join(body), subtitle))


def flow(name, title, subtitle, steps, note=""):
    n = len(steps)
    gap, w = 14, (720 - 14 * (n - 1)) / n
    body = []
    for i, s in enumerate(steps):
        x = 40 + i * (w + gap)
        lines = s.split("|")
        body.append(f'<rect x="{x:.1f}" y="170" width="{w:.1f}" height="110" rx="8" fill="{BLUE}" fill-opacity=".35" stroke="{CYAN}" stroke-opacity=".7"/>')
        body.append(f'<text x="{x + 12:.1f}" y="196" {FONT} font-size="13" font-weight="700" fill="{CYAN}">{i + 1:02d}</text>')
        for j, ln in enumerate(lines):
            body.append(f'<text x="{x + w / 2:.1f}" y="{232 + j * 20}" text-anchor="middle" {FONT} font-size="14" font-weight="600" fill="{WHITE}">{ln}</text>')
        if i < n - 1:
            ax = x + w + 2
            body.append(f'<path d="M{ax:.1f} 225h{gap - 6}m-5 -5l5 5l-5 5" stroke="{CYAN}" stroke-width="2" fill="none"/>')
    if note:
        body.append(f'<text x="40" y="360" {FONT} font-size="15" fill="{GREY}">{note}</text>')
    write(name, frame(title, "".join(body), subtitle))


def tolerancing(name):
    body = f'''
<g transform="translate(60,130)">
  <rect x="0" y="40" width="330" height="190" rx="6" fill="{BLUE}" fill-opacity=".30" stroke="{CYAN}" stroke-width="2"/>
  <circle cx="90" cy="135" r="26" fill="{NAVY}" stroke="{WHITE}" stroke-width="2"/>
  <circle cx="240" cy="135" r="26" fill="{NAVY}" stroke="{WHITE}" stroke-width="2"/>
  <path d="M60 135h60M90 105v60M210 135h60M240 105v60" stroke="{CYAN}" stroke-dasharray="6 4"/>
  <path d="M-4 130l-14 -9v18z" fill="{CYAN}"/><text x="-30" y="180" {FONT} font-size="16" font-weight="700" fill="{CYAN}">A</text>
  <path d="M165 238l-9 14h18z" fill="{CYAN}"/><text x="158" y="272" {FONT} font-size="16" font-weight="700" fill="{CYAN}">B</text>
  <text x="165" y="22" text-anchor="middle" {FONT} font-size="13" fill="{GREY}">Illustrative plate with two bored holes</text>
</g>
<g transform="translate(440,190)">
  <text x="0" y="-16" {FONT} font-size="13" fill="{GREY}">Feature control frame (example format)</text>
  <rect x="0" y="0" width="300" height="46" fill="{NAVY}" stroke="{WHITE}" stroke-width="2"/>
  <path d="M46 0v46M170 0v46M222 0v46" stroke="{WHITE}" stroke-width="2"/>
  <circle cx="23" cy="23" r="11" fill="none" stroke="{CYAN}" stroke-width="2"/><path d="M23 6v34M6 23h34" stroke="{CYAN}" stroke-width="2"/>
  <text x="108" y="30" text-anchor="middle" {FONT} font-size="18" font-weight="700" fill="{WHITE}">⌀ 0.1 M</text>
  <text x="196" y="30" text-anchor="middle" {FONT} font-size="18" font-weight="700" fill="{WHITE}">A</text>
  <text x="261" y="30" text-anchor="middle" {FONT} font-size="18" font-weight="700" fill="{WHITE}">B</text>
  <text x="0" y="86" {FONT} font-size="14" fill="{WHITE}">ASME Y14.5 position tolerance</text>
  <text x="0" y="110" {FONT} font-size="14" fill="{GREY}">Datums chosen so the tool can be built,</text>
  <text x="0" y="130" {FONT} font-size="14" fill="{GREY}">measured and used on the shop floor.</text>
</g>'''
    write(name, frame("Tolerancing on tools and fixtures", body, "ASME Y14.5 applied to press tools, jigs and fixtures"))


def write(name, svg):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(svg)
    print("wrote", name)


before_after("guide-rail-automation.svg", "Guide rail strength calculation", "Time per activity and per job, before and after automation",
             [("Manual input, per activity", "about 30 min", "about 1 min", 1 / 30), ("One job, end to end", "8 h", "2 h", 0.25)], "−97%", "input time per activity")
before_after("ansys-bolt-scripting.svg", "Worst bolt reaction in ANSYS", "Time per probe, by hand versus scripted",
             [("Per probe", "about 15 min", "about 2 min", 2 / 15)], "−87%", "time per probe")
before_after("green-belt-support.svg", "Bracket strength: Green Belt support", "Engineering effort per project",
             [("Effort per project", "50 h", "3 h", 3 / 50)], "50 → 3 h", "about €1,000 → €120")
before_after("lean-template.svg", "Lean calculation template", "Analysis time per project",
             [("Analysis time", "18 h", "8 h", 8 / 18)], "−56%", "analysis time")
flow("structural-verification.svg", "Structural verification workflow", "From requirement to a released, checked component",
     ["Requirement|and loads", "Creo model|and drawings", "ANSYS FEM|static, modal,|buckling", "Hand check|to EN 1993", "Design review|DFM, DFA", "Release|in PDM"],
     "FEM results are interpreted and verified by hand before a design change is recommended.")
flow("corrective-action-tool.svg", "Corrective action knowledge tool", "Learning from past mistakes, by component",
     ["Result differs|from expectation", "Root cause|5 Whys", "Corrective|action agreed", "Recorded and|searchable", "Newcomers look|it up first"],
     "Built in Power Apps so earlier corrective actions are not repeated.")
tolerancing("tooling-tolerancing.svg")

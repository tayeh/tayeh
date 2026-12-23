#!/usr/bin/env python3
"""Draws my career as a git graph: career-dark.svg and career-light.svg.

Edit JOBS, run `python3 career.py`, commit. No dependencies.
"""
from html import escape
from pathlib import Path

# Newest first: company, role, years, lane (0 = main, 1 = side branch)
JOBS = [
    ("Numero eSIM", "Lead DevOps Engineer", "2025 - now", 0),
    ("Startappz", "Senior DevOps Engineer", "2022 - 2024", 0),
    ("Nokia", "DevOps and R&D Engineer", "2021 - 2022", 0),
    ("United Nations (UNICC)", "AWS Cloud Administrator", "2021", 0),
    ("Dreams.sa", "Senior DevOps Engineer, part-time", "2019 - 2025", 1),
    ("Orange Palestine", "Lead Linux Systems Engineer", "2017 - 2019", 0),
]

THEMES = {
    "dark": dict(text="#e6edf3", muted="#9aa5b5", main="#74d99f", side="#9db4e8", bg="#0d1117"),
    "light": dict(text="#1f2328", muted="#5c6672", main="#0f7a45", side="#1f4e9c", bg="#ffffff"),
}

WIDTH, ROW, TOP = 640, 58, 30
LANES = (16, 46)
TEXT_X = 78


def draw(c):
    y = [TOP + i * ROW for i in range(len(JOBS))]
    main_x, side_x = LANES
    side = next(i for i, job in enumerate(JOBS) if job[3] == 1)
    height = y[-1] + 34
    bend = ROW / 2
    # The side branch leaves main at the job below it and merges at the top.
    branch = (
        f"M{main_x} {y[side + 1]} C{main_x} {y[side + 1] - bend} {side_x} {y[side] + bend} {side_x} {y[side]}"
        f" V{y[1]} C{side_x} {y[1] - bend} {main_x} {y[0] + bend} {main_x} {y[0]}"
    )
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {height}" width="{WIDTH}" height="{height}" role="img" aria-labelledby="t">',
        '<title id="t">Career of Mohammed Tayeh as a git graph</title>',
        "<style>",
        "text{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}",
        f".co{{font-size:18px;font-weight:600;fill:{c['text']}}}",
        f".ro,.yr{{font-size:15px;fill:{c['muted']}}}",
        ".yr{text-anchor:end}",
        "path{fill:none;stroke-width:3;stroke-linecap:round}",
        "</style>",
        f'<path stroke="{c["side"]}" d="{branch}"/>',
        f'<path stroke="{c["main"]}" d="M{main_x} {y[-1]} V{y[0]}"/>',
    ]
    for i, (company, role, years, lane) in enumerate(JOBS):
        color = c["side"] if lane else c["main"]
        fill = color if i == 0 else c["bg"]
        out += [
            f'<circle cx="{LANES[lane]}" cy="{y[i]}" r="7" fill="{fill}" stroke="{color}" stroke-width="3"/>',
            f'<text class="co" x="{TEXT_X}" y="{y[i] + 1}">{escape(company)}</text>',
            f'<text class="ro" x="{TEXT_X}" y="{y[i] + 22}">{escape(role)}</text>',
            f'<text class="yr" x="{WIDTH - 4}" y="{y[i] + 1}">{escape(years)}</text>',
        ]
    return "\n".join(out + ["</svg>", ""])


if __name__ == "__main__":
    here = Path(__file__).parent
    for name, colors in THEMES.items():
        (here / f"career-{name}.svg").write_text(draw(colors), encoding="utf-8")

#!/usr/bin/env python3
"""Draw the three marks alone: gebo, ingwaz, isa. Plus, zero, minus.

    make-trio.py STYLE > trio.svg      STYLE: pixel | stroke

A 320 x 132 tile, the size Google Workspace shows a custom logo at.
Gebo (the gift, a cross) is plus, in green. Ingwaz (a diamond) is zero, in a
dimmer green. Isa (ice, one stave) is minus, in amber. Isa is also the pipe.
"""
import sys

style = sys.argv[1] if len(sys.argv) > 1 else "pixel"
GREEN, AMBER, BG = "#33ff33", "#ffa300", "#0a0a0f"
W, H, P = 320, 132, 10                       # P: one pixel of the 7x7 glyphs
GEBO = ["#.....#", ".#...#.", "..#.#..", "...#...", "..#.#..", ".#...#.", "#.....#"]
INGWAZ = ["...#...", "..#.#..", ".#...#.", "#.....#", ".#...#.", "..#.#..", "...#..."]
ISA = ["...#...", "...#...", "...#...", "...#...", "...#...", "...#...", "...#..."]
marks = [(GEBO, GREEN, 1.0), (INGWAZ, GREEN, 0.5), (ISA, AMBER, 1.0)]
gap = 40                                     # between the ink of one mark and the next
x = (W - (7 * P + gap + 7 * P + gap + P)) / 2 # isa is one pixel wide, so it takes less room
y = (H - 7 * P) / 2
out = ['<?xml version="1.0" encoding="UTF-8"?>',
       f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">',
       '  <!-- mqqn: gebo, ingwaz, isa. Plus, zero, minus. Drawn by brand/make-trio.py. -->',
       f'  <rect width="{W}" height="{H}" rx="16" fill="{BG}"/>']
for rows, colour, light in marks:
    if rows is ISA:
        x -= 3 * P                           # its stave sits in column 3 of the bitmap
    if style == "pixel":
        out.append(f'  <g fill="{colour}" opacity="{light:g}" shape-rendering="crispEdges">')
        for j, r in enumerate(rows):
            for i, ch in enumerate(r):
                if ch == "#":
                    out.append(f'    <rect x="{x + i * P:g}" y="{y + j * P:g}" width="{P}" height="{P}"/>')
        out.append("  </g>")
    else:
        a, b, c = x + P / 2, x + 3.5 * P, x + 6.5 * P          # left, middle, right
        t, m, u = y + P / 2, y + 3.5 * P, y + 6.5 * P          # top, middle, bottom
        d = {id(GEBO): f"M{a} {t}L{c} {u}M{c} {t}L{a} {u}",
             id(INGWAZ): f"M{b} {t}L{c} {m}L{b} {u}L{a} {m}Z",
             id(ISA): f"M{b} {t}L{b} {u}"}[id(rows)]
        out.append(f'  <path d="{d}" fill="none" stroke="{colour}" opacity="{light:g}" '
                   f'stroke-width="{P}" stroke-linecap="round" stroke-linejoin="round"/>')
    x += (4 * P if rows is ISA else 7 * P) + gap
out.append("</svg>")
print("\n".join(out))

#!/usr/bin/env python3
"""A larger picture built on the three marks.

    make-canvas.py [WIDTH HEIGHT] > canvas.svg        default 1200 x 630

Gebo, ingwaz and isa stand a little left of centre and above the middle. They
are also the seed: under gebo a plus is planted, under isa a minus, and under
ingwaz nothing. From that row the balanced-ternary rule of make-mark.py grows
downward to the edge: each cell is the sum of its two upper neighbours, wrapped
back to plus, zero or minus. Zeros are left blank.
"""
import sys

W, H = (int(a) for a in sys.argv[1:3]) if len(sys.argv) > 2 else (1200, 630)
GREEN, AMBER, BG = "#33ff33", "#ffa300", "#0a0a0f"
PITCH = W / 43                    # the grid the small marks sit on
S = PITCH / 9.3                   # one pixel of a small mark
P = PITCH / 2                     # one pixel of a large mark
GEBO = ["#.....#", ".#...#.", "..#.#..", "...#...", "..#.#..", ".#...#.", "#.....#"]
INGWAZ = ["...#...", "..#.#..", ".#...#.", "#.....#", ".#...#.", "..#.#..", "...#..."]
ISA = ["...#...", "...#...", "...#...", "...#...", "...#...", "...#...", "...#..."]
SMALL = {1: ["#...#", ".#.#.", "..#..", ".#.#.", "#...#"], -1: ["..#..", "..#..", "..#..", "..#..", "..#.."]}
COL = {"gebo": 14, "ingwaz": 19, "isa": 23}       # grid columns the marks stand over
cols = 43
top = H * 0.43                                     # y of the seed row
rows = int((H - top) / PITCH) + 1


def wrap(s):
    return (s + 1) % 3 - 1


def blocks(bitmap, cx, cy, px, colour, light):
    w, h = len(bitmap[0]), len(bitmap)
    out = [f'  <g fill="{colour}" opacity="{light:g}">']
    for j, r in enumerate(bitmap):
        for i, ch in enumerate(r):
            if ch == "#":
                out.append(f'    <rect x="{cx + (i - w / 2) * px:.2f}" y="{cy + (j - h / 2) * px:.2f}" '
                           f'width="{px:.2f}" height="{px:.2f}"/>')
    return out + ["  </g>"]


big = cols + 2 * rows + 4
off = rows + 2
row = [0] * big
row[off + COL["gebo"]] = 1
row[off + COL["isa"]] = -1
grid = [row]
for _ in range(rows - 1):
    p = grid[-1]
    grid.append([wrap(p[i - 1] + p[(i + 1) % big]) for i in range(big)])

x_of = lambda c: (c + 0.5) * PITCH
out = ['<?xml version="1.0" encoding="UTF-8"?>',
       f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" '
       'shape-rendering="crispEdges">',
       '  <!-- mqqn: the three marks, and what grows from them. Drawn by brand/make-canvas.py. -->',
       f'  <rect width="{W}" height="{H}" fill="{BG}"/>']
for r in range(rows):
    fade = 0.85 - 0.5 * r / max(1, rows - 1)        # the growth dims as it goes down
    for c in range(cols):
        t = grid[r][off + c]
        if t:
            out += blocks(SMALL[t], x_of(c), top + r * PITCH, S, GREEN if t > 0 else AMBER, fade)
y_big = top - PITCH * 0.9 - 3.5 * P
out += blocks(GEBO, x_of(COL["gebo"]), y_big, P, GREEN, 1)
out += blocks(INGWAZ, x_of(COL["ingwaz"]), y_big, P, GREEN, 0.5)
out += blocks(ISA, x_of(COL["isa"]), y_big, P, AMBER, 1)
out.append("</svg>")
print("\n".join(out))

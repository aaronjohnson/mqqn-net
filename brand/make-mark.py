#!/usr/bin/env python3
"""Draw the mqqn mark: a balanced-ternary cellular automaton on a grid.

    make-mark.py STYLE COLS ROWS PITCH SIZE WIDTH HEIGHT TILE_RADIUS [RULE] [COLOUR] [SEED] [ZERO] > mark.svg
      STYLE   dots    round dots, the trit shown by light alone
              glyphs  pixel glyphs: a plus, a hollow zero, a minus
              glyphs:NAME  another set of three marks: taixuan, morse, runes, maya
      SIZE    dot radius (dots) or pixel size (glyphs)
      RULE    3  a cell is the sum of itself and both neighbours (default)
              2  the sum of its two neighbours only: Pascal's triangle in
                 balanced ternary, a Sierpinski gasket with three-fold holes
              L  the sum of itself and its left neighbour: the same triangle,
                 leaning to the right
      SEED    (after COLOUR) the top row, centred: + and - are planted, any other
              character is a zero. Default "+". Try "+-" or "+.......-".
      ZERO    (after SEED) how bright a zero is, 0 to 1. 0 leaves zeros out, so
              the grown shape stands alone and the ground does not read as plaid.
      COLOUR  pipe  green, with the centre column in amber (default)
              sign  plus is green, minus is amber, zero is a dim green

Every cell holds one trit: plus, zero or minus. One plus is planted at the top
centre. Each row follows from the one above: a cell becomes the balanced-ternary
sum of itself and its two neighbours (the sum, wrapped back into minus/zero/plus).
Three levels of light: plus is bright, zero is the resting glow, minus is dim.
The rule is symmetric, so the picture is its own mirror image. The centre column
is drawn in amber: it is the pipe.
"""
import sys

style = sys.argv[1]
cols, rows = int(sys.argv[2]), int(sys.argv[3])
pitch, size, width, height, tile = (float(a) for a in sys.argv[4:9])
rule = sys.argv[9] if len(sys.argv) > 9 else "3"
seed = sys.argv[11] if len(sys.argv) > 11 else "+"
zero_light = float(sys.argv[12]) if len(sys.argv) > 12 else None
by_sign = len(sys.argv) > 10 and sys.argv[10] == "sign"
GREEN, AMBER, BG = "#33ff33", "#ffa300", "#0a0a0f"
LIGHT = {1: 1.0, 0: 0.18, -1: 1.0} if by_sign else {1: 1.0, 0: 0.34, -1: 0.12}
if zero_light is not None:
    LIGHT[0] = zero_light
# Glyph sets: one small bitmap per trit, as rows of '#' and '.'. Chosen with
# STYLE "glyphs" (the pzm set) or "glyphs:NAME".
SETS = {
    # plus, zero, minus: the balanced-ternary digits themselves
    "pzm": {1: [".#.", "###", ".#."], 0: ["###", "#.#", "###"], -1: ["...", "###", "..."]},
    # Tai Xuan Jing (China, about 2 BCE), a ternary cousin of the I Ching:
    # an unbroken line, a line broken once, a line broken twice
    "taixuan": {1: ["########", "########"], 0: ["###..###", "###..###"], -1: ["##.##.##", "##.##.##"]},
    # Morse: dah, dit, and the silence between them
    "morse": {1: [".....", "#####", "#####", "....."], -1: [".....", ".##..", ".##..", "....."],
              0: [".....", ".....", ".....", "....."]},
    # Elder Futhark runes: gebo (gift), ingwaz (seed), isa (ice, a single stave)
    "runes": {1: ["#...#", ".#.#.", "..#..", ".#.#.", "#...#"], 0: ["..#..", ".#.#.", "#...#", ".#.#.", "..#.."],
              -1: ["..#..", "..#..", "..#..", "..#..", "..#.."]},
    # Maya numerals: a dot is one, a bar is five, a shell is zero
    "maya": {1: [".....", ".##..", ".##..", "....."], -1: [".....", "#####", "#####", "....."],
             0: [".###.", "#...#", "#.#.#", ".###."]},
}
style, _, set_name = style.partition(":")
GLYPH = {t: [(x, y, len(rows[0]), len(rows)) for y, r in enumerate(rows) for x, ch in enumerate(r) if ch == "#"]
         for t, rows in SETS[set_name or "pzm"].items()}

def wrap(s):
    """A sum of trits, wrapped back to one balanced trit."""
    return (s + 1) % 3 - 1


big = cols + 2 * rows + 2            # wide enough that the edges never matter
mid = big // 2
row = [0] * big
for k, ch in enumerate(seed):                     # the seed, centred on the top row
    row[mid - len(seed) // 2 + k] = {"+": 1, "-": -1}.get(ch, 0)
grid = [row]
for _ in range(rows - 1):
    p = grid[-1]
    grid.append([wrap(p[i - 1] + (p[i] if rule in "3L" else 0) + (p[(i + 1) % big] if rule in "32" else 0))
                 for i in range(big)])

x0 = width / 2 - pitch * (cols - 1) / 2
y0 = height / 2 - pitch * (rows - 1) / 2
out = ['<?xml version="1.0" encoding="UTF-8"?>',
       f'<svg width="{width:g}" height="{height:g}" viewBox="0 0 {width:g} {height:g}" '
       'xmlns="http://www.w3.org/2000/svg" shape-rendering="crispEdges">',
       f'  <!-- mqqn: balanced ternary, rule {rule}, seed "{seed}". Grown by brand/make-mark.py. -->',
       f'  <rect width="{width:g}" height="{height:g}" rx="{tile:g}" fill="{BG}" shape-rendering="auto"/>']
for r in range(rows):
    for c in range(cols):
        t = grid[r][mid - cols // 2 + c]
        if by_sign:
            colour = AMBER if t < 0 else GREEN
        else:
            colour = AMBER if c == cols // 2 else GREEN
        cx, cy = x0 + c * pitch, y0 + r * pitch
        if LIGHT[t] <= 0:
            continue
        if style == "dots":
            out.append(f'  <circle cx="{cx:g}" cy="{cy:g}" r="{size:g}" fill="{colour}" '
                       f'opacity="{LIGHT[t]:g}" shape-rendering="auto"/>')
        else:
            for px, py, w, h in GLYPH[t]:
                out.append(f'  <rect x="{cx + (px - w / 2) * size:g}" y="{cy + (py - h / 2) * size:g}" '
                           f'width="{size:g}" height="{size:g}" fill="{colour}" opacity="{LIGHT[t]:g}"/>')
out.append("</svg>")
print("\n".join(out))

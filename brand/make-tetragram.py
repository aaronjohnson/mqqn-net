#!/usr/bin/env python3
"""Draw one Tai Xuan Jing tetragram as a 32 x 32 favicon.

    make-tetragram.py NUMBER > favicon.svg        NUMBER: 1 to 81, the book's own count

The figure is NUMBER - 1 written in base three, top line first. A 0 is a whole
line, a 1 is a line broken once, a 2 is a line broken twice. Whole lines and
lines broken once are green. Lines broken twice are amber.
"""
import sys

n = int(sys.argv[1])
v = n - 1
digits = [(v // 27) % 3, (v // 9) % 3, (v // 3) % 3, v % 3]
GREEN, AMBER, BG = "#33ff33", "#ffa300", "#0a0a0f"
SEGS = {0: [(6, 20)], 1: [(6, 8.5), (17.5, 8.5)], 2: [(6, 5), (13.5, 5), (21, 5)]}
out = ['<?xml version="1.0" encoding="UTF-8"?>',
       '<svg width="32" height="32" viewBox="0 0 32 32" xmlns="http://www.w3.org/2000/svg">',
       f'  <!-- Tetragram {n} of the Tai Xuan Jing. In base three the lines read '
       f'{" ".join(map(str, digits))}. Drawn by brand/make-tetragram.py. -->',
       f'  <rect width="32" height="32" rx="6" fill="{BG}"/>']
for k, d in enumerate(digits):
    y = 5 + 6.5 * k
    for x, wd in SEGS[d]:
        out.append(f'  <rect x="{x:g}" y="{y:g}" width="{wd:g}" height="3" fill="{AMBER if d == 2 else GREEN}"/>')
out.append("</svg>")
print("\n".join(out))

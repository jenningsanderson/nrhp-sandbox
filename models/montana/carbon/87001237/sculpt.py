#!/usr/bin/env python3
"""MANUAL bespoke: Glidden Mercantile (87001237), Bridger, 1905, J.G. Link.
Read nomination text + Photos pp.1,3,5 (captions 2,4,6; Feb 1987).
Evidence: 2-story buff-colored brick commercial block, finest in Bridger;
red sandstone string course at upper sill level, first-floor sills,
decorative banding on corner piers of front (east) facade; corner lot;
metal-framed commercial glazing spans front + wraps SE corner; unusually
wide leaded amethyst transom band above, top ~18ft (5.49m) above sidewalk;
central recessed main entrance east, original pair single-light wood
doors; wood-panelled apron beneath glazing; upper 1/1 double-hung sash
symmetrical; cornice decorative corbelling + attached metal gutter +
buff-brick coping; small shed-roof rear (west) addition connecting small
flat-roofed red-brick store house; brick+stone warehouse added rear;
6000 sq ft, concrete foundation, built-up composition roof.
Photos: p.1 looking NW = east front 5 upper windows (paired centre),
full storefront w/ sign band, SE corner wrap, south side ~7 upper +
small ground windows, banded corner piers, corbel cornice; p.3 looking
SW = east front + blank north side w/ external stair to upper door,
chimney, lower rear mass; p.5 rear storage room looking north = 1-story
brick storehouse, segmental-arch window, wood shed/garage door beside.
FOOTPRINT FLAG (MAJOR): Microsoft ML polygon 44.3x24.1m merges main
block + rear warehouse/storehouse + neighbours. East edge (18m N-S) is
the true front width; main depth taken 28m west from it (~6000sqft
footprint, photo proportion), rear storehouse modelled in west remainder
of polygon, NW bump left as storehouse yard mass. Heights: transom top
5.49m documented; parapet 9.9m by photo proportion. Overture ML 6.45m
rejected (barely above transom) - flagged. Buff brick, NOT manifest red.
Red sandstone rendered in roof-material tone (only 4 glTF materials).
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'6e782de1-3187-48d3-9a76-c9f0e43d7a1f','version':4,
  'outline':[[-108.9148689,45.2958237],[-108.9143045,45.2958225],[-108.9143037,45.2959848],[-108.91469,45.2959856],[-108.9146897,45.2960403],[-108.914797,45.2960406],[-108.9147973,45.2959859],[-108.9148682,45.295986],[-108.9148689,45.2958237]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87001237", "6e782de1-3187-48d3-9a76-c9f0e43d7a1f"
PARAPET = 9.9

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = (9.0, -0.7)
    X0, X1, Y0, Y1 = -5.0, 22.9, -9.7, 8.2   # main block 27.9 x 17.9m
    faces = {"east": ([X1, Y0], [X1, Y1]), "south": ([X0, Y0], [X1, Y0]),
             "west": ([X0, Y1], [X0, Y0]), "north": ([X1, Y1], [X0, Y1])}
    # NOTE south segment direction west->east; t measured from west
    faces["south"] = ([X1, Y0], [X0, Y0])    # t from SE corner westward
    for name, seg in faces.items():
        B.wall(seg[0], seg[1], PARAPET)
        B.strip(seg[0], seg[1], 0, 0.5, "trim", 0.06)          # concrete base
        B.strip(seg[0], seg[1], 9.15, 9.45, "wall", 0.18)      # corbel cornice
        B.strip(seg[0], seg[1], 9.45, PARAPET, "wall", 0.10)   # buff coping
        B.strip(seg[0], seg[1], 8.95, 9.12, "roof", 0.14)      # metal gutter band
    # corbel dentils east + south
    for name in ("east", "south"):
        seg = faces[name]; L = math.hypot(seg[1][0] - seg[0][0], seg[1][1] - seg[0][1])
        for i in range(int(L / 0.55)):
            B.rect(seg[0], seg[1], (i + 0.5) * 0.55 / L, 0.26, 9.18, 9.42,
                   mat="wall", trim=False, mullions=0)
    # flat built-up roof behind parapet
    g.quad("roof", P([X0, Y0], 9.35), P([X1, Y0], 9.35), P([X1, Y1], 9.35),
           P([X0, Y1], 9.35), u=8, v=5, normal=[0, 1, 0])
    # red sandstone string course at upper sill level, east+south
    for name in ("east", "south"):
        seg = faces[name]
        B.strip(seg[0], seg[1], 6.28, 6.52, "roof", 0.09)
    e, s, n, w = faces["east"], faces["south"], faces["north"], faces["west"]
    # banded corner piers: alternating red sandstone bands, SE + NE corners
    for seg, t in [(e, 0.035), (e, 0.965), (s, 0.022)]:
        for i in range(9):
            B.rect(seg[0], seg[1], t, 0.85, 0.5 + i * 0.62, 0.82 + i * 0.62,
                   mat="roof", trim=False, mullions=0)
    # --- east storefront: glazing, apron, amethyst transom, sign band ---
    # glazing bays either side of recessed central entrance
    for t, wid in [(0.20, 5.6), (0.80, 5.6)]:
        B.rect(e[0], e[1], t, wid, 0.85, 4.15, mullions=3)          # commercial glass
        B.rect(e[0], e[1], t, wid, 0.18, 0.85, mat="roof", trim=False, mullions=3)  # wood apron
    B.rect(e[0], e[1], 0.5, 4.6, 4.25, 5.49, mat="accent", trim=False, mullions=5)  # transom band
    for t in (0.20, 0.80):
        B.rect(e[0], e[1], t, 5.6, 4.25, 5.49, mat="accent", trim=False, mullions=3)
    B.strip(e[0], e[1], 5.49, 6.05, "trim", 0.12)                   # sign band
    # recessed entrance: dark reveal + paired wood doors set back (geometry)
    B.rect(e[0], e[1], 0.5, 3.4, 0.1, 4.2, mat="accent", trim=False, mullions=0)
    B.door(e[0], e[1], 0.5, w=1.9, h0=0.12, h1=3.3, double=True, transom=False)
    B.steps(e[0], e[1], 0.5, w=3.2, top=0.18, n=1)
    # SE corner wrap glazing on south face east end
    B.rect(s[0], s[1], 0.10, 5.2, 0.85, 4.15, mullions=3)
    B.rect(s[0], s[1], 0.10, 5.2, 0.18, 0.85, mat="roof", trim=False, mullions=3)
    B.rect(s[0], s[1], 0.10, 5.2, 4.25, 5.49, mat="accent", trim=False, mullions=3)
    B.strip([X1, Y0], [X1-5.6, Y0], 5.49, 6.05, "trim", 0.12)  # sign band wrap only
    # upper windows: east 5 (paired centre), south 7, north 2 small, west 3
    for t in (0.14, 0.36, 0.46, 0.64, 0.86):
        B.rect(e[0], e[1], t, 1.05, 6.52, 8.75, mullions=0)
    for i in range(7):
        B.rect(s[0], s[1], 0.30 + i * 0.105, 1.0, 6.52, 8.75, mullions=0)
    # south ground small windows west of storefront wrap
    for i in range(5):
        B.rect(s[0], s[1], 0.38 + i * 0.13, 0.95, 1.5, 3.4, mullions=0)
    # north side: blank, upper door + external stair (photo p.3), 2 windows
    B.door(n[0], n[1], 0.16, w=1.1, h0=5.6, h1=7.9, transom=False)
    for t in (0.55, 0.8):
        B.rect(n[0], n[1], t, 1.0, 6.52, 8.6, mullions=0)
    # stair: stepped boxes descending eastward along north wall
    for i in range(11):
        x = X1 - 4.6 + i * 0.42; hh = 5.6 - i * 0.51
        g.box("accent", [x, hh - 0.09, -(Y1 + 0.55)], [0.44, 0.18, 1.0])
    g.box("accent", [X1 - 4.6, 5.5, -(Y1 + 0.55)], [1.2, 0.18, 1.1])  # landing
    for t in (0.25, 0.5, 0.75):
        B.rect(w[0], w[1], t, 1.0, 6.52, 8.6, mullions=0)
        B.rect(w[0], w[1], t, 1.0, 1.5, 3.4, mullions=0)
    B.chimney(2.0, 5.5, 9.3, 11.0, w=0.85, mat="wall")
    # --- rear storehouse + shed connector in west remainder of polygon ---
    B.c = (-14.0, 2.0)
    SX0, SX1, SY0, SY1 = -20.5, -8.0, -3.0, 8.2
    sfaces = [([SX1, SY0], [SX1, SY1]), ([SX1, SY1], [SX0, SY1]),
              ([SX0, SY1], [SX0, SY0]), ([SX0, SY0], [SX1, SY0])]
    for seg in sfaces:
        B.wall(seg[0], seg[1], 4.3)
        B.strip(seg[0], seg[1], 4.3, 4.55, "wall", 0.12)
    g.quad("roof", P([SX0, SY0], 4.32), P([SX1, SY0], 4.32), P([SX1, SY1], 4.32),
           P([SX0, SY1], 4.32), u=4, v=4, normal=[0, 1, 0])
    B.arch(sfaces[3][0], sfaces[3][1], 0.62, 2.0, 1.7, 3.5)   # segmental window (p.5)
    B.rect(sfaces[3][0], sfaces[3][1], 0.22, 2.6, 0.1, 3.1, mat="trim", mullions=2)  # garage door
    B.door(sfaces[0][0], sfaces[0][1], 0.5, w=1.2, h0=0.1, h1=2.7, transom=False)
    # shed-roof connector storehouse -> main west wall
    B.c = (-6.5, 2.5)
    for seg in [([-5.0, -1.0], [-8.0, -1.0]), ([-8.0, 6.0], [-5.0, 6.0])]:
        B.wall(seg[0], seg[1], 3.4, "trim")
    g.quad("roof", P([-8.0, -1.0], 3.9), P([-5.0, -1.0], 3.3), P([-5.0, 6.0], 3.3),
           P([-8.0, 6.0], 3.9), u=2, v=3)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Glidden Mercantile", GERS, B,
        [0.78, 0.66, 0.47, 1], [0.50, 0.33, 0.26, 1], [0.16, 0.20, 0.24, 1],
        PARAPET, 11.0,
        "Manual bespoke from nomination text + Photos pp.1,3,5 viewed. Buff brick (not manifest red), east storefront + SE wrap, amethyst transom to documented 18ft, red sandstone string course/banded corner piers, corbel cornice, parapet 9.9m by photo (Overture ML 6.45m rejected), north external stair, rear storehouse+shed connector. ML footprint merges block (major mismatch flagged); main 27.9x17.9m anchored on east front edge. No generator, no photo textures.",
        texture="brick")

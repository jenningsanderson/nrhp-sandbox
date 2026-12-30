#!/usr/bin/env python3
"""MANUAL bespoke: Krug, Charles, House (76001122), Glendive, 1907,
Herbert C. Chivers. Read S7 + Photos pp.1,3,5 (captions 2,4,6: looking
SSW from Douglas St; looking NW at bay windows+dormer; looking NNE at rear
entrance; interiors 7-12). Evidence: 53ft x 42ft3in (16.2x12.9m), 2-storey
(3-storey incl attic/basement) pseudoclassical, glazed Hebron brick +
stone, first floor raised 4ft on sandstone foundation w/ basement windows,
11ft ceilings; entrance NE side classical: wide porch, stone steps, square
wood columns, triangular pediment w/ medallions/dentils; alabaster cornice
detail; double-hung windows symmetrically spaced, limestone sills;
projecting brick quoins front corners; dormers each side of hipped slate
roof; galvanized-iron finials; 3 tall chimneys; 2-storey bay window
(photo p.3); leaded-glass entrance (p.7 interior).
Principal facade EAST toward Douglas St (photo p.1 looking SSW from
Douglas), porch offset north (NE entrance). Footprint ML 17.4x15.0m:
depth incl porch fits, width 15.0 vs stated 16.2m - model kept inside
polygon, discrepancy flagged. Eave 8.7 (1.22 raised + 2x11ft ceilings +
cornice), ridge 11.6, chimneys 12.9; ML height 3.75 rejected outright.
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
 {'gersId':'f2ba103b-230f-4305-93ce-81052adb1973','version':4,
  'outline':[[-104.717069,47.105912],[-104.71684,47.105913],[-104.716841,47.106048],[-104.71707,47.106047],[-104.717069,47.105912]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "76001122", "f2ba103b-230f-4305-93ce-81052adb1973"
EAVE = 8.7
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = (-1.9, 0.0)
    # main block x[-8.4,4.5] (12.9m stated depth) y[-7.5,7.5]
    faces = {"east": ([4.5,-7.5],[4.5,7.5]), "north": ([4.5,7.5],[-8.4,7.5]),
             "west": ([-8.4,7.5],[-8.4,-7.5]), "south": ([-8.4,-7.5],[4.5,-7.5])}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 1.22, "trim", 0.12)           # sandstone foundation
        B.strip(seg[0], seg[1], 1.22, 1.42, "trim", 0.16)        # water table
        B.strip(seg[0], seg[1], 4.85, 5.02, "trim", 0.07)        # floor band
        B.strip(seg[0], seg[1], 8.05, 8.38, "trim", 0.2)         # alabaster cornice
        B.strip(seg[0], seg[1], 8.38, EAVE, "trim", 0.3)
    for name in ("east","north","south"):  # dentils under cornice
        a, bb = faces[name]; L = abs(bb[0]-a[0])+abs(bb[1]-a[1]); n = int(L/0.65)
        for i in range(n):
            B.rect(a, bb, (i+0.5)/n, 0.18, 8.12, 8.34, mat="trim", trim=False, mullions=0)
    # basement windows in foundation
    for name, ts in (("east",(0.2,0.5,0.8)), ("north",(0.25,0.5,0.75)),
                     ("south",(0.25,0.5,0.75)), ("west",(0.3,0.7))):
        a, bb = faces[name]
        for t in ts:
            B.rect(a, bb, t, 0.8, 0.35, 1.0, mullions=0)
    # hipped slate roof + finials + 3 tall chimneys
    B.hip(-8.4, 4.5, -7.5, 7.5, EAVE, 11.6, 3.6, over=0.35)
    for x, y in ((-5.6,0.0),(0.7,0.0)):
        g.cone("accent", [x, 11.55, -y], 0.16, 0.85, segments=8)
        g.sphere("accent", [x, 11.62, -y], 0.14)
    B.chimney(-6.8, 3.4, 9.8, 12.9, 0.85); B.chimney(-6.8, -3.4, 9.8, 12.9, 0.85)
    B.chimney(2.6, 0.0, 10.6, 12.9, 0.85)
    # boxy hip dormers each side (photo p.3/p.5)
    def dormer(cx, cy, facing):
        if facing in ("E","W"):
            sgn = 1 if facing == "E" else -1
            B.box("wall", min(cx, cx+1.1*sgn), max(cx, cx+1.1*sgn), cy-1.0, cy+1.0, 8.75, 10.15)
            B.hip(min(cx, cx+1.1*sgn), max(cx, cx+1.1*sgn), cy-1.05, cy+1.05, 10.15, 10.75, 0.5, over=0.1)
            seg = ([cx+1.1*sgn, cy-1.0*sgn], [cx+1.1*sgn, cy+1.0*sgn])
        else:
            sgn = 1 if facing == "N" else -1
            B.box("wall", cx-1.0, cx+1.0, min(cy, cy+1.1*sgn), max(cy, cy+1.1*sgn), 8.75, 10.15)
            B.hip(cx-1.05, cx+1.05, min(cy, cy+1.1*sgn), max(cy, cy+1.1*sgn), 10.15, 10.75, 0.5, over=0.1)
            seg = ([cx-1.0*sgn, cy+1.1*sgn], [cx+1.0*sgn, cy+1.1*sgn])
        B.rect(seg[0], seg[1], 0.5, 0.95, 8.95, 10.0, mullions=0)
        B.strip(seg[0], seg[1], 10.02, 10.18, "trim", 0.08)
    dormer(2.9, 3.6, "E"); dormer(2.9, -3.6, "E"); dormer(-6.8, 0.0, "W")
    dormer(-1.9, 5.9, "N"); dormer(-1.9, -5.9, "S")
    # quoins at front (east) corners: alternating projecting blocks
    for cy in (-7.5, 7.5):
        for i in range(9):
            h = 1.5 + i*0.78
            B.box("trim", 4.32, 4.68, cy-0.34, cy+0.34, h, h+0.42)
    def win(seg, t, upper):
        h0, h1 = (5.55, 7.75) if upper else (2.0, 4.35)
        B.rect(seg[0], seg[1], t, 1.05, h0, h1, mullions=0)
    e = faces["east"]  # porch north portion; bay south portion
    for t in (0.62, 0.88): win(e, t, True)
    win(e, 0.88, False)
    B.door(e[0], e[1], 0.745, w=1.7, h0=1.3, h1=4.15, double=True, transom=True)  # leaded glass
    # 2-storey bay window, east facade south (photo p.3 bay at corner)
    B.box("wall", 4.5, 5.55, -6.3, -2.7, 1.22, 8.05)
    B.box("trim", 4.45, 5.65, -6.4, -2.6, 8.05, 8.3)
    B.box("trim", 4.45, 5.65, -6.4, -2.6, 4.85, 5.02)
    bay = ([5.55,-6.3],[5.55,-2.7])
    for t in (0.27, 0.73):
        win(bay, t, True); win(bay, t, False)
    for seg in (([4.5,-6.3],[5.55,-6.3]), ([5.55,-2.7],[4.5,-2.7])):
        B.rect(seg[0], seg[1], 0.5, 0.62, 5.55, 7.75, mullions=0)
        B.rect(seg[0], seg[1], 0.5, 0.62, 2.0, 4.35, mullions=0)
    # NE porch: raised terrace, square columns, triangular pediment, steps, balustrade
    B.box("trim", 4.5, 7.7, 0.2, 7.5, 0.85, 1.28)               # terrace platform
    B.box("roof", 4.5, 7.7, 0.2, 7.5, 4.95, 5.18)               # porch roof slab
    B.box("trim", 7.55, 7.75, 0.2, 7.5, 4.62, 4.98)             # entablature
    for y in (0.7, 2.6, 5.15, 7.0):
        B.column(7.35, y, 1.28, 4.62, 0.21, square=True)
    # pediment triangle facing east over entrance (y~3.85) + medallion
    g.triangle("trim", P([7.78,1.35],5.18), P([7.78,6.35],5.18), P([7.78,3.85],6.35))
    B.disc([7.8,1.35],[7.8,6.35], 0.5, 0.55, 5.62, "accent", 0.06, seg=12)
    B.box("roof", 5.6, 7.75, 1.35, 6.35, 5.18, 5.3)
    for i in range(9):  # dentils on entablature
        B.rect([7.76,0.4],[7.76,7.3], (i+0.5)/9, 0.2, 4.68, 4.92,
               mat="trim", trim=False, mullions=0)
    for i in range(5):  # stone steps east of terrace (photo p.1)
        B.box("trim", 7.7+i*0.24, 7.94+i*0.24, 2.45, 5.25, 0, 1.28-i*0.26)
    # terrace balustrade south + east edges (gap at steps)
    B.box("trim", 7.45, 7.6, 0.35, 2.4, 2.05, 2.18); B.box("trim", 7.45, 7.6, 5.3, 7.35, 2.05, 2.18)
    B.box("trim", 4.7, 7.55, 0.3, 0.45, 2.05, 2.18)
    for i in range(16):
        y = 0.5 + i*0.42
        if 2.4 < y < 5.3: continue
        B.box("trim", 7.48, 7.57, y, y+0.09, 1.3, 2.05)
    # side + rear elevations: symmetric double-hung (photo p.5 long side)
    for name in ("north","south"):
        seg = faces[name]
        for t in (0.16, 0.38, 0.62, 0.86):
            win(seg, t, True); win(seg, t, False)
    w = faces["west"]
    for t in (0.22, 0.5, 0.78): win(w, t, True)
    for t in (0.22, 0.78): win(w, t, False)
    B.door(w[0], w[1], 0.5, w=1.15, h0=1.28, h1=3.9, transom=True)  # rear entrance
    B.steps(w[0], w[1], 0.5, w=1.8, top=1.28, n=5)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Krug, Charles, House", GERS, B,
      [0.46,0.28,0.22,1], [0.30,0.34,0.39,1], [0.17,0.21,0.26,1], EAVE, 12.9,
      "Manual bespoke from S7+Photos pp.1,3,5 viewed. Pseudoclassical glazed-brick mansion 53x42.25ft stated: raised sandstone foundation w/ basement windows, quoins, dentilled alabaster cornice, hipped slate roof, dormers each side, finials, 3 tall chimneys, 2-storey bay, NE porch square columns+triangular pediment+terrace. Eave 8.7/ridge 11.6/chimneys 12.9 from 4ft raise+11ft ceilings; ML 3.75 rejected. Footprint 17.4x15.0 vs stated 16.2m width - kept inside polygon (flagged). No generator, no photo textures.",
      texture="brick")

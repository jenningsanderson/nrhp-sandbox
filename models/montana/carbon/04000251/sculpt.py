#!/usr/bin/env python3
"""MANUAL bespoke: Bearcreek Bank (04000251), 1906 Romanesque Revival.
Read S7 + Photos pp.1,3 (captions 2,4: south front, entry detail).
Evidence: one-story, oriented N-S, faces south on Main St; shed roof
flanked by parapet walls, asphalt + steel flashing; interior brick
chimney east, stucco-veneered; facade+east rough-faced sandstone regular
course, sandstone cornice + belt course on facade/east; concrete
foundation, partial daylight basement windows east w/ iron grates + low
brick wells; central recessed entry, arched openings w/ sandstone
voussoirs/keystones, wood door full-length lite, 3-panel wood frieze
above door; flanking arched 1/1 windows; east 3 evenly spaced 1/1
windows, sandstone lintels/lug sills, recessed entry at north end of
east; north stucco, no fenestration; west former shared wall, board-and-
batten upper 2/3, stucco below, 1 window at south end.
Photo p.1: segmental (shallow) arches, wide windows, tall parapet.
FOOTPRINT FLAG (MAJOR): Overture polygon 15.15x27.64m merges the bank
with the adjacent post office (west, per S7) and land/buildings north.
Facade width/height from photo+door proportion ~7.6m wide, parapet
5.1m. Model is the bank only at the SE corner of the polygon: south
facade on the polygon's south edge, east wall on its east edge, depth
14.5m inferred from east fenestration (3 windows + north entry).
Overture ML height 2.77m rejected: below the arched openings in photo.
Local plan coords = footprint coords (x east, y north).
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
 {'gersId':'1ce39548-e4ef-43c5-a795-b64cc6741b0c','version':2,
  'outline':[[-109.158239,45.161215],[-109.15843,45.161216],[-109.158432,45.160967],[-109.158241,45.160966],[-109.158239,45.161215]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "04000251", "1ce39548-e4ef-43c5-a795-b64cc6741b0c"
PARAPET = 5.1
def build():
    pts, b = footprint(GERS)
    X0, X1, Y0, Y1 = -0.2, 7.42, -13.82, 0.68   # bank only, SE corner
    B = Builder([[X0, Y0], [X1, Y0], [X1, Y1], [X0, Y1]]); g = B.g
    faces = {"south": ([X0, Y0], [X1, Y0]), "east": ([X1, Y0], [X1, Y1]),
             "north": ([X1, Y1], [X0, Y1]), "west": ([X0, Y1], [X0, Y0])}
    for name, seg in faces.items():
        B.wall(seg[0], seg[1], PARAPET, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.35, "trim", 0.06)            # foundation/step course
        B.strip(seg[0], seg[1], PARAPET - 0.18, PARAPET, "trim", 0.12)  # cornice cap
    for name in ("south", "east"):
        seg = faces[name]
        B.strip(seg[0], seg[1], 4.28, 4.48, "trim", 0.10)         # belt course
        B.strip(seg[0], seg[1], 4.82, 5.02, "trim", 0.14)         # cornice
    # west former shared wall: stucco below, board-and-batten above
    w = faces["west"]
    B.wall(w[0], w[1], 1.7, "trim", 0, 0.05)
    B.wall(w[0], w[1], PARAPET, "accent", 1.7, 0.05)
    for i in range(18):  # battens
        B.rect(w[0], w[1], (i + 0.5) / 18, 0.09, 1.75, 4.95, mat="trim", trim=False, mullions=0)
    # north stucco, blank
    B.wall(faces["north"][0], faces["north"][1], PARAPET, "trim", 0, 0.05)
    # shed roof behind parapets, sloping down to north, asphalt
    g.quad("roof", P([X0 + 0.25, Y0 + 0.25], 4.78), P([X1 - 0.25, Y0 + 0.25], 4.78),
           P([X1 - 0.25, Y1 - 0.25], 4.38), P([X0 + 0.25, Y1 - 0.25], 4.38), u=3, v=5, normal=[0, 1, 0])
    B.chimney(X1 - 1.1, Y1 - 2.2, 4.3, 5.5, w=0.65, mat="trim")  # stucco-veneered, east
    def seg_arch(seg, t, wdt, h0, h1, mat="accent", keystone=True):
        """Segmental arch opening (photo p.1) with voussoir trim + keystone."""
        def outline(wid, hh0, hh1):
            rise = wid * 0.22; spring = hh1 - rise
            o = [(-.5, hh0), (.5, hh0), (.5, spring)]
            for i in range(1, 9):
                u = 0.5 - i / 8
                o.append((u, spring + rise * math.cos(u * math.pi) ** 0.7))
            o.append((-.5, spring)); return o
        B.poly(seg[0], seg[1], t, wdt + 0.42, outline(wdt + 0.42, h0 - 0.05, h1 + 0.2), "trim", 0.055)
        B.poly(seg[0], seg[1], t, wdt, outline(wdt, h0, h1), mat, 0.075)
        B.poly(seg[0], seg[1], t, wdt, [(-.5, (h0 + h1) / 2), (.5, (h0 + h1) / 2),
                                        (.5, (h0 + h1) / 2 + 0.07), (-.5, (h0 + h1) / 2 + 0.07)], "accent", 0.09)
        B.poly(seg[0], seg[1], t, wdt + 0.3, [(-.5, h0 - .16), (.5, h0 - .16), (.5, h0 - .02), (-.5, h0 - .02)], "trim", 0.09)
        if keystone:
            B.poly(seg[0], seg[1], t, 0.24, [(-.5, h1 - .08), (.5, h1 - .08), (.5, h1 + .3), (-.5, h1 + .3)], "trim", 0.1)
    s = faces["south"]; W = X1 - X0
    def ats(x): return (x - X0) / W
    cx = (X0 + X1) / 2
    for x in (cx - 2.45, cx + 2.45):   # flanking wide arched windows
        seg_arch(s, ats(x), 1.65, 1.05, 3.55)
    # central recessed entry: dark recess, door w/ full lite, 3-panel frieze
    seg_arch(s, ats(cx), 1.5, 0.18, 3.62, mat="accent")
    B.rect(s[0], s[1], ats(cx), 1.02, 0.18, 2.62, mat="accent", trim=True, mullions=0)
    B.rect(s[0], s[1], ats(cx), 0.66, 0.75, 2.4, mat="accent", trim=True, mullions=0)
    for dx in (-0.48, 0, 0.48):        # three-panel frieze above door
        B.rect(s[0], s[1], ats(cx + dx), 0.4, 2.78, 3.32, mat="accent", trim=True, mullions=0)
    B.steps(s[0], s[1], ats(cx), w=1.9, top=0.22, n=2)
    # east elevation: 3 windows w/ lintels, recessed north entry, basement wells
    e = faces["east"]; D = Y1 - Y0
    for y in (Y0 + 3.4, Y0 + 7.0, Y0 + 10.6):
        t = (y - Y0) / D
        B.rect(e[0], e[1], t, 1.1, 1.25, 3.35, mullions=0)
        B.poly(e[0], e[1], t, 1.45, [(-.5, 3.42), (.5, 3.42), (.5, 3.66), (-.5, 3.66)], "trim", 0.09)
    t = (Y1 - 1.5 - Y0) / D
    B.door(e[0], e[1], t, w=1.0, h0=0.25, h1=2.6, transom=True)
    for y in (Y0 + 4.6, Y0 + 9.2):     # basement casements + brick wells + grates
        t = (y - Y0) / D
        B.rect(e[0], e[1], t, 0.85, 0.18, 0.78, mullions=2)
        B.poly(e[0], e[1], t, 1.25, [(-.5, 0.02), (.5, 0.02), (.5, 0.2), (-.5, 0.2)], "wall", 0.32)
    # west single window at south end
    B.rect(w[0], w[1], 1 - 1.6 / D, 0.95, 1.3, 3.1, mullions=0)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Bearcreek Bank", GERS, B,
      [0.82, 0.73, 0.58, 1], [0.30, 0.29, 0.28, 1], [0.16, 0.17, 0.18, 1], PARAPET, 5.5,
      "Manual bespoke from S7+Photos pp.1,3 viewed. Rough-faced sandstone S/E, segmental arches w/ voussoirs+keystones, recessed central entry w/ 3-panel frieze, belt course+cornice, shed roof behind parapets, stucco N, board-and-batten/stucco W former shared wall. Parapet 5.1 by photo/door proportion (ML 2.77 rejected). Footprint merges post office+north land - bank only at SE corner, 7.6x14.5m (major mismatch flagged). No generator, no photo textures.",
      texture="stone")

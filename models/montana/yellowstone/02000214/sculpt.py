#!/usr/bin/env python3
"""MANUAL bespoke model: Billings West Side School (02000214).

Read Section 7 (.cache-nrhp-text/02000214.txt) + viewed Photos PDF
pp.1,3,5,7,9,11,13 (south, east, west, north elevations) and captions.
NOT the generic generator; no photo textures.
Evidence: two-story red-brick school, daylight basement, built 1909
(south) + 1917 + 1922 north additions, flat roof, stepped parapet,
metal cornice with modillions/dentils, limestone belt/string courses,
rusticated basement, south facade three massive bays, triple 1/1
windows in outer bays each story, recessed central bay with double
door + sidelights + transom, large arched second-story window with
keystone and circular motifs, "A.D. 1909" parapet panel, east/west
1909 elevations four windows per level, 1917 tripled windows + side
door, 1922 tripled windows flanked by singles at all levels, north
pedimented double doors ("BROADWATER"/"GRADE SCHOOL") flanking
tripled windows, single second-story window above each entry.
FOOTPRINT MISMATCH (flagged): Overture footprint merges the historic
east block (x5.6..23.6, y-25.5..29.7) with the non-contributing
c.1960 L-shaped administration/gymnasium building southwest
(x-34.6..5.5) and a small east shed (x23.5..28.3). Model sculpts the
historic school block only; admin/gym and shed omitted, coordinator
to note. North-centre footprint strip (y29.7..32.4) not in photos,
omitted. Height: basement+2 stories+cornice/parapet ~11m from photo
proportion; Overture ML 6.23m superseded.
Plan coords x=east, y=north, footprint centroid origin.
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
from manual_lib import Builder, footprint, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'16046b49-f21a-47cc-9157-48ece9594f45','version':2,
  'outline':[[-108.5259741,45.7778244],[-108.5263851,45.777822],[-108.5263838,45.7777148],[-108.5263406,45.777715],[-108.5263384,45.7775384],[-108.5260132,45.7775403],[-108.5260154,45.7777203],[-108.5258684,45.7777211],[-108.5258655,45.7774906],[-108.5256344,45.7774921],[-108.5256365,45.777663],[-108.5255752,45.7776633],[-108.5255762,45.7777455],[-108.5256338,45.7777451],[-108.5256369,45.7779899],[-108.5256705,45.7779897],[-108.5256708,45.778015],[-108.5258382,45.778014],[-108.525838,45.7779917],[-108.5258679,45.7779915],[-108.525865,45.7777493],[-108.5259732,45.7777487],[-108.5259741,45.7778244]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "02000214", "16046b49-f21a-47cc-9157-48ece9594f45"
X0, X1, Y0, Y1 = 5.6, 23.6, -25.5, 29.65
H = 10.85  # parapet top

class SB(Builder):
    ref = None
    def outward(self, a, b):
        n, L = super().outward(a, b)
        if self.ref is not None:
            mid = [(a[0]+b[0])/2, (a[1]+b[1])/2]
            if (mid[0]-self.ref[0])*n[0] + (mid[1]-self.ref[1])*n[1] < 0:
                n = [-n[0], -n[1]]
        return n, L

def build():
    pts, _ = footprint(GERS)
    B = SB(pts); C = [(X0+X1)/2, (Y0+Y1)/2]; B.ref = C
    faces = {"S": ([X0, Y0], [X1, Y0]), "N": ([X0, Y1], [X1, Y1]),
             "E": ([X1, Y0], [X1, Y1]), "W": ([X0, Y0], [X0, Y1])}
    for a, b in faces.values():
        B.wall(a, b, H, "wall", 0.0, 0.0)
        B.strip(a, b, 0.0, 2.6, "roof", 0.07)          # rusticated limestone basement
        B.strip(a, b, 2.6, 2.88, "trim", 0.14)         # limestone belt course
        B.strip(a, b, 6.12, 6.34, "trim", 0.10)        # string course
        B.strip(a, b, 9.82, 10.32, "trim", 0.24)       # metal cornice
        B.strip(a, b, 10.32, H, "wall", 0.06)          # parapet
        n, L = B.outward(a, b)                          # dentils/modillions
        cnt = max(4, int(L/0.85))
        for i in range(cnt):
            B.poly(a, b, (i+0.5)/cnt, 0.3, [(-.5, 9.5), (.5, 9.5), (.5, 9.82), (-.5, 9.82)], "trim", 0.2)
    B.box("roof", X0+0.3, X1-0.3, Y0+0.3, Y1-0.3, 10.45, 10.58)  # flat roof
    # stepped parapet: raised centre south (A.D. 1909 panel), two blocks north
    B.box("wall", 11.6, 17.7, Y0-0.05, Y0+0.45, H, 11.45)
    B.rect(*faces["S"], (14.65-X0)/(X1-X0), 3.4, 10.95, 11.32, mat="trim", mullions=0)
    for x in (8.2, 21.1):
        B.box("wall", x-1.6, x+1.6, Y1-0.45, Y1+0.05, H, 11.3)
    B.chimney(12.0, 4.0, 10.4, 12.65, w=1.05)           # photo pp.1,5
    LV = [(0.7, 2.05, 0.95), (3.4, 5.65, 1.05), (6.9, 9.15, 1.05)]  # basement/main/second

    def win(face, coord, levels=(0, 1, 2)):
        a, b = faces[face]
        lo = a[0] if face in "SN" else a[1]; hi = b[0] if face in "SN" else b[1]
        t = (coord-lo)/(hi-lo)
        for lv in levels:
            h0, h1, w = LV[lv]
            B.rect(a, b, t, w, h0, h1, mat="accent", mullions=0)

    # south facade: triple outer bays + singles flanking centre, all levels
    for x in (7.6, 9.3, 11.0, 18.3, 20.0, 21.7, 12.95, 16.35):
        win("S", x)
    # buff-brick panels below cornice + pilasters between 2nd-story windows
    for x in (6.6, 8.45, 10.15, 11.9, 17.4, 19.15, 20.85, 22.6):
        a, b = faces["S"]; t = (x-X0)/(X1-X0)
        B.poly(a, b, t, 0.85, [(-.5, 9.28), (.5, 9.28), (.5, 9.62), (-.5, 9.62)], "trim", 0.09)
        B.poly(a, b, t, 0.42, [(-.5, 6.4), (.5, 6.4), (.5, 9.3), (-.5, 9.3)], "wall", 0.1)
    # recessed central bay: double door, sidelights, transom, steps
    a, b = faces["S"]; tc = (14.65-X0)/(X1-X0)
    B.door(a, b, tc, w=1.9, h0=2.75, h1=5.15, double=True, transom=True)
    for x in (13.35, 15.95):
        B.rect(a, b, (x-X0)/(X1-X0), 0.55, 3.1, 5.15, mat="accent", mullions=0)
    B.steps(a, b, tc, w=3.0, top=2.75, n=5)
    # large arched 2nd-story window + sidelights, keystone, circular motifs
    B.arch(a, b, tc, 2.1, 6.55, 9.45, mat="accent", keystone=True)
    for x in (13.15, 16.15):
        B.rect(a, b, (x-X0)/(X1-X0), 0.6, 6.7, 8.9, mat="accent", mullions=0)
        B.disc(a, b, (x-X0)/(X1-X0), 0.55, 9.55, "trim", 0.1, ring=True, seg=12)
    # east & west elevations (mirror): 1909 four/level, 1917 triple+door,
    # 1922 triple flanked by singles at all levels
    for face in ("E", "W"):
        for y in (-22.0, -17.5, -13.0, -8.5):
            win(face, y)
        for y in (2.0, 4.2, 6.4):
            win(face, y, levels=(1, 2))
        for y in (-4.0, -0.8, 2.4, 5.6):
            win(face, y, levels=(0,))
        a, b = faces[face]; td = (-5.6-Y0)/(Y1-Y0)
        B.door(a, b, td, w=1.2, h0=2.75, h1=5.15, transom=True)   # 1917 side door
        B.steps(a, b, td, w=1.8, top=2.75, n=5)
        win(face, -5.6, levels=(2,))
        for y in (13.6, 17.2, 19.4, 21.6, 25.2):
            win(face, y)
    # north elevation: triple centre flanked by singles; pedimented doors
    for x in (10.8, 12.95, 14.65, 16.35, 18.5):
        win("N", x)
    a, b = faces["N"]
    for x in (8.2, 21.1):
        t = (x-X0)/(X1-X0)
        B.door(a, b, t, w=1.8, h0=0.45, h1=3.15, double=True, transom=True)
        B.steps(a, b, t, w=2.6, top=0.45, n=2)
        B.poly(a, b, t, 3.1, [(-.5, 5.55), (.5, 5.55), (.5, 6.05), (-.5, 6.05)], "trim", 0.16)  # inscribed lintel
        B.poly(a, b, t, 3.3, [(-.5, 6.05), (.5, 6.05), (0, 6.65)], "trim", 0.16)                # pediment
        for s in (-1, 1):  # pilasters supporting lintel
            B.poly(a, b, t + s*1.35/(X1-X0), 0.4, [(-.5, 3.6), (.5, 3.6), (.5, 5.55), (-.5, 5.55)], "wall", 0.13)
        win("N", x, levels=(2,))  # single above entry
    B.ref = None
    return B

if __name__ == "__main__":
    write_model(REF, "Billings West Side School", GERS, build(),
                [0.52, 0.30, 0.24, 1],    # red brick (text)
                [0.46, 0.43, 0.39, 1],    # limestone basement / flat roof
                [0.15, 0.18, 0.22, 1],    # dark sash / doors
                H, 11.45,
                "Manual model from nomination Section 7 + Photos pp.1,3,5,7,9,11; "
                "FOOTPRINT MISMATCH: Overture footprint merges historic east block "
                "with non-contributing c.1960 admin/gym SW and east shed, both "
                "omitted; parapet 10.85m/centre 11.45m from photo proportion "
                "(Overture ML 6.23m superseded).",
                texture="brick")

#!/usr/bin/env python3
"""MANUAL bespoke: Huntley Project Office (100001033), Ballantine, 1918.
Read S7 + Text-PDF photos pp.28 SW, 29 west facade, 30 NW, 31 NE,
32 SE, plan p.25 (Photos PDF fetch returned 1965-byte PNG placeholder;
photos embedded in Text PDF). Evidence: single-story wood-frame
hipped-roof office, drop siding, concrete foundation, ribbed GREEN
steel roof, extended eaves exposed rafters, screened cutaway porch
slightly over half the west facade at its south end (screen door +
screened transom, closed drop-siding rail, screen panels above),
front entrance centered on facade inside porch, single 1/1 window
north of porch, corner boards north corners, north wall four 1/1
windows, south wall door east end + three windows + gabled hood on
two square posts, rear east concrete vault (no north openings, small
patterned-glass window centered east, concrete pads/braces) + 1980s
addition filling SE corner (pressed-board siding, slider windows east
and south), entire building green steel roofing incl. slight shed
over vault/addition. Photos: white siding, green hip roof, porch
screens dark, addition white with small high sliders.
DIMENSION CONFLICT flagged: text says main 36 ft E-W x 28 ft N-S and
vault 17x11 + addition 17x12, plan p.25 labels 36', 17', 23', 45'
total; ML footprint is 13.71x7.35 m = 45x24 ft. Model follows the
footprint/plan total (45 ft) with main west ~28 ft + east block 17 ft
and depth scaled to footprint; text 36-ft main length not reconciled.
Heights: eave 3.1, hip peak 5.0 m by photo proportion; Overture ML
height 3.57 m is between, manifest total 5.34 close to peak.
Plan: x east, y north; facade west x=-6.35 (porch cut into SW corner
of main block, screen walls at x=-6.35 south half), main to x=2.2,
east block x2.2..6.65, y -3.6..3.7.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'832320c4-b978-4e83-942d-b71cfe270a11','version':4,
  'outline':[[-108.1449961,45.9500437],[-108.144996,45.9500139],[-108.144819,45.9500142],[-108.1448192,45.9500804],[-108.1449866,45.9500801],[-108.1449865,45.9500437],[-108.1449961,45.9500437]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100001033", "832320c4-b978-4e83-942d-b71cfe270a11"
X0, XM, X1 = -6.35, 2.2, 6.65
Y0, Y1 = -3.6, 3.7
EAVE, PEAK = 3.1, 5.0
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # main block walls (west wall is porch back / north portion)
    faces = {"west": ([X0, Y0], [X0, Y1]), "north": ([X0, Y1], [XM, Y1]),
             "south": ([XM, Y0], [X0, Y0]), "eastmain": ([XM, Y0], [XM, Y1])}
    for a, bb in faces.values():
        B.wall(a, bb, EAVE, "wall")
        B.strip(a, bb, 0, 0.32, "trim", 0.05)   # concrete foundation
    # corner boards at north corners
    for cx in (X0, XM):
        B.box("trim", cx-0.09, cx+0.09, Y1-0.09, Y1+0.09, 0.3, EAVE)
    # hipped green roof over main, extended eaves
    B.hip(X0, XM, Y0, Y1, EAVE, PEAK, inset=2.6, mat="roof", over=0.55)
    # exposed rafter tails under north/south eaves
    for i in range(12):
        x = X0 + 0.5 + i*0.72
        for yy in (Y0-0.42, Y1+0.42):
            B.box("trim", x-0.05, x+0.05, yy-0.16, yy+0.16, EAVE-0.14, EAVE-0.02)
    w = faces["west"]
    # north part of facade: single 1/1 window + sign panel
    B.rect(w[0], w[1], 0.82, 0.95, 1.05, 2.55, mat="accent", mullions=0)
    B.rect(w[0], w[1], 0.96, 0.55, 2.35, 2.7, mat="accent", trim=False, mullions=0)
    # screened cutaway porch, south half of facade: screen door centered
    # on facade (t=0.5), closed rail below, screen panels above
    B.rect(w[0], w[1], 0.27, 3.3, 0.35, 1.18, mat="wall", trim=False, mullions=3)
    B.rect(w[0], w[1], 0.27, 3.3, 1.2, 2.72, mat="accent", trim=True, mullions=2)
    B.door(w[0], w[1], 0.5, w=1.0, h0=0.35, h1=2.45, transom=True)
    B.steps(w[0], w[1], 0.5, w=1.7, top=0.35, n=2)
    # porch south return screen (photo p.28: screens wrap south side)
    s = faces["south"]
    B.rect(s[0], s[1], 0.93, 1.15, 1.2, 2.72, mat="accent", mullions=1)
    B.rect(s[0], s[1], 0.93, 1.15, 0.35, 1.18, mat="wall", trim=False, mullions=0)
    # north wall: four 1/1 windows
    n = faces["north"]
    for t in (0.16, 0.4, 0.64, 0.88):
        B.rect(n[0], n[1], t, 0.92, 1.05, 2.55, mat="accent", mullions=0)
    B.rect(n[0], n[1], 0.05, 0.55, 2.35, 2.7, mat="accent", trim=False, mullions=0)
    # south wall: three windows + east door with gabled hood on posts
    for t in (0.72, 0.5, 0.3):
        B.rect(s[0], s[1], t, 0.92, 1.05, 2.55, mat="accent", mullions=0)
    B.door(s[0], s[1], 0.12, w=0.95, h0=0.12, h1=2.3, transom=False)
    B.steps(s[0], s[1], 0.12, w=1.4, top=0.22, n=2)
    hx = XM - 0.12*(XM-X0)
    for dx in (-1.05, 1.05):
        B.column(hx+dx, Y0-1.55, 0, 2.55, r=0.09, square=True)
    B.gable(hx-1.35, hx+1.35, Y0-1.85, Y0+0.05, 2.62, 3.25, axis="y",
            mat="roof", over=0.12, gable_mat="wall")
    # east block: vault north portion (concrete trim), addition south
    VY = 0.55  # vault/addition split
    eb = {"north": ([XM, Y1], [X1, Y1]), "east": ([X1, Y1], [X1, Y0]),
          "south": ([X1, Y0], [XM, Y0])}
    for a, bb in eb.values():
        B.wall(a, bb, 2.75, "trim")
    # addition siding band south/east lower (pressed board, white)
    B.strip(eb["south"][0], eb["south"][1], 0, 2.75, "wall", 0.04)
    seg = ([X1, VY], [X1, Y0]); B.strip(seg[0], seg[1], 0, 2.75, "wall", 0.04)
    # slight shed roof over east block, green steel
    g.quad("roof", P([XM-0.2, Y1+0.35], 2.92), P([X1+0.4, Y1+0.35], 2.78),
           P([X1+0.4, Y0-0.35], 2.78), P([XM-0.2, Y0-0.35], 2.92),
           u=3, v=3, normal=[0, 1, 0])
    # vault small patterned window centered on its east wall; pads north
    B.rect(eb["east"][0], eb["east"][1], 0.28, 0.55, 1.55, 2.15, mat="accent", mullions=1)
    for i in range(3):
        x = XM + 0.8 + i*1.6
        B.box("trim", x-0.28, x+0.28, Y1, Y1+0.3, 0, 0.5)
        B.box("trim", x-0.2, x+0.2, Y1, Y1+0.24, 2.35, 2.75)
    # addition sliders east + south (small, high; photos pp.31-32)
    B.rect(eb["east"][0], eb["east"][1], 0.78, 0.85, 1.6, 2.25, mat="accent", mullions=1)
    B.rect(eb["south"][0], eb["south"][1], 0.5, 0.95, 1.55, 2.2, mat="accent", mullions=1)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Huntley Project Office", GERS, B,
        [0.90, 0.89, 0.84, 1], [0.16, 0.42, 0.34, 1], [0.14, 0.18, 0.18, 1],
        EAVE, PEAK,
        "Manual bespoke from S7+Text-PDF photos pp.28-32, plan p.25 viewed (Photos PDF placeholder). White drop siding, green steel hip roof, screened cutaway porch south half of west facade, 4 north windows, south door+hood, concrete vault + 1980s addition east under shed roof. Eave 3.1/peak 5.0m photo proportion. Dimension conflict flagged: text main 36x28ft vs plan/footprint 45ft total; model follows footprint 13.71x7.35m. No generator, no photo textures.",
        texture="clapboard")

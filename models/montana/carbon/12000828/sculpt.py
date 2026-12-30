#!/usr/bin/env python3
"""MANUAL bespoke model: Montana, Wyoming & Southern Railroad Depot (12000828), Belfry.
Read Section 7 (.cache-nrhp-text/12000828.txt) + viewed Photos PDF pp.1
(historic south, eyebrow dormers),3 (1931 corner),6-7 (south),10 (west),
12 (extension) (sheet pp.1-12 of 24; cache-first, no NPS fetch).
No generic generator, no photo textures.
Evidence: 1906 one-story Craftsman, 114x40ft rectangular plan, hip roof
rolled asphalt, wood-shingle walls (diamond frieze / octagon upper / square
butt lower), sandstone ashlar foundation, gable dormers installed over
original eyebrow dormers central each roof quadrant, overhanging eaves
scrolled rafters/beveled soffits, oriental brackets, water table, belt
course, corner boards, four interior brick chimneys; south windows grouped
by interior division, tripled windows separated by entries, freight double
doors west end, single paneled doors + multi-lite transoms, boarded windows;
east living quarters + north extension (hip roof replacing shed, full-height
sandstone foundation/daylight basement), tripled 35-lite east, shed porch;
extension east/north/west casement ribbons, basement entries; north single/
paired 30/1 windows + entry west of center; west ticket office projecting
south of center, paired windows, flanking entries, baggage double doors north.
Footprint: Overture L-shape matches: main x[-18.6,15.9]=34.5m (114ft) by
y[-8.6,6.2]=14.8m (text 40ft=12.2m, depth oversized incl eaves, flagged),
extension x[7.2,15.8] y[6.3,13.2]. Eave 3.7m, ridge 6.3m photo proportion;
Overture height none/area-default rejected. Green trim from color photos:
accent=green bands/frames, trim=boarded panels/foundation (4-material limit).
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
 {'gersId':'15f8c1db-1f0b-4f1a-8059-8caa656e1fa5','version':1,
  'outline':[[-109.010704,45.143239],[-109.010703,45.143105],[-109.010265,45.143106],[-109.010266,45.143302],[-109.010376,45.143302],[-109.010376,45.14324],[-109.010704,45.143239]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "12000828", "15f8c1db-1f0b-4f1a-8059-8caa656e1fa5"
EAVE, RIDGE = 3.7, 6.3
MAIN = [[-18.6, -8.6], [15.9, -8.6], [15.9, 6.2], [-18.6, 6.2]]
EXT = [[7.2, 6.2], [15.8, 6.2], [15.8, 13.2], [7.2, 13.2]]

def banded_wall(B, a, b, h=EAVE, h0=0.65):
    B.wall(a, b, h, "wall", h0, 0.0)
    B.strip(a, b, h0, h0+0.18, "accent", 0.07)                  # water table
    B.strip(a, b, 2.95, 3.12, "accent", 0.07)                   # belt course
    B.strip(a, b, h-0.42, h-0.05, "accent", 0.09)               # diamond-shingle frieze
    n, L = B.outward(a, b)
    for i in range(max(2, int(L/0.55))):                        # diamond pattern ticks
        B.disc(a, b, (i+0.5)/max(2, int(L/0.55)), 0.20, h-0.24, "trim", 0.11, seg=4)

def triple(B, a, b, t, boarded=False):
    n, L = B.outward(a, b)
    B.strip(a, b, 1.02, 1.16, "accent", 0.09) if False else None
    for k in (-1, 0, 1):
        tt = t + k*1.08/L
        B.rect(a, b, tt, 0.95, 1.18, 2.88, mat="roof" if boarded else "wall", mullions=1)
        if boarded:
            B.rect(a, b, tt, 0.95, 2.30, 2.88, mat="accent", trim=False, mullions=0)

def dormer(B, cx, side):
    """Gable dormer over original eyebrow, on south/north roof slope."""
    y = -6.4 if side < 0 else 4.0
    B.box("wall", cx-1.7, cx+1.7, y-0.9, y+0.9, 4.35, 5.45)
    B.gable(cx-1.7, cx+1.7, y-0.9, y+0.9, 5.45, 6.15, axis="y", mat="roof", over=0.22, gable_mat="wall")
    face = ([cx-1.7, y+side*0.9], [cx+1.7, y+side*0.9]) if side > 0 else ([cx+1.7, y+side*0.9], [cx-1.7, y+side*0.9])
    B.rect(face[0], face[1], 0.5, 1.5, 4.55, 5.30, mat="wall", mullions=2)

def build():
    pts, _b = footprint(GERS)
    B = Builder(MAIN); g = B.g
    south, east, north, west = (MAIN[0], MAIN[1]), (MAIN[1], MAIN[2]), (MAIN[2], MAIN[3]), (MAIN[3], MAIN[0])
    B.box("trim", -18.75, 16.05, -8.75, 6.35, 0.0, 0.68)        # sandstone foundation
    for a, b in (south, east, west):
        banded_wall(B, a, b)
    banded_wall(B, [7.2, 6.2], [-18.6, 6.2])                    # north, west of extension
    for cx, cy in MAIN:                                         # corner boards
        B.box("accent", cx-0.11, cx+0.11, cy-0.11, cy+0.11, 0.65, EAVE-0.4)
    B.hip(-18.6, 15.9, -8.6, 6.2, EAVE, RIDGE, 5.6, mat="roof", over=0.85)
    for i in range(16):                                         # eave brackets/rafter tails S+N
        x = -17.2 + i*2.2
        B.box("trim", x-0.07, x+0.07, -9.45, -8.55, EAVE-0.42, EAVE-0.10)
        B.box("trim", x-0.07, x+0.07, 6.15, 7.05, EAVE-0.42, EAVE-0.10)
    for cx in (-12.0, -4.0, 4.0, 12.0):                         # four brick chimneys
        B.chimney(cx, -1.2, RIDGE-0.5, RIDGE+0.85, w=0.72)
    dormer(B, -9.0, -1); dormer(B, 7.0, -1); dormer(B, -9.0, 1); dormer(B, 2.0, 1)
    # south facade: tripled windows by division, entries between, freight doors west
    for cx, boarded in ((-13.5, True), (-4.5, False), (3.5, True), (11.5, False)):
        triple(B, south[0], south[1], (cx+18.6)/34.5, boarded)
    B.door(south[0], south[1], ( -17.2+18.6)/34.5, w=1.7, h0=0.68, h1=2.95, double=True, transom=False)
    for cx in (-9.0, -0.5, 7.5, 14.6):
        B.door(south[0], south[1], (cx+18.6)/34.5, w=0.95, h0=0.68, h1=2.72, transom=True)
    B.strip(south[0], south[1], 1.02, 1.16, "accent", 0.085)    # continuous sill
    B.strip(south[0], south[1], 2.90, 3.02, "accent", 0.085)    # continuous lintel
    # north facade: paired/single windows + entry west of center
    for cx in (-15.5, -11.0, -2.0, 2.5):
        B.rect(north[0], north[1], (15.9-cx)/34.5, 1.7, 1.18, 2.88, mat="wall", mullions=1)
    B.door(north[0], north[1], (15.9+6.5)/34.5, w=0.95, h0=0.68, h1=2.72, transom=True)
    # west end: ticket-office bay south of center, baggage doors north, entries
    B.box("wall", -19.35, -18.55, -3.4, 0.2, 0.65, 3.35)
    B.box("roof", -19.5, -18.4, -3.6, 0.4, 3.35, 3.58)
    B.rect([-19.35, 0.2], [-19.35, -3.4], 0.5, 2.2, 1.25, 2.95, mat="trim", mullions=1)
    B.door(west[0], west[1], 0.82, w=1.65, h0=0.68, h1=2.95, double=True, transom=False)
    B.door(west[0], west[1], 0.08, w=0.95, h0=0.68, h1=2.72, transom=True)
    # east end: triple 35-lite center, entries N+S, shed porch over south entry
    triple(B, east[0], east[1], 0.5)
    B.door(east[0], east[1], 0.16, w=0.95, h0=0.68, h1=2.72, transom=True)
    B.door(east[0], east[1], 0.84, w=0.95, h0=0.68, h1=2.72, transom=True)
    B.roof_quad("roof", ([15.95, -7.6], 3.25), ([15.95, -4.6], 3.25),
                ([17.6, -4.6], 2.75), ([17.6, -7.6], 2.75))
    B.column(17.45, -7.35, 0.1, 2.78, r=0.08, mat="accent")
    B.column(17.45, -4.85, 0.1, 2.78, r=0.08, mat="accent")
    # --- north extension: full-height sandstone basement, hip roof ---
    B.box("trim", 7.05, 15.95, 6.05, 13.35, 0.0, 1.75)
    ext_s, ext_e, ext_n, ext_w = (EXT[0], EXT[1]), (EXT[1], EXT[2]), (EXT[2], EXT[3]), (EXT[3], EXT[0])
    for a, b in (ext_e, ext_n, ext_w):
        banded_wall(B, a, b, h=5.05, h0=1.75)
    B.hip(7.2, 15.8, 6.2, 13.2, 5.05, 6.45, 2.6, mat="roof", over=0.65)
    for t in (0.22, 0.5, 0.78):                                 # east extension windows
        B.rect(ext_e[0], ext_e[1], t, 0.95, 2.35, 4.15, mat="wall")
    B.door(ext_e[0], ext_e[1], 0.93, w=0.9, h0=1.78, h1=3.95, transom=False)
    triple(B, ext_n[0], ext_n[1], 0.38)                         # north triple casement
    B.rect(ext_n[0], ext_n[1], 0.78, 0.95, 2.5, 4.1, mat="wall")
    B.door(ext_n[0], ext_n[1], 0.62, w=0.9, h0=0.15, h1=1.65, transom=False)  # basement entry
    B.rect(ext_n[0], ext_n[1], 0.30, 1.5, 0.55, 1.45, mat="trim", mullions=1)  # basement windows
    for i in range(5):                                          # west ribbon of five casements
        B.rect(ext_w[0], ext_w[1], 0.16+i*0.17, 0.82, 3.15, 4.45, mat="wall")
    B.door(ext_w[0], ext_w[1], 0.06, w=0.9, h0=1.78, h1=3.95, transom=True)
    return B

def main():
    B = build()
    write_model(REF, "Montana, Wyoming and Southern Railroad Depot", GERS, B,
                wall=[0.36, 0.24, 0.17, 1], roof=[0.30, 0.26, 0.22, 1],
                accent=[0.16, 0.42, 0.36, 1], eave=EAVE, total=RIDGE+0.85,
                note="Manual model from nomination Section 7 + Photos pp.1,3,6,7,10,12; "
                     "114ft main block hip roof eave 3.7m ridge 6.3m, gable dormers "
                     "over original eyebrows, north extension daylight basement; "
                     "Overture depth 14.8m vs text 40ft flagged.",
                texture="clapboard")

if __name__ == "__main__":
    main()

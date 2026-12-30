#!/usr/bin/env python3
"""MANUAL bespoke: Warila Boarding House and Sauna (85003382), 1903.
Read S7 + Photos pp.1,3,5,7,9,11,13 (captions even).
Evidence: main house 1.5-story wood frame, high uncoursed stone foundation
w/ daylight basement, cross-axial plan, gable roof forming two-story bays
on north/west/south, red asphalt shingles, narrow lap siding, capitaled
corner boards, wide fascia between floors, flared wall, imbricated gable
ends w/ return eaves + spindle/scroll vergeboards, 1/1 sash, square north
bay, half-hex south bay, front+south bay fixed panes w/ beveled transoms
flanked by narrow sash, paired gable windows, ornamented porches at NW+SW
corners (turned columns/balustrades, spindle half-circles, lattice aprons;
SW porch two entries, NW porch basement stair only). Sauna south behind
house: hipped roof, shiplap, stone foundation, gable dormer over central
entry w/ 2/2 window, large brick chimney centre, flanking 2/2 windows,
rear shed coal addition. Carriage house rear lot NOT modeled.
FOOTPRINT FLAG: Overture L-polygon 17.3x20.4m merges house+sauna (+likely
carriage/yard SE); house modeled in NW portion, sauna SE, split inferred
from photos pp.1/3. Heights: house eave 5.2 ridge 8.05 (manifest total
kept), sauna eave 3.3 ridge 5.0 by photo proportion.
Plan x east, y north. House x -8.9..0.4, y -1.2..10.4 (west front).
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
 {'gersId':'2c558c2d-a17e-4245-ad8b-eb477e122a50','version':1,
  'outline':[[-109.244791,45.18773],[-109.24479,45.187613],[-109.244734,45.187613],[-109.244734,45.187545],[-109.244571,45.187545],[-109.244572,45.187696],[-109.2446758,45.1876957],[-109.244676,45.18773],[-109.244791,45.18773]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "85003382", "2c558c2d-a17e-4245-ad8b-eb477e122a50"
EAVE, RIDGE = 5.2, 8.05

def build():
    pts, b = footprint(GERS); B = Builder(pts); B.c = (-4.2, 4.6); g = B.g
    HX0, HX1, HY0, HY1 = -8.9, 0.4, -1.2, 10.4
    front = ([HX0, HY0], [HX0, HY1]); rear = ([HX1, HY1], [HX1, HY0])
    north = ([HX0, HY1], [HX1, HY1]); south = ([HX1, HY0], [HX0, HY0])
    for seg in (front, rear, north, south):
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 1.05, "accent", 0.07)   # uncoursed stone
        B.strip(seg[0], seg[1], 1.05, 1.22, "trim", 0.10)  # water table
        B.strip(seg[0], seg[1], 3.55, 3.85, "trim", 0.09)  # wide fascia band
    for (x, y) in [(HX0, HY0), (HX0, HY1), (HX1, HY0), (HX1, HY1)]:
        B.box("trim", x - 0.14, x + 0.14, y - 0.14, y + 0.14, 1.0, EAVE)  # corner boards
    # basement daylight windows N/W/S
    for t in (0.3, 0.7):
        B.rect(north[0], north[1], t, 0.8, 0.25, 0.85, mullions=0)
        B.rect(south[0], south[1], t, 0.8, 0.25, 0.85, mullions=0)
    # main roof: ridge E-W + cross gables W (front bay), N, S bays, red shingles
    B.gable(HX0, HX1, HY0, HY1, EAVE, RIDGE, axis="x", over=0.42)
    # west front gable bay: projecting wall + gable roof ridge E-W
    wy0, wy1 = 2.9, 6.3
    B.wall([HX0 - 0.55, wy0], [HX0 - 0.55, wy1], EAVE, "wall", 1.0, 0)
    B.strip([HX0 - 0.55, wy0], [HX0 - 0.55, wy1], 0, 1.05, "accent", 0.07)
    for seg in (S_ := ([HX0, wy0], [HX0 - 0.55, wy0]), ([HX0 - 0.55, wy1], [HX0, wy1])):
        B.wall(seg[0], seg[1], EAVE, "wall", 1.0, 0)
    B.gable(HX0 - 0.55, -3.4, wy0, wy1, EAVE, 7.55, axis="x", over=0.38)
    # north square bay + south half-hex bay (1-story bay + 2-story gable above)
    B.box("wall", -6.4, -3.2, HY1, HY1 + 0.85, 1.0, 3.9)
    B.box("accent", -6.45, -3.15, HY1, HY1 + 0.9, 0, 1.05)
    B.gable(-6.4, -3.2, HY1 - 2.6, HY1 + 0.85, EAVE, 7.7, axis="y", over=0.38)
    hex_cx, hex_cy = -4.8, HY0
    hex_pts = [[hex_cx - 1.7, hex_cy], [hex_cx - 1.15, hex_cy - 1.05],
               [hex_cx + 1.15, hex_cy - 1.05], [hex_cx + 1.7, hex_cy]]
    for i in range(3):
        B.wall(hex_pts[i], hex_pts[i + 1], 3.9, "wall", 1.0, 0)
        B.strip(hex_pts[i], hex_pts[i + 1], 0, 1.05, "accent", 0.07)
        B.roof_quad("roof", (hex_pts[i], 3.95), (hex_pts[i + 1], 3.95),
                    ([hex_cx, hex_cy + 0.4], 4.55), ([hex_cx, hex_cy + 0.4], 4.55))
    B.gable(-6.5, -3.1, HY0 - 0.2, 2.6, EAVE, 7.7, axis="y", over=0.38)
    # imbricated gable ends: trim inset triangles + vergeboard strips + discs
    def gable_trim(seg, apex_t, base_h, apex_h):
        B.poly(seg[0], seg[1], apex_t, 2.2,
               [(-.5, base_h), (.5, base_h), (0, apex_h)], "trim", 0.06)
        B.disc(seg[0], seg[1], apex_t, 0.42, base_h + 0.55, "accent", 0.10, seg=10)
    gable_trim(([HX0 - 0.55, wy0], [HX0 - 0.55, wy1]), 0.5, EAVE + 0.05, 7.45)
    gable_trim(([-6.4, HY1 + 0.85], [-3.2, HY1 + 0.85]), 0.5, EAVE + 0.05, 7.6)
    gable_trim(([-3.1, HY0 - 0.2], [-6.5, HY0 - 0.2]), 0.5, EAVE + 0.05, 7.6)
    # paired 1/1 windows in gable ends
    for seg, t in (([HX0 - 0.55, wy0], [HX0 - 0.55, wy1]),):
        pass
    wbay = ([HX0 - 0.55, wy0], [HX0 - 0.55, wy1])
    for t in (0.36, 0.64):
        B.rect(wbay[0], wbay[1], t, 0.72, 4.15, 5.75, mullions=0)
    nbay = ([-6.4, HY1 + 0.85], [-3.2, HY1 + 0.85])
    for t in (0.36, 0.64):
        B.rect(nbay[0], nbay[1], t, 0.72, 4.15, 5.75, mullions=0)
    sbay_top = ([-3.1, HY0 - 0.2], [-6.5, HY0 - 0.2])
    for t in (0.36, 0.64):
        B.rect(sbay_top[0], sbay_top[1], t, 0.72, 4.15, 5.75, mullions=0)
    # bay first-floor: central fixed pane + beveled transom, narrow sash flanks
    def bay_window(seg):
        B.rect(seg[0], seg[1], 0.5, 1.25, 1.55, 3.25, mullions=0)
        B.poly(seg[0], seg[1], 0.5, 1.25, [(-.5, 3.3), (.5, 3.3), (.5, 3.68), (-.5, 3.68)], "trim", 0.09)
        for t in (0.14, 0.86):
            B.rect(seg[0], seg[1], t, 0.55, 1.55, 3.25, mullions=0)
    bay_window(wbay)
    B.rect([hex_cx + 1.15, hex_cy - 1.05], [hex_cx - 1.15, hex_cy - 1.05], 0.5, 1.05, 1.55, 3.25, mullions=0)
    B.rect(nbay[0], nbay[1], 0.5, 1.3, 1.55, 3.3, mullions=1)
    # other windows: front flanks, sides, rear (east, p.5: door + 13-light stair win)
    for t in (0.10, 0.90):
        B.rect(front[0], front[1], t, 0.9, 1.6, 3.3, mullions=0)
        B.rect(front[0], front[1], t, 0.85, 4.1, 5.5, mullions=0)
    for seg in (north, south):
        for t in (0.12, 0.88):
            B.rect(seg[0], seg[1], t, 0.9, 1.6, 3.3, mullions=0)
    B.door(rear[0], rear[1], 0.42, w=0.95, h0=1.05, h1=3.25, transom=False)
    B.rect(rear[0], rear[1], 0.42, 0.85, 3.95, 4.8, mullions=2)  # 13-light stair window
    for t in (0.14, 0.78):
        B.rect(rear[0], rear[1], t, 0.9, 1.6, 3.3, mullions=0)
        B.rect(rear[0], rear[1], t, 0.85, 4.1, 5.5, mullions=0)
    B.chimney(-2.2, 4.6, 6.4, 8.45, w=0.65, mat="accent")
    # NW + SW corner porches: turned columns, balustrade, lattice apron, hip-ish roof
    def porch(y0, y1, doors):
        px = HX0 - 1.85
        B.roof_quad("roof", ([px - 0.2, y0 - 0.2], 3.72), ([px - 0.2, y1 + 0.2], 3.72),
                    ([HX0, y1 + 0.2], 4.12), ([HX0, y0 - 0.2], 4.12))
        pf = ([px, y0], [px, y1])
        B.strip(pf[0], pf[1], 3.42, 3.72, "trim", 0.05)     # frieze w/ spindle band
        for i in range(9):
            B.disc(pf[0], pf[1], (i + 0.5) / 9, 0.20, 3.57, "accent", 0.09, seg=8)
        B.strip(pf[0], pf[1], 1.75, 2.35, "trim", 0.03)     # balustrade band
        B.strip(pf[0], pf[1], 0.55, 1.35, "trim", 0.03)     # lattice apron
        for y in (y0 + 0.15, (y0 + y1) / 2, y1 - 0.15):
            B.column(px, y, 1.35, 3.5, r=0.115)
        B.box("trim", px - 0.15, HX0, y0, y1, 1.22, 1.38)   # deck
        for yy in (y0, y1):  # side balustrade returns
            side = ([px, yy], [HX0, yy]); B.c = (px + 1, (y0 + y1) / 2)
            B.strip(side[0], side[1], 1.75, 2.35, "trim", 0.03); B.c = (-4.2, 4.6)
        B.steps(pf[0], pf[1], 0.5, w=1.5, top=1.3, n=4)
        if doors:
            B.door(front[0], front[1], (y0 + 0.8 - HY0) / (HY1 - HY0), w=0.95,
                   h0=1.38, h1=3.45, transom=False)
    porch(HY1 - 3.1, HY1 - 0.15, doors=False)   # NW: basement stair only
    porch(HY0 + 0.15, HY0 + 3.1, doors=True)    # SW: entries
    B.door(south[0], south[1], 0.93, w=0.95, h0=1.38, h1=3.45, transom=False)
    # ---- sauna, SE of house, west entry facing path (pp.1,3,13) ----
    B.c = (3.6, -6.5)
    SX0, SX1, SY0, SY1 = -0.5, 7.8, -9.8, -3.2
    sfront = ([SX0, SY0], [SX0, SY1]); srear = ([SX1, SY1], [SX1, SY0])
    snorth = ([SX0, SY1], [SX1, SY1]); ssouth = ([SX1, SY0], [SX0, SY0])
    for seg in (sfront, srear, snorth, ssouth):
        B.wall(seg[0], seg[1], 3.3, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.6, "accent", 0.07)
        B.strip(seg[0], seg[1], 2.95, 3.18, "trim", 0.08)  # fascia
    B.hip(SX0, SX1, SY0, SY1, 3.3, 5.0, inset=2.6, mat="accent", over=0.4)  # asphalt, not red
    # gable dormer over central entry, 2/2 window
    dy0, dy1 = -7.45, -5.55
    B.wall([SX0 - 0.35, dy0], [SX0 - 0.35, dy1], 4.55, "wall", 3.15, 0)
    for seg in (([SX0, dy0], [SX0 - 0.35, dy0]), ([SX0 - 0.35, dy1], [SX0, dy1])):
        B.wall(seg[0], seg[1], 4.55, "wall", 3.15, 0)
    B.gable(SX0 - 0.35, 1.6, dy0, dy1, 4.55, 5.45, axis="x", mat="accent", over=0.3)
    B.rect([SX0 - 0.35, dy0], [SX0 - 0.35, dy1], 0.5, 0.8, 3.55, 4.45, mullions=1)
    B.door(sfront[0], sfront[1], 0.5, w=1.0, h0=0.35, h1=2.55, transom=False)
    B.steps(sfront[0], sfront[1], 0.5, w=1.6, top=0.35, n=2)
    for t in (0.18, 0.82):  # original 2/2 flanking (later aluminum noted)
        B.rect(sfront[0], sfront[1], t, 1.0, 1.15, 2.65, mullions=1)
    for seg in (snorth, ssouth):
        for t in (0.25, 0.62):
            B.rect(seg[0], seg[1], t, 0.95, 1.15, 2.65, mullions=1)
    B.rect(srear[0], srear[1], 0.5, 0.95, 1.15, 2.65, mullions=1)
    B.chimney(3.65, -6.5, 4.2, 6.1, w=1.05, mat="accent")  # furnace chimney
    # rear shed coal addition, east
    B.box("wall", SX1, SX1 + 1.7, -8.6, -4.4, 0, 2.3)
    B.roof_quad("roof", ([SX1, -8.8], 2.95), ([SX1, -4.2], 2.95),
                ([SX1 + 1.9, -4.2], 2.35), ([SX1 + 1.9, -8.8], 2.35))
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Warila Boarding House and Sauna", GERS, B,
                [0.82, 0.80, 0.74, 1], [0.55, 0.22, 0.16, 1], [0.30, 0.33, 0.36, 1],
                EAVE, RIDGE,
                "Manual bespoke from S7+Photos pp.1,3,5,7,9,11,13 viewed. House "
                "cross-axial gables N/W/S, red roof, stone foundation, imbricated "
                "gables, NW/SW porches; sauna hip roof+dormer+chimney SE. "
                "Carriage house excluded. Footprint merges house+sauna(+SE "
                "yard/carriage), split inferred, flagged. No generator, no "
                "photo textures.", texture="clapboard")

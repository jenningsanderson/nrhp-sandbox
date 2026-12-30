#!/usr/bin/env python3
"""MANUAL bespoke: Waggener & Campbell Funeral Home (94000919), Kalispell, 1913.
Read S7 + Photos pp.1,3,5,7,9,11 (captions 2,4,6,8,10,12).
Evidence: two-story brick, 37x50ft (11.3x15.2m, S7 newspaper quote),
three-bay commercial front, corbeled bricks below cornice, corbeled brick
chimney, four rows header bricks above/below double-hung windows, very
little ornamentation, storefront display windows modified post-WWII.
Photo p.1 (NW): front 3 bays (single/paired/single upper), storefronts +
corner door, east side 3 upper windows, 1-story dark addition/garage wing
attached at east front. P.3 (NE): east side long, sidewalk. P.5 (SE):
front + west side, blade sign at corner. P.7/9/11: rear concrete-block
lean-to, rear door, fire-escape balcony/stair.
FOOTPRINT FLAG (MAJOR): Overture polygon 49x43m is a merged block complex,
not the 11.3x15.2m funeral home. Model is the funeral home only (plus its
attached dark east wing from photos), front along the polygon's north
frontage in its western third, grid-rotated ~14deg like the polygon edges;
exact placement within the merged polygon is inferred, flagged.
Parapet 8.2m = Overture height 8.19m. Local: u east along front, v south.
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
 {'gersId':'f7734276-1175-4723-9594-1310f144b370','version':2,
  'outline':[[-114.3162716,48.1961915],[-114.3168158,48.1961007],[-114.3167374,48.1958738],[-114.3167105,48.1958016],[-114.3165993,48.19582],[-114.3166168,48.195867],[-114.3163175,48.1959165],[-114.3163052,48.1958835],[-114.3162182,48.1958979],[-114.3162344,48.1959413],[-114.3161503,48.1959552],[-114.31623,48.1961726],[-114.3162716,48.1961915]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "94000919", "f7734276-1175-4723-9594-1310f144b370"
EU = (0.971, 0.239); EV = (0.239, -0.971); ORIGIN = (-19.0, 8.5)  # front-west corner
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
YAW = math.atan2(-EU[1], EU[0])

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    c = T(5.65, 7.6); B.c = (c[0], c[1])
    def W(seg, h, mat="wall", h0=0.0, off=0.0):
        B.wall(T(seg[0], seg[1]), T(seg[2], seg[3]), h, mat, h0, off)
    def R(seg, t, w, h0, h1, mat="accent", trim=True, mull=0):
        B.rect(T(seg[0], seg[1]), T(seg[2], seg[3]), t, w, h0, h1, mat=mat, trim=trim, mullions=mull)
    def D(seg, t, w=1.1, h0=0.15, h1=2.9):
        B.door(T(seg[0], seg[1]), T(seg[2], seg[3]), t, w=w, h0=h0, h1=h1, transom=True)
    def BOX(u0, u1, v0, v1, h0, h1, mat="wall"):
        cc = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [cc[0], (h0+h1)/2, -cc[1]], [u1-u0, h1-h0, v1-v0], yaw=YAW)
    def QUAD(p, mat="roof"):
        B.roof_quad(mat, (T(p[0][0], p[0][1]), p[0][2]), (T(p[1][0], p[1][1]), p[1][2]),
                    (T(p[2][0], p[2][1]), p[2][2]), (T(p[3][0], p[3][1]), p[3][2]))

    PAR = 8.2
    F = (0, 0, 11.3, 0); E = (11.3, 0, 11.3, 15.2); S = (11.3, 15.2, 0, 15.2); Wd = (0, 15.2, 0, 0)
    for seg in (F, E, S, Wd):
        W(seg, PAR); W(seg, 0.5, "trim", 0, 0.05)
        W(seg, 4.35, "wall", 4.1, 0.09)                    # floor band
        # corbeled cornice: stepped strips + dentil row
        W(seg, 7.75, "wall", 7.5, 0.14); W(seg, PAR, "wall", 7.75, 0.24)
    for seg, n in [(F, 26), (E, 34), (Wd, 34), (S, 26)]:
        for i in range(n):
            R(seg, (i+0.5)/n, 0.2, 7.78, 8.05, mat="accent", trim=False)
    QUAD([(0.3, 0.3, 7.85), (11.0, 0.3, 7.85), (11.0, 14.9, 7.85), (0.3, 14.9, 7.85)])  # flat roof
    def header(seg, t, w, h):
        R(seg, t, w+0.3, h, h+0.28, mat="wall", trim=False)  # header-brick rows
    # front (north, 2nd St): upper single/paired/single, header rows above/below
    for u in (1.9, 5.05, 6.25, 9.4):
        t = u/11.3
        R(F, t, 1.05, 5.0, 7.05); header(F, t, 1.05, 7.12); header(F, t, 1.05, 4.62)
    # front ground: storefront display windows + corner door (east)
    for u in (1.9, 5.65):
        R(F, u/11.3, 2.6, 0.7, 3.5, mull=2)
        R(F, u/11.3, 2.6, 3.55, 3.95, mat="accent", trim=False, mull=3)  # transom band
    D(F, 9.4/11.3, w=1.3)
    R(F, 0.5, 10.6, 4.0, 4.12, mat="trim", trim=False)     # storefront cornice line
    # blade sign at NE corner, no lettering (photos p.1/p.5)
    BOX(11.15, 11.45, -1.15, -0.15, 3.6, 4.7, "accent")
    BOX(11.22, 11.38, -0.3, 0.0, 4.55, 4.7, "accent")
    # east side: 3 upper windows; ground behind addition mostly, 1 rear window
    for v in (3.0, 7.6, 12.2):
        R(E, v/15.2, 1.05, 5.0, 7.05); header(E, v/15.2, 1.05, 7.12)
    R(E, 12.2/15.2, 1.1, 1.0, 3.2)
    D(E, 9.6/15.2, w=1.0, h1=2.6)
    # west side (photo p.5): 3 upper, 2 ground + door
    for v in (3.0, 7.6, 12.2):
        R(Wd, 1-v/15.2, 1.05, 5.0, 7.05); header(Wd, 1-v/15.2, 1.05, 7.12)
    for v in (4.5, 11.0):
        R(Wd, 1-v/15.2, 1.4, 0.9, 3.3, mull=1)
    D(Wd, 1-7.6/15.2, w=1.0, h1=2.7)
    # rear (south): 3 upper, door + windows, concrete lean-to, fire escape
    for u in (2.2, 5.65, 9.1):
        R(S, 1-u/11.3, 1.05, 5.0, 7.0)
    D(S, 1-8.6/11.3, w=1.0, h1=2.6)
    R(S, 1-3.2/11.3, 1.2, 1.0, 3.1)
    BOX(1.2, 6.4, 15.2, 17.0, 0, 2.75, "trim")             # concrete-block lean-to (p.7)
    BOX(1.05, 6.55, 15.1, 17.15, 2.75, 2.92, "roof")
    R((1.2, 17.0, 6.4, 17.0), 0.5, 1.6, 0.9, 2.3, mull=1)
    BOX(7.6, 10.2, 15.2, 16.3, 4.55, 4.7, "accent")        # fire-escape balcony (p.9/11)
    for i in range(8):  # stair descending west along rear wall
        BOX(7.4-i*0.34, 7.72-i*0.34, 15.9, 16.3, 4.3-i*0.52, 4.42-i*0.52, "accent")
    # corbeled brick chimney near rear
    BOX(4.9, 5.75, 12.4, 13.25, 7.6, 9.05, "wall")
    BOX(4.78, 5.87, 12.28, 13.37, 8.72, 9.05, "wall")
    # attached 1-story dark addition/garage wing, east front (photo p.1)
    A = {"N": (11.3, 0.6, 17.6, 0.6), "E": (17.6, 0.6, 17.6, 7.8), "S": (17.6, 7.8, 11.3, 7.8)}
    for seg in A.values():
        W(seg, 3.55, "accent"); W(seg, 0.45, "wall", 0, 0.04)
    QUAD([(11.15, 0.45, 3.62), (17.75, 0.45, 3.62), (17.75, 7.95, 3.62), (11.15, 7.95, 3.62)])
    W(A["N"], 3.85, "accent", 3.55, 0.18)                  # deep fascia
    D(A["N"], 0.22, w=1.0, h1=2.4)
    for t in (0.52, 0.72):
        R(A["N"], t, 1.5, 1.25, 2.6, mull=1)
    R(A["E"], 0.5, 3.4, 0.25, 2.9, mat="accent", trim=True, mull=2)  # garage door panel
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Waggener & Campbell Funeral Home", GERS, B,
        [0.48, 0.30, 0.24, 1], [0.34, 0.33, 0.32, 1], [0.15, 0.18, 0.22, 1], 8.2, 9.05,
        "Manual bespoke from S7+Photos pp.1,3,5,7,9,11 viewed. 37x50ft 2-story brick, three-bay "
        "front single/paired/single upper, storefronts, corbeled cornice+chimney, header-brick "
        "rows, blade sign without lettering, rear lean-to/fire escape, attached dark 1-story east "
        "wing. Parapet 8.2m=Overture height, chimney 9.05m. FOOTPRINT MISMATCH MAJOR: Overture "
        "polygon 49x43m merged block complex; funeral home only, front on north frontage western "
        "third, placement inferred. No generator, no photo textures.",
        texture="brick")

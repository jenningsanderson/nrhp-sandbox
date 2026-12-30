#!/usr/bin/env python3
"""MANUAL bespoke: Vance Lodge (94001505), Polebridge, 1920.
Read S7 + Photos pp.1,13,15,17 (captions 2,14,16,18; outbuildings pp.3-11
viewed and excluded). Evidence: two-story square-notched log main mass,
gable roof, broad gables/shingled gable ends/exposed rafter tails/multi-pane
windows, T-form with gabled single-story wing, kitchen projecting to rear.
Photo p.1 (east side): main gable end left, 2 tall ground + 2 small upper
windows; 1-story wing to the north with metal roof slope to east, double +
single window, chimney. P.13 (south): long eave side, metal roof, chimney,
door centre, 2 ground windows, 1 wide upper window. P.15 (west): gable end
2+2 windows, log corner notching, lean-to porch to south-west.
FOOTPRINT FLAG (MAJOR): Overture polygon is a 7.36x4.72m rectangle rotated
~44deg, far smaller than the T-form lodge and not cardinal like the lodge
in every caption; confidence low. It cannot be the whole lodge (possibly an
outbuilding/part). Model is the evidence form, cardinal, centred on the
footprint centroid; Overture ML height 2.68m likewise rejected for a
2-story lodge (eave 5.3m, ridge 7.7m by photo proportion, flagged).
Local: u east, v north. Main u -5.5..5.5, v -3.8..3.8; wing north-east.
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
 {'gersId':'003b6772-1e4d-462e-b28c-2ea560dd949b','version':2,
  'outline':[[-114.2897951,48.7786197],[-114.2898649,48.7786675],[-114.2899114,48.778638],[-114.2898416,48.7785902],[-114.2897951,48.7786197]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "94001505", "003b6772-1e4d-462e-b28c-2ea560dd949b"
EU, EV, ORIGIN = (1.0, 0.0), (0.0, 1.0), (0.0, 0.0)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
YAW = math.atan2(-EU[1], EU[0])

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g; B.c = (0.0, 1.5)
    def W(seg, h, mat="wall", h0=0.0, off=0.0):
        B.wall(T(seg[0], seg[1]), T(seg[2], seg[3]), h, mat, h0, off)
    def R(seg, t, w, h0, h1, mat="accent", trim=True, mull=1):
        B.rect(T(seg[0], seg[1]), T(seg[2], seg[3]), t, w, h0, h1, mat=mat, trim=trim, mullions=mull)
    def D(seg, t, w=1.0, h0=0.15, h1=2.3):
        B.door(T(seg[0], seg[1]), T(seg[2], seg[3]), t, w=w, h0=h0, h1=h1, transom=False)
    def BOX(u0, u1, v0, v1, h0, h1, mat="wall"):
        c = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, v1-v0], yaw=YAW)
    def QUAD(p, mat="roof"):
        B.roof_quad(mat, (T(p[0][0], p[0][1]), p[0][2]), (T(p[1][0], p[1][1]), p[1][2]),
                    (T(p[2][0], p[2][1]), p[2][2]), (T(p[3][0], p[3][1]), p[3][2]))
    def TRI(p, mat="wall"):
        g.triangle(mat, P(T(p[0][0], p[0][1]), p[0][2]), P(T(p[1][0], p[1][1]), p[1][2]),
                   P(T(p[2][0], p[2][1]), p[2][2]))

    EAVE, RIDGE = 5.3, 7.7
    main = {"S": (-5.5, -3.8, 5.5, -3.8), "N": (5.5, 3.8, -5.5, 3.8),
            "E": (5.5, -3.8, 5.5, 3.8), "W": (-5.5, 3.8, -5.5, -3.8)}
    for seg in main.values():
        W(seg, EAVE); W(seg, 0.45, "trim", 0, 0.05)          # concrete foundation
        W(seg, EAVE, "accent", EAVE-0.18, 0.06)              # eave shadow/log plate
    # main gable roof, ridge E-W, broad overhangs; shingled gable triangles
    QUAD([(-6.1, -4.5, EAVE), (6.1, -4.5, EAVE), (6.1, 0, RIDGE), (-6.1, 0, RIDGE)])
    QUAD([(6.1, 4.5, EAVE), (-6.1, 4.5, EAVE), (-6.1, 0, RIDGE), (6.1, 0, RIDGE)])
    for u in (-5.5, 5.5):
        TRI([(u, -3.8, EAVE), (u, 3.8, EAVE), (u, 0, RIDGE)], "accent")
    # exposed rafter tails under south/north eaves
    for i in range(15):
        u = -5.25 + i * 0.75
        for v in (-4.25, 4.25):
            BOX(u-0.05, u+0.05, v-0.3, v+0.3, EAVE-0.22, EAVE-0.08, "accent")
    # square-notched corner log ends, stacked, all main corners
    for (cu, cv) in [(-5.5, -3.8), (5.5, -3.8), (5.5, 3.8), (-5.5, 3.8)]:
        for i in range(9):
            h = 0.55 + i * 0.55
            BOX(cu-0.28, cu+0.28, cv-0.13, cv+0.13, h, h+0.24, "accent")
            BOX(cu-0.13, cu+0.13, cv-0.28, cv+0.28, h+0.27, h+0.51, "accent")
    # east gable (photo p.1): 2 tall ground, 2 small horizontal upper
    for t in (0.26, 0.74):
        R(main["E"], t, 1.05, 0.95, 2.75, mull=2)
        R(main["E"], t, 1.25, 3.95, 4.75, mull=2)
    # west gable (photo p.15): same 2+2
    for t in (0.26, 0.74):
        R(main["W"], t, 1.05, 0.95, 2.75, mull=2)
        R(main["W"], t, 1.25, 3.95, 4.75, mull=2)
    # south eave side (photo p.13): door centre, 2 ground, 1 wide upper
    D(main["S"], 0.5)
    for t in (0.2, 0.8):
        R(main["S"], t, 1.15, 0.95, 2.7, mull=2)
    R(main["S"], 0.56, 1.7, 4.15, 4.95, mull=2)
    B.steps(T(-5.5, -3.8), T(5.5, -3.8), 0.5, w=1.6, top=0.3, n=2)
    # north side, west of wing: 2 upper, 1 ground (inferred, labelled)
    R(main["N"], 0.78, 1.15, 0.95, 2.7, mull=2)
    for t in (0.68, 0.9):
        R(main["N"], t, 1.15, 3.95, 4.75, mull=2)
    # single-story wing to north-east (kitchen rear), east wall flush w/ main
    WE, WR = 2.9, 4.15
    wing = {"E": (5.5, 3.8, 5.5, 9.0), "N": (5.5, 9.0, 1.0, 9.0), "W": (1.0, 9.0, 1.0, 3.8)}
    for seg in wing.values():
        W(seg, WE); W(seg, 0.4, "trim", 0, 0.05)
    QUAD([(6.05, 3.6, WE), (6.05, 9.55, WE), (3.25, 9.55, WR), (3.25, 3.6, WR)])   # east slope
    QUAD([(0.45, 9.55, WE), (0.45, 3.6, WE), (3.25, 3.6, WR), (3.25, 9.55, WR)])   # west slope
    TRI([(1.0, 9.0, WE), (5.5, 9.0, WE), (3.25, 9.0, WR)])                          # north gable
    for i in range(5):  # wing corner notches
        h = 0.5 + i * 0.52
        for (cu, cv) in [(5.5, 9.0), (1.0, 9.0)]:
            BOX(cu-0.26, cu+0.26, cv-0.12, cv+0.12, h, h+0.22, "accent")
    R(wing["E"], 0.3, 1.9, 1.05, 2.55, mull=2)    # double window (p.1)
    R(wing["E"], 0.78, 1.0, 1.05, 2.55, mull=1)   # single window (p.1)
    R(wing["N"], 0.5, 1.0, 1.1, 2.4, mull=1)
    D(wing["W"], 0.35)
    R(wing["W"], 0.75, 1.0, 1.05, 2.5, mull=1)
    # lean-to porch on west face south portion (photo p.15 left): posts + shed roof
    for v in (-3.5, -2.0, -0.6):
        c = T(-7.25, v); B.column(c[0], c[1], 0, 2.5, r=0.09, mat="accent")
    QUAD([(-7.55, -3.9, 2.45), (-7.55, -0.2, 2.45), (-5.4, -0.2, 3.1), (-5.4, -3.9, 3.1)])
    BOX(-7.55, -7.4, -3.9, -0.2, 2.28, 2.45, "accent")
    # horizontal log-course shadow lines, east + south faces (render legibility)
    for i in range(8):
        h = 0.85 + i * 0.58
        W(main["E"], h+0.07, "accent", h, 0.03); W(main["S"], h+0.07, "accent", h, 0.03)
    # chimneys: main ridge west-of-centre (p.13), wing near north (p.1)
    BOX(-1.9, -1.25, -0.32, 0.32, RIDGE-0.6, 8.25, "trim")
    BOX(3.0, 3.55, 7.6, 8.15, WR-0.5, 5.15, "trim")
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Vance Lodge", GERS, B,
        [0.36, 0.26, 0.18, 1], [0.62, 0.64, 0.63, 1], [0.16, 0.14, 0.12, 1], 5.3, 8.25,
        "Manual bespoke from S7+Photos pp.1,13,15,17 viewed. Square-notched log 2-story main, "
        "metal gable roof ridge E-W, shingled gable ends, rafter tails, corner log ends, 1-story "
        "gabled wing north-east, SW lean-to porch. Eave 5.3m ridge 7.7m chimney 8.25m by photo "
        "proportion. FOOTPRINT MISMATCH MAJOR: Overture polygon 7.36x4.72m rotated ~44deg, too "
        "small/rotated for T-form lodge, ML height 2.68m rejected; evidence form centred on "
        "centroid. Outbuildings excluded. No generator, no photo textures.",
        texture="clapboard")

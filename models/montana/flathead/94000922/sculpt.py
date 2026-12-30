#!/usr/bin/env python3
"""MANUAL bespoke: Woll House (94000922), Kalispell, 1908, Colonial Revival.
Read S7 + Photos pp.1,3,5,9,11 (captions 2,4,6,10,12; garage p.7 excluded).
Evidence: 1.5-story, clipped gable roof composition shingles, narrow-reveal
clapboard, returned eaves, full-width front porch on Tuscan columns, bay
window extending onto porch, 1-over-1 double-hung, diamond panes in front
Palladian set, paired second-floor windows projecting N+S, rear hipped
porch, native-rock foundation, ceilings 9ft. 1974-90 one-room south
addition, small casements, large brick chimney south, matching siding.
Photo p.1/p.3 (SW): front (west) clipped gable, Palladian triple, porch,
south addition right with 3 small square windows + stone chimney.
P.5 (N): long north eave side, projecting paired upper windows, rear porch.
P.9 (NE): rear + south addition + front porch. P.11: front from NE(?).
Footprint ~15.5x11m grid-rotated ~13deg fits house+porch+addition;
detached garage (NE, photo p.7) excluded and flagged.
Eave 5.3m (Overture height 5.36m), ridge 7.7m (manifest total 7.73m).
Local: u east (front west u=-6), v north.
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
 {'gersId':'2eaefc66-40b2-4e1f-b897-0b8d7e806736','version':2,
  'outline':[[-114.3161314,48.1888471],[-114.3160352,48.1888624],[-114.316065,48.1889498],[-114.3162696,48.1889195],[-114.3162373,48.1888222],[-114.3161695,48.1888326],[-114.3161605,48.188805],[-114.3161191,48.1888107],[-114.3161314,48.1888471]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "94000922", "2eaefc66-40b2-4e1f-b897-0b8d7e806736"
EU = (0.974, 0.225); EV = (-0.225, 0.974); ORIGIN = (0.0, 0.0)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
YAW = math.atan2(-EU[1], EU[0])

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g; B.c = (0.0, 0.0)
    def W(seg, h, mat="wall", h0=0.0, off=0.0):
        B.wall(T(seg[0], seg[1]), T(seg[2], seg[3]), h, mat, h0, off)
    def R(seg, t, w, h0, h1, mat="accent", trim=True, mull=0):
        B.rect(T(seg[0], seg[1]), T(seg[2], seg[3]), t, w, h0, h1, mat=mat, trim=trim, mullions=mull)
    def D(seg, t, w=1.05, h0=0.55, h1=2.75):
        B.door(T(seg[0], seg[1]), T(seg[2], seg[3]), t, w=w, h0=h0, h1=h1, transom=False)
    def BOX(u0, u1, v0, v1, h0, h1, mat="wall"):
        cc = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [cc[0], (h0+h1)/2, -cc[1]], [u1-u0, h1-h0, v1-v0], yaw=YAW)
    def QUAD(p, mat="roof"):
        B.roof_quad(mat, (T(p[0][0], p[0][1]), p[0][2]), (T(p[1][0], p[1][1]), p[1][2]),
                    (T(p[2][0], p[2][1]), p[2][2]), (T(p[3][0], p[3][1]), p[3][2]))
    def POLY(p, mat="wall"):
        # planar vertical polygon fan (gable wall)
        pts3 = [P(T(u, v), h) for u, v, h in p]
        for i in range(1, len(pts3)-1):
            g.triangle(mat, pts3[0], pts3[i], pts3[i+1])

    EAVE, RIDGE, CLIP = 5.3, 7.7, 7.05
    F = (-6, 4.2, -6, -4.2); E = (6, -4.2, 6, 4.2); N = (-6, 4.2, 6, 4.2); S = (6, -4.2, -6, -4.2)
    for seg in (F, E, N, S):
        W(seg, EAVE); W(seg, 0.62, "trim", 0, 0.07)        # native-rock foundation
        W(seg, EAVE, "trim", EAVE-0.22, 0.1)               # returned-eave frieze
    # clipped gable walls front/rear (truncated triangles)
    for u in (-6, 6):
        POLY([(u, -4.2, EAVE), (u, 4.2, EAVE), (u, 1.55, CLIP), (u, -1.55, CLIP)])
    # roof: N/S slopes to ridge, clipped end slopes
    QUAD([(-6.35, -4.55, EAVE), (6.35, -4.55, EAVE), (4.7, 0, RIDGE), (-4.7, 0, RIDGE)])
    QUAD([(6.35, 4.55, EAVE), (-6.35, 4.55, EAVE), (-4.7, 0, RIDGE), (4.7, 0, RIDGE)])
    # small jerkinhead clip caps above truncated gable walls (not covering them)
    for sgn in (-1, 1):
        u = 6*sgn
        g.triangle("roof", P(T(u, -1.55), CLIP), P(T(u, 1.55), CLIP), P(T(4.7*sgn, 0), RIDGE))
        g.triangle("roof", P(T(6.35*sgn, -4.55), EAVE), P(T(u, -1.55), CLIP), P(T(4.7*sgn, 0), RIDGE))
        g.triangle("roof", P(T(u, 1.55), CLIP), P(T(6.35*sgn, 4.55), EAVE), P(T(4.7*sgn, 0), RIDGE))
    BOX(-4.7, 4.7, -0.09, 0.09, RIDGE-0.05, RIDGE+0.07, "roof")
    # front Palladian triple in gable (diamond panes -> dense mullions)
    R(F, 0.5, 1.15, 5.55, 6.85, mull=2)
    for t in (0.36, 0.64):
        R(F, t, 0.62, 5.55, 6.45, mull=1)
    # front ground: door north, bay window onto porch centre-south
    D(F, 0.24)
    R(F, 0.88, 1.0, 1.25, 3.15)
    BOX(-6.75, -6.0, -1.7, 0.7, 0.62, 3.35, "wall")        # bay projection
    R((-6.75, 0.7, -6.75, -1.7), 0.5, 1.7, 1.25, 3.05, mull=2)
    R((-6.75, -1.7, -6.0, -1.7), 0.5, 0.55, 1.25, 3.05)
    R((-6.0, 0.7, -6.75, 0.7), 0.5, 0.55, 1.25, 3.05)
    # full-width front porch: Tuscan columns, hipped roof, lattice skirt
    for v in (-4.0, -1.35, 1.35, 4.0):
        cc = T(-7.85, v); B.column(cc[0], cc[1], 0.55, 3.25, r=0.14, mat="trim")
    BOX(-8.05, -5.95, -4.35, 4.35, 0.35, 0.58, "trim")     # porch deck
    BOX(-8.05, -7.9, -4.35, 4.35, 0, 0.4, "trim")          # lattice skirt approx
    QUAD([(-8.25, -4.6, 3.3), (-8.25, 4.6, 3.3), (-6.9, 3.4, 3.95), (-6.9, -3.4, 3.95)])
    QUAD([(-8.25, 4.6, 3.3), (-5.9, 4.6, 3.55), (-5.9, 3.4, 3.95), (-6.9, 3.4, 3.95)])
    QUAD([(-5.9, -4.6, 3.55), (-8.25, -4.6, 3.3), (-6.9, -3.4, 3.95), (-5.9, -3.4, 3.95)])
    BOX(-6.95, -5.9, -3.45, 3.45, 3.9, 4.0, "roof")
    B.steps(T(-6, 4.2), T(-6, -4.2), 0.24, w=1.7, top=0.55, n=3)
    # north side: ground windows + projecting paired upper windows
    for u in (-4.2, 3.6):
        R(N, (u+6)/12, 1.0, 1.25, 3.15)
    R(N, 0.5, 1.0, 3.95, 5.05)
    BOX(-1.6, 1.6, 4.2, 4.72, 3.75, 5.3, "wall")           # projecting pair housing
    for u in (-0.85, 0.85):
        R((-1.6, 4.72, 1.6, 4.72), (u+1.6)/3.2, 0.95, 3.95, 5.05)
    QUAD([(-1.85, 4.95, 5.3), (1.85, 4.95, 5.3), (1.6, 4.2, 5.75), (-1.6, 4.2, 5.75)])
    # south main side above addition: projecting paired upper windows
    BOX(-1.6, 1.6, -4.72, -4.2, 3.75, 5.3, "wall")
    for u in (-0.85, 0.85):
        R((1.6, -4.72, -1.6, -4.72), (1.6-u)/3.2, 0.95, 3.95, 5.05)
    for u in (-4.4, 4.4):
        R(S, (6-u)/12, 1.0, 3.95, 5.05)
    # rear (east): windows + hipped rear porch
    for t in (0.25, 0.75):
        R(E, t, 1.0, 3.95, 5.05); R(E, t, 1.0, 1.25, 3.0)
    D(E, 0.5, h0=0.55, h1=2.7)
    for v in (-1.6, 1.6):
        cc = T(7.55, v); B.column(cc[0], cc[1], 0.5, 3.05, r=0.12, mat="trim")
    BOX(6.0, 7.75, -1.95, 1.95, 0.3, 0.52, "trim")
    QUAD([(7.95, -2.2, 3.12), (7.95, 2.2, 3.12), (6.8, 1.5, 3.7), (6.8, -1.5, 3.7)])
    QUAD([(7.95, 2.2, 3.12), (5.95, 2.2, 3.35), (5.95, 1.5, 3.7), (6.8, 1.5, 3.7)])
    QUAD([(5.95, -2.2, 3.35), (7.95, -2.2, 3.12), (6.8, -1.5, 3.7), (5.95, -1.5, 3.7)])
    # south one-room addition (1974-90): hipped roof, 3 small square windows
    A = {"S": (3.6, -7.05, -3.6, -7.05), "W": (-3.6, -7.05, -3.6, -4.2), "E": (3.6, -4.2, 3.6, -7.05)}
    for seg in A.values():
        W(seg, 3.25); W(seg, 0.55, "trim", 0, 0.06)
    for u in (-2.2, 0, 2.2):
        R(A["S"], (3.6-u)/7.2, 0.85, 1.85, 2.7)
    R(A["W"], 0.5, 1.1, 1.2, 2.7, mull=1)
    D(A["E"], 0.5, h0=0.15, h1=2.35)
    QUAD([(-3.9, -7.35, 3.3), (3.9, -7.35, 3.3), (2.4, -5.6, 4.55), (-2.4, -5.6, 4.55)])
    QUAD([(3.9, -4.0, 3.3), (-3.9, -4.0, 3.3), (-2.4, -5.6, 4.55), (2.4, -5.6, 4.55)])
    g.triangle("roof", P(T(3.9, -7.35), 3.3), P(T(3.9, -4.0), 3.3), P(T(2.4, -5.6), 4.55))
    g.triangle("roof", P(T(-3.9, -4.0), 3.3), P(T(-3.9, -7.35), 3.3), P(T(-2.4, -5.6), 4.55))
    # large stone/brick chimney on south addition east end + main chimney
    BOX(3.35, 4.35, -7.35, -6.35, 0, 5.25, "wall")
    BOX(3.25, 4.45, -7.45, -6.25, 5.02, 5.25, "trim")
    BOX(1.8, 2.45, -0.32, 0.32, RIDGE-0.8, 8.35, "trim")
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Woll House", GERS, B,
        [0.42, 0.30, 0.26, 1], [0.30, 0.28, 0.27, 1], [0.16, 0.20, 0.26, 1], 5.3, 8.35,
        "Manual bespoke from S7+Photos pp.1,3,5,9,11 viewed. 1.5-story clapboard Colonial Revival, "
        "clipped gable roof, Palladian triple front gable, full-width Tuscan-column porch, bay "
        "window onto porch, projecting paired upper windows N+S, rear hipped porch, rock "
        "foundation, south addition hipped roof 3 square windows + large chimney. Eave 5.3m "
        "ridge 7.7m chimney 8.35m. Footprint fits house+porch+addition; detached garage excluded. "
        "No generator, no photo textures.",
        texture="clapboard")

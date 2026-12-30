#!/usr/bin/env python3
"""MANUAL bespoke: Calvary Episcopal Church, Red Lodge (86002928).
Read Section 7, viewed Photos p.1 from east, p.3 from southeast (4 south
lancets), p.5 rear facade from west (triple lancet + additions), captions
pp.2,4,6 (cache-first, no NPS fetch).
Evidence: small 1-story wood-frame church, gable-end main block, wing/ell
to north from west rear (text), projecting gabled entrance vestibule
centered main (east) facade, drop siding, corner boards rounded moldings,
cut rubble stone foundation watertable+skirt, asphalt shingle gable roof
open overhanging eaves closely-set shaped rafter ends, entrance roof same
with keystone-like apex form + purlin braces pyramidal caps at plate,
gable ends fish-scale/octagonal shingle rows also frieze edging, molded
cornices close gables, cross from roof near front facade, lancet arch
surround double paneled doors, lancet leaded colored glass window above
'CALVARY CHURCH' with cross/quatrefoil, lancet windows leaded colored
glass scrolled sills: 3 north facade, 4 south main block, triple lancet
high in west gable end, ell rubble foundation drop siding shaped rafter
tails, lancet doorway east facade blocked, single leaded window north,
transom-shaped window high north facade, small gable addition west end
drop siding concrete foundation unshaped rafter tails, hip-roof addition
+ shed addition north, 1/1 double-hung there. No steeple.
FOOTPRINT FLAG (provisional low): Overture/OSM L polygon local u=east
v=north (rot 3deg) main u-3.06..5.86 v-4.28..4.83, west block
u-6.58..-3.06 v-4.29..2.45 puts ell/additions SW, text puts ell north of
west rear; east front edge 9.11m is wide vs photo proportion. Walls root
in footprint, fenestration counts per text/photo, ell modeled in footprint
west block. Overture ML 4.32m ~eave; eave 3.80 ridge 8.55 cross 9.35 by
steep-gable photo proportion (placeholder total 6.16 low, flagged)."""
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
 {'gersId':'f22787ea-dffa-40c2-851c-7b6ea057f381','version':2,
  'outline':[[-109.2494778,45.1875503],[-109.249484,45.1876326],[-109.2495976,45.1876283],[-109.249596,45.1876069],[-109.2496407,45.1876052],[-109.249636,45.1875443],[-109.2494778,45.1875503]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86002928", "f22787ea-dffa-40c2-851c-7b6ea057f381"
ANG = math.radians(3); U = (math.cos(ANG), math.sin(ANG)); V = (-math.sin(ANG), math.cos(ANG))
def T(u, v): return [u*U[0]+v*V[0], u*U[1]+v*V[1]]
EAVE, RIDGE = 3.80, 8.55
CV = 0.27  # main block v center

def build():
    pts, _ = footprint(GERS); B = Builder(pts); g = B.g
    def C(u, v): B.c = tuple(T(u, v))
    def seg(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    def box(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, v1-v0], yaw=-ANG)
    def quad(mat, a, b, c, d):
        g.quad(mat, P(T(a[0], a[1]), a[2]), P(T(b[0], b[1]), b[2]),
               P(T(c[0], c[1]), c[2]), P(T(d[0], d[1]), d[2]), u=4, v=2)
    def tri(mat, a, b, c):
        g.triangle(mat, P(T(a[0], a[1]), a[2]), P(T(b[0], b[1]), b[2]), P(T(c[0], c[1]), c[2]))
    def walls(u0, u1, v0, v1, h, sides="SENW"):
        C((u0+u1)/2, (v0+v1)/2)
        E = {"S": seg(u0, v0, u1, v0), "E": seg(u1, v0, u1, v1),
             "N": seg(u1, v1, u0, v1), "W": seg(u0, v1, u0, v0)}
        for s in sides: B.wall(*E[s], h)
        return E
    def lancet(face, t, w=0.82, h0=1.35, h1=3.35):
        B.gothic(*face, t, w, h0, h1, "accent")
        B.poly(*face, t, w+0.30, [(-.5, h0-0.22), (.5, h0-0.22), (.5, h0-0.08), (-.5, h0-0.08)], "trim", 0.11)
    # main block + west ell/addition block (footprint)
    E = walls(-3.06, 5.86, -4.28, 4.83, EAVE)
    W = walls(-6.58, -3.06, -4.29, 2.45, 3.05, sides="SWN")
    C(1.4, CV)
    for face in [E["S"], E["E"], E["N"], W["S"], W["W"], W["N"]]:
        B.strip(*face, 0, 0.52, "trim", 0.07)             # rubble stone foundation
        B.strip(*face, 0.52, 0.68, "trim", 0.12)          # watertable/skirt
    # corner boards + shingle frieze band under eaves
    for face, ts in [(E["E"], (0.02, 0.98)), (E["S"], (0.02, 0.98)), (E["N"], (0.02, 0.98))]:
        for t in ts:
            B.poly(*face, t, 0.30, [(-.5, 0.68), (.5, 0.68), (.5, EAVE), (-.5, EAVE)], "trim", 0.09)
    for face in [E["S"], E["N"]]:
        B.strip(*face, EAVE-0.42, EAVE-0.05, "trim", 0.08)
    # main steep gable roof ridge E-W, overhanging eaves, shaped rafter tails
    quad("roof", (-3.55, -4.85, EAVE+0.05), (6.35, -4.85, EAVE+0.05), (6.35, CV, RIDGE), (-3.55, CV, RIDGE))
    quad("roof", (6.35, 5.40, EAVE+0.05), (-3.55, 5.40, EAVE+0.05), (-3.55, CV, RIDGE), (6.35, CV, RIDGE))
    tri("wall", (5.86, -4.28, EAVE), (5.86, 4.83, EAVE), (5.86, CV, RIDGE))   # shingled gable ends
    tri("wall", (-3.06, 4.83, EAVE), (-3.06, -4.28, EAVE), (-3.06, CV, RIDGE))
    for u in [x*0.72-3.1 for x in range(13)]:
        box("trim", u-0.06, u+0.06, -4.82, -4.30, EAVE-0.28, EAVE+0.02)
        box("trim", u-0.06, u+0.06, 4.85, 5.37, EAVE-0.28, EAVE+0.02)
    box("trim", 5.78, 5.94, CV-0.10, CV+0.10, RIDGE-0.55, RIDGE-0.05)  # keystone apex form
    # cross near front facade on ridge
    box("trim", 5.42, 5.58, CV-0.07, CV+0.07, RIDGE-0.15, RIDGE+0.85)
    box("trim", 5.42, 5.58, CV-0.42, CV+0.42, RIDGE+0.42, RIDGE+0.58)
    # --- projecting gabled vestibule, east front center ---
    VB = walls(5.86, 7.15, CV-1.25, CV+1.25, 3.05, sides="SEN")
    quad("roof", (5.70, CV-1.62, 3.10), (7.55, CV-1.62, 3.10), (7.55, CV, 4.75), (5.70, CV, 4.75))
    quad("roof", (7.55, CV+1.62, 3.10), (5.70, CV+1.62, 3.10), (5.70, CV, 4.75), (7.55, CV, 4.75))
    tri("wall", (7.15, CV-1.25, 3.05), (7.15, CV+1.25, 3.05), (7.15, CV, 4.75))
    box("trim", 7.08, 7.22, CV-0.09, CV+0.09, 4.25, 4.72)
    C(6.5, CV)
    B.gothic(*VB["E"], 0.5, 1.55, 2.55, 4.15, "accent")   # CALVARY CHURCH lancet above doors
    B.poly(*VB["E"], 0.5, 0.10, [(-.5, 3.05), (.5, 3.05), (.5, 3.95), (-.5, 3.95)], "trim", 0.12)
    B.poly(*VB["E"], 0.5, 0.72, [(-.5, 3.42), (.5, 3.42), (.5, 3.54), (-.5, 3.54)], "trim", 0.12)
    B.poly(*VB["E"], 0.5, 1.85, [(-.5, 0.48), (.5, 0.48), (.5, 2.58), (-.5, 2.58)], "trim", 0.05)
    B.door(*VB["E"], 0.5, w=1.55, h0=0.55, h1=2.50, double=True, transom=False)
    B.steps(*seg(7.15, CV-1.0, 7.15, CV+1.0), 0.5, w=2.1, top=0.55, n=3)
    for s in "SN":  # vestibule side lancets (photo p.1 left narrow)
        C(6.5, CV); lancet(VB[s], 0.5, 0.55, 1.35, 2.85)
    # front lancets flanking vestibule + gable vent
    C(1.4, CV)
    for v in (CV-2.85, CV+2.85):
        lancet(E["E"], (v+4.28)/9.11, 0.88, 1.30, 3.45)
    B.rect(*E["E"], 0.5, 0.38, 6.55, 7.05, "accent", True, 0)
    # south 4 lancets, north 3 lancets (text; photo p.3 south)
    for u in (-1.7, 0.55, 2.80, 4.95):
        lancet(E["S"], (u+3.06)/8.92)
    for u in (-0.6, 2.05, 4.70):
        lancet(E["N"], (5.86-u)/8.92)
    # west gable triple lancet high (photo p.5), above ell roof
    C(1.4, CV)
    for v in (CV-1.05, CV, CV+1.05):
        lancet(E["W"], (4.83-v)/9.11, 0.72, 4.85, 6.75)
    B.rect(*E["W"], 0.5, 0.36, 7.35, 7.80, "accent", True, 0)
    # --- west ell/additions: lower gable ridge N-S + hip/shed hints ---
    quad("roof", (-6.95, -4.65, 3.10), (-6.95, 2.80, 3.10), (-4.82, 2.80, 5.05), (-4.82, -4.65, 5.05))
    quad("roof", (-2.70, 2.80, 3.10), (-2.70, -4.65, 3.10), (-4.82, -4.65, 5.05), (-4.82, 2.80, 5.05))
    tri("wall", (-6.58, 2.45, 3.05), (-3.06, 2.45, 3.05), (-4.82, 2.45, 5.05))
    tri("wall", (-3.06, -4.29, 3.05), (-6.58, -4.29, 3.05), (-4.82, -4.29, 5.05))
    C(-4.82, -0.92)
    lancet(W["S"], 0.5, 0.82, 1.25, 3.05)                 # ell lancet (photo p.1 wing)
    B.rect(*W["W"], 0.30, 0.90, 1.05, 2.35, "accent", True, 1)   # 1/1 addition windows
    B.door(*W["W"], 0.68, w=0.95, h0=0.08, h1=2.30, transom=False)
    B.rect(*W["N"], 0.5, 1.35, 2.35, 2.85, "accent", True, 1)    # transom-shaped high window
    # blocked lancet doorway on east step face of ell + single leaded window
    C(-3.06, 3.6)
    B.gothic(*seg(-3.06, 2.45, -3.06, 4.83), 0.42, 0.85, 0.55, 2.85, "wall")
    lancet(seg(-3.06, 2.45, -3.06, 4.83), 0.82, 0.62, 1.35, 2.95)
    # small hip-roof addition SW corner proud of ell south wall
    walls(-6.45, -5.15, -5.15, -4.29, 2.45, sides="SEW")
    quad("roof", (-6.65, -5.35, 2.50), (-4.95, -5.35, 2.50), (-5.35, -4.20, 3.35), (-6.25, -4.20, 3.35))
    tri("roof", (-4.95, -5.35, 2.50), (-4.95, -4.20, 2.50), (-5.35, -4.20, 3.35))
    tri("roof", (-6.65, -4.20, 2.50), (-6.65, -5.35, 2.50), (-6.25, -4.20, 3.35))
    C(-5.8, -4.72)
    B.rect(*seg(-6.45, -5.15, -5.15, -5.15), 0.5, 0.85, 0.95, 2.10, "accent", True, 1)
    return B

def main():
    B = build()
    write_model(REF, "Calvary Episcopal Church", GERS, B,
                [0.95, 0.94, 0.90, 1], [0.42, 0.40, 0.38, 1], [0.22, 0.28, 0.34, 1],
                EAVE, RIDGE+0.85,
                "Manual bespoke from NRHP Section 7 and Photos pp.1,3,5 viewed; drop-siding lancet "
                "church, projecting vestibule, cross, eave 3.80m ridge 8.55m cross 9.40m photo "
                "proportion (Overture ML 4.32m, placeholder total 6.16m low). FOOTPRINT FLAG: ell SW "
                "in footprint vs north in text. No generic generator, no photo textures.",
                texture="clapboard")

if __name__ == "__main__":
    main()

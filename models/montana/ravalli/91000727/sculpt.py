#!/usr/bin/env python3
"""MANUAL bespoke: Charles Amos Buck House, Stevensville (91000727).
Read Section 7 (house only; ice house/barn/packing house/warehouse are
separate outbuildings, not modeled), viewed Photos p.1 east elevation
front porch, p.3 east elevation distant, p.5 ice house outbuilding,
caption p.2 (cache-first, no NPS fetch).
Evidence: 1-story Craftsman wood-frame, symmetrical T plan, intersecting
moderately pitched gabled roofs (text), projecting eaves single brackets,
hip knobs at peaks + ridge flashing, brick chimney south half main gable
+ another NW half, wood shingle roof, weatherboard siding, concrete
foundation, double-hung wood windows multi-light diamond-pattern upper
sash over single light, diamond transom over front door, windows singly/
pairs/triplets, main entrance east to Buck St, porch spans entire front
compound posts in four symmetrically spaced groupings on wooden bases,
simple open-rail balustrade, central steps, large 2-over-2 paired windows
symmetrically either side of doorway, concrete porch footings, diagonal
lattice crawl-space skirt, north rear-wing side porch under shed extension
of gable on two square posts partially enclosed 1976 with 1x1 casement
north, door centered west wall, 1931 gabled bedroom addition SW rear.
TEXT-VS-PHOTO FLAG: photo p.1 front roof is a continuous slope over porch
with hip-like trapezoid ends, not a front gable; modeled as hip main roof
ridge N-S over porch + intersecting rear gable, as photographed.
Footprint local u=east, v=north (rot -8deg): main u-4.9..7.75 v-4.74..5.18,
rear wing u-8.96..-4.9 v-4.3..2.19. Overture ML 5.07m ~ridge; eave 3.40
ridge 5.45 photo proportion (placeholder total 8.88 inflated, flagged).
Provisional low match but footprint T-plan matches text/photo."""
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
 {'gersId':'ed038770-27fa-4239-835f-e3c5b949a046','version':2,
  'outline':[[-114.0948436,46.5106984],[-114.094826,46.5107872],[-114.0949892,46.5108025],[-114.0949944,46.5107764],[-114.0950471,46.5107814],[-114.0950586,46.5107234],[-114.0949822,46.5107162],[-114.0949831,46.5107115],[-114.0948436,46.5106984]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "91000727", "ed038770-27fa-4239-835f-e3c5b949a046"
ANG = math.radians(-8); U = (math.cos(ANG), math.sin(ANG)); V = (-math.sin(ANG), math.cos(ANG))
def T(u, v): return [u*U[0]+v*V[0], u*U[1]+v*V[1]]
EAVE, RIDGE = 3.40, 5.45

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
    def diamond(face, t, w, h0, h1):
        """Double-hung window, diamond-pattern upper sash (photo p.1)."""
        B.rect(*face, t, w, h0, h1, "accent", True, 0)
        mid = h0 + (h1-h0)*0.45
        B.poly(*face, t, w, [(-.5, mid-0.035), (.5, mid-0.035), (.5, mid+0.035), (-.5, mid+0.035)], "trim", 0.10)
        for sgn in (1, -1):  # diamond diagonals in upper sash
            B.poly(*face, t, w*0.92,
                   [(-0.5, mid+0.06 if sgn > 0 else h1-0.06), (0.5, h1-0.06 if sgn > 0 else mid+0.06),
                    (0.5, (h1-0.06 if sgn > 0 else mid+0.06)+0.055),
                    (-0.5, (mid+0.06 if sgn > 0 else h1-0.06)+0.055)], "trim", 0.10)
    # main block walls; front wall recessed behind porch (u=5.85)
    E = walls(-4.9, 5.85, -4.74, 5.18, EAVE, sides="SNW")
    C(0.5, 0.2); B.wall(*seg(5.85, -4.74, 5.85, 5.18), EAVE)
    F = seg(5.85, -4.74, 5.85, 5.18)
    # rear wing
    W = walls(-8.96, -4.9, -4.30, 2.19, 3.15, sides="SWN")
    for face in [E["S"], E["N"], F, W["S"], W["W"], W["N"]]:
        C(0, 0); B.strip(*face, 0, 0.55, "trim", 0.06)   # concrete foundation
    # --- main hip roof ridge N-S, slope continuous over porch ---
    quad("roof", (8.15, -5.15, EAVE), (8.15, 5.58, EAVE), (1.45, 3.55, RIDGE), (1.45, -3.15, RIDGE))
    quad("roof", (-5.35, 5.58, EAVE), (-5.35, -5.15, EAVE), (1.45, -3.15, RIDGE), (1.45, 3.55, RIDGE))
    tri("roof", (8.15, 5.58, EAVE), (-5.35, 5.58, EAVE), (1.45, 3.55, RIDGE))
    tri("roof", (-5.35, -5.15, EAVE), (8.15, -5.15, EAVE), (1.45, -3.15, RIDGE))
    box("trim", 1.32, 1.58, -3.30, 3.70, RIDGE-0.02, RIDGE+0.10)  # ridge flashing
    for v in (-3.15, 3.55):  # hip knobs
        p = T(1.45, v); g.cylinder("trim", [p[0], RIDGE, -p[1]], 0.13, 0.42, segments=8, radius_top=0.03)
    # eave brackets (single, projecting eaves)
    for v in [x*1.15-4.6 for x in range(9)]:
        box("trim", 7.55, 8.10, v-0.07, v+0.07, EAVE-0.42, EAVE-0.05)
    for u in [x*1.5-4.5 for x in range(8)]:
        box("trim", u-0.07, u+0.07, 5.05, 5.55, EAVE-0.42, EAVE-0.05)
        box("trim", u-0.07, u+0.07, -5.12, -4.62, EAVE-0.42, EAVE-0.05)
    # --- rear wing intersecting gable ridge E-W ---
    quad("roof", (-9.35, -4.70, 3.15), (-4.55, -4.70, 3.15), (-4.55, -1.05, 4.85), (-9.35, -1.05, 4.85))
    quad("roof", (-4.55, 2.60, 3.15), (-9.35, 2.60, 3.15), (-9.35, -1.05, 4.85), (-4.55, -1.05, 4.85))
    tri("wall", (-8.96, -4.30, 3.15), (-8.96, 2.19, 3.15), (-8.96, -1.05, 4.85))
    box("trim", -9.05, -4.85, -1.17, -0.93, 4.83, 4.95)
    p = T(-8.96, -1.05); g.cylinder("trim", [p[0], 4.85, -p[1]], 0.12, 0.38, segments=8, radius_top=0.03)
    # north rear side porch, partially enclosed shed (1976 casement)
    walls(-8.70, -5.20, 2.19, 3.15, 2.55, sides="ENW")
    quad("roof", (-8.95, 3.45, 2.55), (-4.95, 3.45, 2.55), (-4.95, 2.05, 3.25), (-8.95, 2.05, 3.25))
    C(-6.95, 2.67)
    B.rect(*seg(-5.20, 3.15, -8.70, 3.15), 0.5, 0.95, 1.05, 2.20, "accent", True, 1)
    for u in (-8.55, -5.35):  # square posts at enclosure corners
        box("trim", u-0.10, u+0.10, 2.98, 3.18, 0, 2.55)
    # --- front porch: compound posts 4 groupings, railing, lattice skirt ---
    box("trim", 5.85, 7.85, -4.85, 5.28, 0.62, 0.80)     # porch floor
    C(6.85, 0.2)
    for face in [seg(7.85, -4.85, 7.85, 5.28), seg(7.85, 5.28, 5.85, 5.28), seg(5.85, -4.85, 7.85, -4.85)]:
        B.strip(*face, 0.05, 0.62, "trim", 0.03)          # lattice skirt panel
        n, L = B.outward(*face)
        for i in range(int(L/0.42)):                      # lattice verticals
            B.poly(*face, (i+0.5)/int(L/0.42), 0.06, [(-.5, 0.08), (.5, 0.08), (.5, 0.59), (-.5, 0.59)], "accent", 0.06)
    groups = [-4.45, -1.55, 1.95, 4.85]
    for v in groups:
        box("trim", 7.42, 7.84, v-0.33, v+0.33, 0.80, 1.55)   # wooden base
        for dv in (-0.20, 0.20):                               # compound posts
            p = T(7.63, v+dv); g.cylinder("trim", [p[0], 1.55, -p[1]], 0.105, EAVE-1.55, segments=10)
    for v0, v1 in [(-4.03, -1.97), (2.37, 4.43)]:              # open-rail balustrade
        box("trim", 7.56, 7.70, v0, v1, 1.42, 1.52)
        box("trim", 7.56, 7.70, v0, v1, 0.84, 0.92)
        v = v0+0.16
        while v < v1-0.08:
            box("trim", 7.59, 7.67, v-0.03, v+0.03, 0.92, 1.42); v += 0.24
    B.steps(*seg(7.85, -0.55, 7.85, 1.05), 0.5, w=1.7, top=0.80, n=3)
    # front door + diamond transom + paired windows either side
    C(0.5, 0.2)
    def ft(v): return (v+4.74)/9.92
    B.door(*F, ft(0.22), w=1.05, h0=0.80, h1=2.72, transom=False)
    diamond(F, ft(0.22), 1.05, 2.80, 3.24)
    for v in (-3.15, -2.05, 2.55, 3.65):
        diamond(F, ft(v), 0.92, 1.15, 2.95)
    # north / south main windows pairs+singles
    C(0.5, 0.2)
    for u in (3.6, 0.4, -2.8):
        diamond(E["N"], (5.85-u)/10.75, 1.0, 1.15, 2.85)
    for u in (3.6, -0.6, -3.4):
        diamond(E["S"], (u+4.9)/10.75, 1.0, 1.15, 2.85)
    # rear wing: west door centered, south windows, north casement above
    C(-6.9, -1.05)
    B.door(*W["W"], 0.5, w=1.0, h0=0.10, h1=2.35, transom=True)
    for t in (0.28, 0.72):
        diamond(W["S"], t, 0.95, 1.10, 2.70)
    diamond(W["N"], 0.82, 0.85, 1.10, 2.60)
    # brick chimneys: south half main + NW half (accent = dark brick)
    box("accent", 0.15, 0.85, -3.05, -2.35, 4.2, 5.95)
    box("trim", 0.05, 0.95, -3.15, -2.25, 5.80, 6.02)
    box("accent", -3.85, -3.15, 2.85, 3.55, 3.9, 5.78)
    box("trim", -3.95, -3.05, 2.75, 3.65, 5.62, 5.84)
    return B

def main():
    B = build()
    write_model(REF, "Buck, Charles Amos, House", GERS, B,
                [0.94, 0.92, 0.86, 1], [0.36, 0.33, 0.30, 1], [0.30, 0.20, 0.16, 1],
                EAVE, 6.02,
                "Manual bespoke from NRHP Section 7 and Photos pp.1,3 viewed; Craftsman weatherboard, "
                "full-front porch compound posts, diamond sash, eave 3.40m ridge 5.45m chimneys 6.02m "
                "photo proportion (Overture ML 5.07m, placeholder total 8.88m inflated). "
                "Hip front roof as photographed vs gabled text. No generic generator, no photo textures.",
                texture="clapboard")

if __name__ == "__main__":
    main()

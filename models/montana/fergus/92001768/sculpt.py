#!/usr/bin/env python3
"""MANUAL bespoke: House at 809 W. Watson, Lewistown (92001768).
Read Section 7 + viewed Photos pp.1,3 (captions pp.2,4), cache-first.
Evidence: 1905 single-story roughly coursed cut sandstone pyramid
cottage, purely rectangular, narrow dimension parallel to street;
hipped T-lock composition shingle roof interrupted by single west-facing
gable-roofed dormer centered on long axis of ridge (dormer walls painted
wood shingles, paired windows in photo) and stucco-covered chimney
penetrating north slope; low-sloped hipped porch roof from center of
street elevation sheltering entry, two slender corner columns (photo:
porch wider than text, screened/enclosed, covering door + one cottage
window, railing behind screening); coursed pitched-face stone, smear
mortar with raised beads, repointed; single-piece stone lintels/sills;
narrow wood fascia, boxed soffit; side 1-over-1 double-hung windows
equally spaced (photo: two narrow per side visible); centered front
door flanked symmetrically by large fixed cottage windows with fixed
stained-glass transoms, wooden storm windows; engaged back porch
recessed in southeast corner infilled with plywood, small rear window
also plywood-infilled. Photo handedness vs text compass (west dormer)
is inconsistent between pp.1/3; text followed, flagged.
Footprint Overture/OSM 8.71 x 13.67 m rotated ~45 deg (front short edge
NW, cf. 813 W. Watson), fits house; porch + back-porch infill built
proud/inset as documented. Overture ML height 4.82 m is between eave
and ridge; eave 3.40 m, hip ridge 6.30 m by photo proportion."""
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
 {'gersId':'5ee58eea-4821-473c-872f-adcfe426ef78','version':2,
  'outline':[[-109.430047,47.060336],[-109.429962,47.060389],[-109.430084,47.06048],[-109.430169,47.060427],[-109.430047,47.060336]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "92001768", "5ee58eea-4821-473c-872f-adcfe426ef78"
EAVE, RIDGE = 3.40, 6.30
# local: u NE across NW front, v SE front->rear
U0, U1, V0, V1 = -4.35, 4.35, -6.83, 6.83

def rotate(B):
    s = math.sqrt(0.5)
    for bucket in B.g.materials.values():
        for key in ("positions", "normals"):
            a = bucket[key]
            for i in range(0, len(a), 3):
                u, h, v = a[i], a[i + 1], -a[i + 2]
                a[i] = (u + v) * s; a[i + 2] = -(u - v) * s; a[i + 1] = h

def build():
    pts, _ = footprint(GERS)
    loc = [[U0, V0], [U1, V0], [U1, V1], [U0, V1]]
    B = Builder(loc); g = B.g
    B.c = (0.0, 0.0)
    faces = [([U0, V0], [U1, V0]), ([U1, V0], [U1, V1]),
             ([U1, V1], [U0, V1]), ([U0, V1], [U0, V0])]
    for a, b in faces:
        B.wall(a, b, 0.38, "roof")            # stone foundation
        B.wall(a, b, EAVE, "wall", 0.38)
        B.strip(a, b, EAVE - 0.22, EAVE, "trim", 0.15)  # fascia/boxed soffit
    B.hip(U0, U1, V0, V1, EAVE, RIDGE, inset=5.05, over=0.42)
    # stucco chimney through north (front) slope near ridge (text+photo)
    B.chimney(0.55, -2.55, 4.9, 6.85, w=0.62, mat="trim")
    # west-facing (SW slope) gable dormer centered on ridge axis:
    # painted-shingle cheeks/front, paired windows, gable roof
    dv, dw = 0.4, 1.75          # dormer center v, width along v
    B.c = (-2.6, dv)
    # front wall of dormer at u=-4.05, cheeks back into slope
    B.wall([-4.05, dv - dw/2], [-4.05, dv + dw/2], 5.55, "trim", 3.95)
    B.wall([-4.05, dv + dw/2], [-1.55, dv + dw/2], 5.55, "trim", 4.35)
    B.wall([-1.55, dv - dw/2], [-4.05, dv - dw/2], 5.55, "trim", 4.35)
    g.triangle("trim", P([-4.12, dv - dw/2 - 0.12], 5.55),
               P([-4.12, dv + dw/2 + 0.12], 5.55), P([-4.12, dv], 6.25))
    g.quad("roof", P([-4.25, dv - dw/2 - 0.18], 5.50), P([-4.25, dv], 6.28),
           P([-1.35, dv], 6.28), P([-1.35, dv - dw/2 - 0.18], 5.95), u=2, v=1)
    g.quad("roof", P([-4.25, dv], 6.28), P([-4.25, dv + dw/2 + 0.18], 5.50),
           P([-1.35, dv + dw/2 + 0.18], 5.95), P([-1.35, dv], 6.28), u=2, v=1)
    B.c = (0.0, 0.0)
    for t in (0.30, 0.70):      # paired dormer windows
        B.rect([-4.05, dv - dw/2], [-4.05, dv + dw/2], t, 0.58, 4.30, 5.35,
               "accent", True, 1)
    # front: centered door, symmetrical cottage windows + stained transoms
    front = ([U0, V0], [U1, V0])
    for t in (0.20, 0.80):
        B.rect(front[0], front[1], t, 1.60, 0.95, 2.85, "accent", True, 1)
        B.poly(front[0], front[1], t, 1.60,
               [(-0.5, 2.42), (0.5, 2.42), (0.5, 2.85), (-0.5, 2.85)], "trim", 0.095)
        B.poly(front[0], front[1], t, 1.34,
               [(-0.5, 2.48), (0.5, 2.48), (0.5, 2.79), (-0.5, 2.79)], "accent", 0.105)
    B.door(front[0], front[1], 0.50, w=0.98, h0=0.42, h1=2.60, transom=True)
    # porch (photo width): covers door + NE cottage window, screened,
    # low hipped roof on two slender corner columns, railing, steps
    px0, px1, py = -0.95, 3.95, V0 - 1.95
    B.c = ((px0 + px1) / 2, (py + V0) / 2)
    B.box("roof", px0, px1, py, V0, 0.0, 0.42)          # porch floor
    B.column(px0 + 0.16, py + 0.16, 0.42, 2.78, r=0.07)
    B.column(px1 - 0.16, py + 0.16, 0.42, 2.78, r=0.07)
    B.hip(px0, px1, py, V0 + 0.10, 2.78, 3.42, inset=1.05, over=0.30)
    pf = ([px0, py], [px1, py]); ps = ([px1, py], [px1, V0])
    for a, b in (pf, ps):
        B.strip(a, b, 2.58, 2.78, "trim", 0.02)         # frieze
        B.strip(a, b, 1.24, 1.34, "trim", 0.0)          # handrail
        B.wall(a, b, 2.58, "trim", 1.34, -0.03)         # screening (photo, pale)
        B.strip(a, b, 1.62, 2.38, "accent", 0.005)      # screened glazing band
        n, L = B.outward(a, b)
        for i in range(max(3, int(L / 0.26))):
            B.rect(a, b, (i + 0.5) / max(3, int(L / 0.26)), 0.045, 0.48, 1.24,
                   mat="trim", trim=False, mullions=0)
    B.steps(pf[0], pf[1], 0.30, w=1.55, top=0.42, n=3)
    # side windows equally spaced (photo two narrow + one toward rear)
    B.c = (0.0, 0.0)
    for side in (([U1, V0], [U1, V1]), ([U0, V1], [U0, V0])):
        for t in (0.24, 0.52, 0.80):
            B.rect(side[0], side[1], t, 0.78, 1.05, 2.72, "accent", True, 1)
    # rear: plywood-infilled small window + engaged SE-corner back porch
    rear = ([U1, V1], [U0, V1])
    B.rect(rear[0], rear[1], 0.72, 0.72, 1.35, 2.25, "trim", True, 0)  # plywood
    B.rect(rear[0], rear[1], 0.42, 0.82, 1.05, 2.60, "accent", True, 1)
    B.c = (3.1, V1 + 0.75)
    B.box("trim", 1.85, 4.35, V1, V1 + 1.55, 0.0, 2.42)   # infilled back porch
    B.roof_quad("roof", ([1.70, V1 + 1.72], 2.42), ([4.50, V1 + 1.72], 2.42),
                ([4.50, V1 - 0.15], 2.92), ([1.70, V1 - 0.15], 2.92))
    bp = ([1.85, V1 + 1.55], [4.35, V1 + 1.55])
    B.door(bp[0], bp[1], 0.35, w=0.88, h0=0.15, h1=2.18, transom=False)
    B.rect(bp[0], bp[1], 0.75, 0.85, 1.30, 2.15, "trim", True, 0)  # plywood panel
    rotate(B)
    return B

def main():
    B = build()
    write_model(REF, "House at 809 W. Watson", GERS, B,
                [0.80, 0.72, 0.59, 1],   # coursed cut sandstone, unpainted
                [0.36, 0.34, 0.32, 1],   # T-lock composition shingles
                [0.17, 0.20, 0.23, 1],
                EAVE, RIDGE,
                "Manual bespoke from NRHP Section 7 + Photos pp.1,3 viewed; "
                "eave 3.40m/hip ridge 6.30m photo proportion (Overture ML "
                "4.82m between). Footprint 8.71x13.67m used; screened porch "
                "and infilled back porch built proud. "
                "No generic generator, no photo textures.",
                texture="stone")

if __name__ == "__main__":
    main()

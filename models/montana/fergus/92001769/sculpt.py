#!/usr/bin/env python3
"""MANUAL bespoke model: House at 813 W. Watson, Lewistown (92001769).

Read nomination Section 7 (.cache-nrhp-text/92001769.txt) and viewed
Photos PDF pp.1 (east+north elevations), 3 (north+west) (cache-first,
no NPS fetch). No generic generator, no photo textures.
Evidence: single-story roughly coursed sandstone pyramid cottage, purely
rectangular, narrow dimension parallel to street; medium-to-steep hipped
T-lock asphalt roof, boxed soffit/narrow wood fascia, single brick chimney
near back of south side of roof; low-slope hip-roofed porch centered on
entry elevation on turned wooden columns, raised floor, simple wooden
balustrade; coursed sandstone pitched faces, single-piece stone lintels/
sills; side 1-over-1 double-hung windows equally spaced; front centered
door flanked by pair of cottage windows with fixed transom lights; back
porch engaged on southeast corner infilled with T-111, modern hollow door.
Photos add: porch in fact covers door + west cottage window, east cottage
window clear of porch (door ~40% across front, not centered); east side
large cottage window near front then two narrow 1/1 + small rear window;
white porch posts/railing, stone quoin-like corner blocks.
Footprint: Overture rectangle 14.3 x 8.2 m rotated 45 deg (front short
edge faces NW, long sides NE='east'/SW='west', rear SE). Local frame
u=NE across front, v=SE front->rear, u -4.09..4.09, v -7.16..7.16.
FOOTPRINT MISMATCH (flagged): plain rectangle excludes front porch and
SE back porch; both built proud. Overture height 4.43 m sits between
photo eave (~3.35 m) and hip ridge (~6.2 m); manifest total 7.98 m is a
generic placeholder, not used. Separate historic garage excluded.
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
 {'gersId':'4b32daad-76c6-4cfc-9243-c88389333fd0','version':2,
  'outline':[[-109.430315,47.060337],[-109.430181,47.060246],[-109.430104,47.060298],[-109.430239,47.060389],[-109.430315,47.060337]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "92001769", "4b32daad-76c6-4cfc-9243-c88389333fd0"
EAVE, RIDGE = 3.35, 6.2
U = (math.sqrt(0.5), math.sqrt(0.5))    # NE across front
V = (math.sqrt(0.5), -math.sqrt(0.5))   # SE front -> rear

def rotate(B):
    for bucket in B.g.materials.values():
        for key in ("positions", "normals"):
            a = bucket[key]
            for i in range(0, len(a), 3):
                u, h, v = a[i], a[i + 1], -a[i + 2]
                if key == "positions":
                    a[i] = u * U[0] + v * V[0]; a[i + 2] = -(u * U[1] + v * V[1])
                else:
                    a[i] = u * U[0] + v * V[0]; a[i + 2] = -(u * U[1] + v * V[1])
                    a[i + 1] = h

def build():
    pts, _b = footprint(GERS)
    # local rectangle from footprint extents (see docstring)
    loc = [[-4.09, -7.16], [4.09, -7.16], [4.09, 7.16], [-4.09, 7.16]]
    B = Builder(loc); g = B.g
    front = (loc[0], loc[1]); east = (loc[1], loc[2])
    rear = (loc[2], loc[3]); west = (loc[3], loc[0])
    for a, b in (front, east, rear, west):
        B.wall(a, b, EAVE, "wall")
        B.strip(a, b, EAVE - 0.22, EAVE, "trim", 0.14)      # fascia/soffit
        B.strip(a, b, 0.0, 0.35, "roof", 0.05)              # stone foundation
    B.hip(-4.09, 4.09, -7.16, 7.16, EAVE, RIDGE, inset=5.0, over=0.38)
    # chimney near back of south (west) roof slope
    B.chimney(-1.7, 4.6, 4.2, 6.4, w=0.62, mat="wall")
    # front: cottage windows with transom lights + glazed door (photo pp.1,3)
    for t in (0.18, 0.79):
        B.rect(front[0], front[1], t, 1.55, 1.0, 2.78, mullions=1)
        B.poly(front[0], front[1], t, 1.55,
               [(-0.5, 2.32), (0.5, 2.32), (0.5, 2.40), (-0.5, 2.40)], "trim", 0.09)
    B.door(front[0], front[1], 0.42, w=0.98, h0=0.48, h1=2.62, transom=False)
    B.poly(front[0], front[1], 0.42, 0.58,
           [(-0.5, 1.5), (0.5, 1.5), (0.5, 2.5), (-0.5, 2.5)], "trim", 0.085)
    B.poly(front[0], front[1], 0.42, 0.46,
           [(-0.5, 1.56), (0.5, 1.56), (0.5, 2.44), (-0.5, 2.44)], "accent", 0.095)
    # east side: cottage window near front, two narrow 1/1, small rear (p.1)
    B.rect(east[0], east[1], 0.13, 1.45, 1.0, 2.78, mullions=1)
    for t in (0.42, 0.66):
        B.rect(east[0], east[1], t, 0.78, 1.05, 2.72)
    B.rect(east[0], east[1], 0.92, 0.6, 1.5, 2.3)
    # west side: three equally spaced 1/1 (text; p.3 partly screened)
    for t in (0.25, 0.5, 0.75):
        B.rect(west[0], west[1], t, 0.82, 1.05, 2.72)
    # rear: two windows + SE back porch (T-111 infill, hollow door)
    B.rect(rear[0], rear[1], 0.72, 0.82, 1.05, 2.6)
    B.box("trim", 1.1, 4.09, 7.16, 8.55, 0.0, 2.45)
    B.roof_quad("roof", ([0.95, 8.75], 2.45), ([4.25, 8.75], 2.45),
                ([4.25, 7.0], 2.95), ([0.95, 7.0], 2.95))
    bp = ([1.1, 8.55], [4.09, 8.55])
    B.door(bp[0], bp[1], 0.35, w=0.9, h0=0.15, h1=2.15, transom=False)
    B.rect(bp[0], bp[1], 0.78, 0.7, 1.3, 2.1)
    # front porch (proud of footprint): raised floor, turned columns,
    # balustrade, low hip roof -- covers door + west cottage window (photo)
    px0, px1, py = -3.75, 0.55, -9.05
    B.box("roof", px0, px1, py, -7.16, 0.0, 0.48)
    for x in (px0 + 0.18, -1.6, px1 - 0.18):
        B.column(x, py + 0.18, 0.48, 2.82, r=0.075)
    B.column(px1 - 0.18, -7.45, 0.48, 2.82, r=0.075)
    B.hip(px0, px1, py, -7.05, 2.82, 3.55, inset=0.95, over=0.28)
    for a, b in (([px0, py], [px1, py]), ([px1, py], [px1, -7.16])):
        B.strip(a, b, 2.62, 2.82, "trim", 0.02)             # porch frieze
        B.strip(a, b, 1.28, 1.38, "trim", 0.0)              # handrail
        n, L = B.outward(a, b)
        for i in range(int(L / 0.24)):
            B.rect(a, b, (i + 0.5) / int(L / 0.24), 0.045, 0.52, 1.28,
                   mat="trim", trim=False, mullions=0)
    pf = ([px0, py], [px1, py])
    B.steps(pf[0], pf[1], 0.62, w=1.5, top=0.48, n=3)
    rotate(B)
    return B

def main():
    B = build()
    write_model(REF, "House at 813 W. Watson", GERS, B,
                wall=[0.74, 0.66, 0.54, 1],       # coursed sandstone
                roof=[0.34, 0.32, 0.30, 1],       # T-lock asphalt
                accent=[0.16, 0.20, 0.24, 1],
                eave=EAVE, total=RIDGE,
                note="Manual model from nomination Section 7 + Photos pp.1,3; "
                     "eave 3.35m/hip ridge 6.2m by photo proportion (Overture "
                     "height 4.43m between the two, manifest 7.98m placeholder "
                     "rejected). Footprint rectangle excludes porches, built proud.",
                texture="stone")

if __name__ == "__main__":
    main()

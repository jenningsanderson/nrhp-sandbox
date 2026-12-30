#!/usr/bin/env python3
"""MANUAL bespoke: Fort Peck Theatre (83001077), 1934.
Read S7 + Photos all 26pp sheet, zoomed exterior pp.1,3,5,23 (25 also).
Evidence: single-story wood-frame Swiss Chalet/Arts&Crafts, 145x74ft
(44.2x22.6m), brown-stained exterior, blue/green/red/maroon doors/sash/
shutters, chevron-patterned painted wood siding, bracketed eaves,
jig-sawed vergeboards/balusters, centred steep false dormer with
miniature balcony overlooking extended lower balcony, flanking
stairways from 2nd-level balcony to ground, sign band, recessed entry
+ ticket booth, multi-light flanking windows (photos), blank chevron
side walls with pilaster bays/small high windows, shed side door (p.1),
weathervane over false dormer.
Footprint OSM w206644731 rotated: front = SE short edge (pts7->0),
long axis NW; footprint 45.7x25.4m vs text 44.2x22.6 -- main box built
to text dims inside footprint, stairs/balcony account for extra width
(flagged). Overture ML height 8.03m ~ eave. Local frame: u across
front (NE+), v depth NW into building; plan = Cf + uf*u - nf*v.
No generator, no photo textures, sign band unlettered.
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
 {'gersId':'cbb15199-a367-4aff-9e88-cdca7b77aed7','version':2,
  'outline':[[-106.4502701,48.0076171],[-106.4508167,48.0078054],[-106.4509748,48.0076],[-106.450685,48.0075001],[-106.4507152,48.0074609],[-106.450538,48.0073999],[-106.4505065,48.0074408],[-106.4504269,48.0074134],[-106.4502701,48.0076171]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "83001077", "cbb15199-a367-4aff-9e88-cdca7b77aed7"
EAVE, PEAK = 7.9, 10.05
W2, LEN = 11.3, 44.2          # half width / length, text 74x145 ft
CF = (20.37, -9.31)           # front edge centre (pts7-pts0)
UF = (0.461, 0.887)           # along front, NE
NF = (0.887, -0.461)          # front outward, SE

def L(u, v):
    return [CF[0] + UF[0]*u - NF[0]*v, CF[1] + UF[1]*u - NF[1]*v]

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # ---- main box walls (text dims), log-like base strip ----
    sides = [((-W2, 0), (W2, 0)), ((W2, 0), (W2, LEN)),
             ((W2, LEN), (-W2, LEN)), ((-W2, LEN), (-W2, 0))]
    for (u0, v0), (u1, v1) in sides:
        a, bb = L(u0, v0), L(u1, v1)
        B.wall(a, bb, 0.55, "roof", 0, 0.06)
        B.wall(a, bb, EAVE, "wall", 0.55, 0)
        B.strip(a, bb, EAVE-0.42, EAVE-0.05, "accent", 0.16)  # bracketed eave band
    # eave brackets, front + sides near front
    for u in [x*1.9 for x in range(-5, 6)]:
        B.rect(L(-W2, 0), L(W2, 0), (u+W2)/(2*W2), 0.22, EAVE-0.95, EAVE-0.35,
               mat="accent", trim=False, mullions=0)
    # ---- shallow gable roof, ridge along v; gable ends front/rear ----
    for s in (1, -1):
        B.roof_quad("roof", (L(s*(W2+0.75), -0.7), EAVE), (L(s*(W2+0.75), LEN+0.7), EAVE),
                    (L(0, LEN+0.7), PEAK), (L(0, -0.7), PEAK))
    for v in (0, LEN):
        g.triangle("wall", P(L(0, v), PEAK), P(L(-W2, v), EAVE), P(L(W2, v), EAVE),
                   normal=[NF[0] if v == 0 else -NF[0], 0, -(NF[1] if v == 0 else -NF[1])])
    front = (L(-W2, 0), L(W2, 0))
    def fu(u): return (u + W2) / (2 * W2)
    # chevron diagonal battens on front side panels (accent strips)
    # chevron siding is texture-scale; not modeled as battens (render2 cross-hatch removed)
    # vertical board centre panel
    B.rect(front[0], front[1], 0.5, 7.6, 4.45, 8.6, mat="wall", trim=False, mullions=0)
    # ---- false dormer + miniature balcony + spire/weathervane ----
    df = (L(-1.65, -1.55), L(1.65, -1.55))
    for (u0, v0), (u1, v1) in [((-1.65, -1.55), (1.65, -1.55)),
                               ((1.65, -1.55), (1.65, 0.6)), ((-1.65, 0.6), (-1.65, -1.55))]:
        B.wall(L(u0, v0), L(u1, v1), 10.35, "wall", 6.1, 0)
    B.rect(df[0], df[1], 0.5, 0.95, 7.55, 9.75, mullions=0)   # dormer door/window
    # steep spire roof (4-sided pyramid approx via roof quads)
    apex = L(0, -0.45)
    for (u0, v0), (u1, v1) in [((-2.05, -1.9), (2.05, -1.9)), ((2.05, -1.9), (2.05, 0.95)),
                               ((2.05, 0.95), (-2.05, 0.95)), ((-2.05, 0.95), (-2.05, -1.9))]:
        g.triangle("roof", P(L(u0, v0), 10.35), P(L(u1, v1), 10.35), P(apex, 13.05))
    c = L(0, -0.45)
    g.cylinder("accent", [c[0], 13.0, -c[1]], 0.035, 1.7, segments=6)  # vane rod
    B.box("accent", c[0]-0.55, c[0]+0.55, c[1]-0.05, c[1]+0.05, 14.15, 14.55)
    # miniature balcony
    B.box("accent", 0, 0, 0, 0, 0, 0) if False else None
    for (u0, v0), (u1, v1) in [((-1.55, -2.35), (1.55, -2.35)),
                               ((1.55, -2.35), (1.55, -1.55)), ((-1.55, -1.55), (-1.55, -2.35))]:
        B.wall(L(u0, v0), L(u1, v1), 7.4, "accent", 6.55, 0)
    B.roof_quad("accent", (L(-1.7, -2.5), 6.55), (L(1.7, -2.5), 6.55),
                (L(1.7, -1.4), 6.55), (L(-1.7, -1.4), 6.55))
    # ---- extended lower balcony + sign band + supports ----
    balc = (L(-7.2, -1.75), L(7.2, -1.75))
    B.roof_quad("accent", (L(-7.4, -1.95), 3.42), (L(7.4, -1.95), 3.42),
                (L(7.4, 0.1), 3.42), (L(-7.4, 0.1), 3.42))     # balcony deck
    B.wall(balc[0], balc[1], 4.5, "accent", 3.42, 0)          # railing panel
    B.rect(balc[0], balc[1], 0.5, 9.6, 3.62, 4.38, mat="trim", trim=False, mullions=0)
    for s in (1, -1):  # balcony returns to stair landings
        B.wall(L(s*7.2, -1.75), L(s*11.0, -1.75), 4.5, "accent", 3.42, 0)
        B.roof_quad("accent", (L(s*7.2, -1.95), 3.42), (L(s*11.2, -1.95), 3.42),
                    (L(s*11.2, 0.1), 3.42), (L(s*7.2, 0.1), 3.42))
    for u in (-6.8, -3.4, 0, 3.4, 6.8):  # balcony posts/brackets
        p = L(u, -1.65)
        g.box("accent", [p[0], 1.7, -p[1]], [0.24, 3.4, 0.24])
    # ---- ground front: entry doors, ticket booth, flanking windows ----
    for u in (-4.6, -2.3, 2.3, 4.6):
        B.door(front[0], front[1], fu(u), w=1.35, h0=0.12, h1=2.75, double=True, transom=False)
    booth = (L(-1.0, -1.55), L(1.0, -1.55))
    for (u0, v0), (u1, v1) in [((-1.0, -1.55), (1.0, -1.55)),
                               ((1.0, -1.55), (1.0, 0)), ((-1.0, 0), (-1.0, -1.55))]:
        B.wall(L(u0, v0), L(u1, v1), 2.9, "accent", 0, 0)
    B.rect(booth[0], booth[1], 0.5, 1.25, 1.15, 2.45, mullions=1)
    for u in (-9.3, 9.3):  # multi-light flanking bays under balcony ends
        B.rect(front[0], front[1], fu(u), 2.5, 0.75, 2.9, mullions=3)
    for u in (-6.6, 6.6):
        B.rect(front[0], front[1], fu(u), 1.15, 0.95, 2.7, mullions=1)
    # ---- flanking stairways along both side walls, descending SE ----
    yaw = math.atan2(NF[1], NF[0])  # box yaw approx for stair treads
    for s in (1, -1):
        for i in range(11):
            v = 1.6 - i*0.58; h = 3.42 * (11-i) / 11
            p = L(s*(W2+0.85), v)
            g.box("accent", [p[0], h/2, -p[1]], [1.55, h, 0.6],
                  yaw=math.atan2(-UF[1], UF[0]))
        # sloped railing panel (outer side)
        a3 = P(L(s*(W2+1.65), 2.0), 4.35); b3 = P(L(s*(W2+1.65), -4.6), 0.95)
        c3 = P(L(s*(W2+1.65), -4.6), 0.25); d3 = P(L(s*(W2+1.65), 2.0), 3.5)
        g.quad("accent", a3, b3, c3, d3)
    # ---- side walls: pilaster bays, high windows, shed door SW ----
    for s in (1, -1):
        side = (L(s*W2, 0), L(s*W2, LEN))
        for v in range(6, 44, 6):
            B.rect(side[0], side[1], v/LEN, 0.34, 0.55, EAVE-0.45,
                   mat="roof", trim=False, mullions=0)
        B.rect(side[0], side[1], 4.5/LEN, 1.0, 5.6, 7.0, mullions=1)  # high window near front
        B.rect(side[0], side[1], 40/LEN, 1.0, 1.2, 2.6, mullions=1)   # rear window inference
    sw = (L(-W2, 0), L(-W2, LEN))
    B.door(sw[0], sw[1], 22/LEN, w=1.1, h0=0.1, h1=2.3, transom=False)  # shed door p.1
    B.roof_quad("roof", (L(-W2-0.85, 20.9), 2.75), (L(-W2-0.85, 23.1), 2.75),
                (L(-W2+0.1, 23.1), 3.15), (L(-W2+0.1, 20.9), 3.15))
    # rear: plain, service door + roof flue/vent (p.1)
    rear = (L(W2, LEN), L(-W2, LEN))
    B.door(rear[0], rear[1], 0.5, w=1.4, h0=0.1, h1=2.6, double=True, transom=False)
    for v, h in [(41.5, 11.6), (6.0, 11.15)]:
        p = L(0, v)
        g.box("accent", [p[0], (PEAK+h)/2, -p[1]], [0.55, h-PEAK+0.6, 0.55],
              yaw=math.atan2(-UF[1], UF[0]))
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Fort Peck Theatre", GERS, B,
        [0.46, 0.35, 0.26, 1], [0.33, 0.26, 0.21, 1], [0.50, 0.25, 0.21, 1],
        EAVE, 14.55,
        "Manual bespoke from S7+Photos pp.1,3,5,23: brown chevron Swiss "
        "Chalet theatre 44.2x22.6m text dims inside 45.7x25.4m footprint "
        "(flagged), shallow gable eave 7.9m peak 10.05m, false dormer/"
        "miniature balcony/spire/weathervane 14.55m, extended balcony sign "
        "band (unlettered), flanking side stairways, ticket booth, "
        "bracketed eaves. No generator, no photo textures.",
        texture="clapboard")

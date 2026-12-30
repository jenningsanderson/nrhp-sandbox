#!/usr/bin/env python3
"""MANUAL bespoke: Peter Yegen House (80002437), 209 S. 35th St, Billings,
1911, Colonial Revival. Read S7; viewed Photos pp.1,3,5 (captions 2,4,6:
West Elevation front, Southwest Elevation, Southeast Elevation).
Evidence: 35x50ft 2.5-story buff brick, brick expressed as quoins at
corners (alternating light/dark corner blocks in photos), double-hung
windows in asymmetrical patterns repeated basement/1st/2nd, cast stone
band separating basement from 1st floor, front porch same massing as
Christian Yegen across street but Doric columns (paired at corners and
flanking central entry, full-width, flat entablature roof inset under
2nd story), original wood-shingle hip roof with modillions supporting
roof (wide modillioned cornice), wide shed dormer centred on front slope
with 3 small windows, tall brick chimney on side slope, raised basement
with wide central entry steps + beveled leaded transom, basement windows.
Rear (SE photo): 1-story enclosed sunroom/porch + small shed addition.
FOOTPRINT: OSM diamond (rotated ~36deg, Billings diagonal grid) edges
13.4 (front SW) x 14.6m vs text 10.7x15.2m - depth matches, front width
~2.7m wider than 35ft (porch/steps/quoin measurement or OSM overdraw);
sculpted to footprint width, flagged. Principal facade = SW edge
(captioned West Elevation, street frontage), not longest edge.
Heights kept from Overture/manifest: eave 7.08, total 9.59 (hip ridge);
porch deck 1.1 (raised basement), porch roof 4.25.
Local: u along front NW->SE corner, v inward NE. u -6.7..6.7, v 0..14.4.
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
 {'gersId':'4924d724-4388-4498-9cd6-01cc95fbf83b','version':2,
  'outline':[[-108.510279,45.77444],[-108.510431,45.774362],[-108.510328,45.774265],[-108.510177,45.774343],[-108.510279,45.77444]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "80002437", "4924d724-4388-4498-9cd6-01cc95fbf83b"
# front edge (-9.9,1.0)->(-1.9,-9.7); inward NE normal
EU = (0.599, -0.801); EV = (0.801, 0.599); ORIGIN = (-5.9, -4.35)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 7.08, 9.59
U0, U1, V1 = -6.7, 6.7, 14.4

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    front = S(U0, 0, U1, 0); se = S(U1, 0, U1, V1)
    rear = S(U1, V1, U0, V1); nw = S(U0, V1, U0, 0)
    # main walls: front 2nd story flush; ground front recessed behind porch
    B.wall(front[0], front[1], EAVE, "wall", 4.25, 0)            # front upper
    gf = S(U0, 2.3, U1, 2.3)
    B.wall(gf[0], gf[1], 4.25, "wall", 0, 0)                     # front ground recessed
    for seg in (se, rear, nw):
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
    # porch side cheeks closing recess ends
    for u in (U0, U1):
        seg = S(u, 0, u, 2.3); B.wall(seg[0], seg[1], 4.25, "wall", 0, 0)
    for seg in (front, se, rear, nw):
        B.strip(seg[0], seg[1], 1.02, 1.28, "trim", 0.09)        # cast stone band
        B.strip(seg[0], seg[1], 0, 0.5, "trim", 0.05)            # basement base
    # modillioned cornice: frieze band + modillion blocks + crown, all faces
    for seg in (front, se, rear, nw):
        B.strip(seg[0], seg[1], EAVE-0.62, EAVE-0.18, "trim", 0.14)
        B.strip(seg[0], seg[1], EAVE-0.18, EAVE+0.10, "trim", 0.30)
        nn, L = B.outward(seg[0], seg[1])
        nmod = int(L/0.85)
        for i in range(nmod):
            B.rect(seg[0], seg[1], (i+0.5)/nmod, 0.20, EAVE-0.60, EAVE-0.20,
                   mat="wall", trim=False, mullions=0)
    # hip roof over rectangle (local coords), ridge along v at u=0
    ov = 0.42
    ru0, ru1 = -1.9, 1.9   # ridge half-width ends in u? ridge along v:
    # ridge segment u=0, v 3.4..11.0 at RIDGE; slopes to eaves
    B.roof_quad("roof", (T(U0-ov, -ov), EAVE), (T(U1+ov, -ov), EAVE),
                (T(0, 3.2), RIDGE), (T(0, 3.2), RIDGE))  # front hip triangle-ish
    g.triangle("roof", P(T(U0-ov, -ov), EAVE+0.05), P(T(U1+ov, -ov), EAVE+0.05),
               P(T(0, 3.2), RIDGE))
    g.triangle("roof", P(T(U1+ov, V1+ov), EAVE+0.05), P(T(U0-ov, V1+ov), EAVE+0.05),
               P(T(0, V1-3.2), RIDGE))
    B.roof_quad("roof", (T(U1+ov, -ov), EAVE), (T(U1+ov, V1+ov), EAVE),
                (T(0, V1-3.2), RIDGE), (T(0, 3.2), RIDGE))
    B.roof_quad("roof", (T(U0-ov, V1+ov), EAVE), (T(U0-ov, -ov), EAVE),
                (T(0, 3.2), RIDGE), (T(0, V1-3.2), RIDGE))
    # wide shed dormer centred front slope: cheeks, flat/shed cap, 3 windows
    dface = S(-2.5, 0.55, 2.5, 0.55)
    B.wall(dface[0], dface[1], 8.72, "wall", 7.2, 0)
    for u in (-2.5, 2.5):
        seg = S(u, 0.55, u, 2.6); B.wall(seg[0], seg[1], 8.55, "wall", 7.35, 0)
    B.roof_quad("roof", (T(-2.75, 0.3), 8.62), (T(2.75, 0.3), 8.62),
                (T(2.75, 2.9), 9.05), (T(-2.75, 2.9), 9.05))
    for t in (0.22, 0.5, 0.78):
        B.rect(dface[0], dface[1], t, 1.05, 7.42, 8.52, mullions=1)
    # tall brick chimney on SE slope (photo p.3) + smaller rear stack
    yaw = math.atan2(-EU[1], EU[0])
    for u, v, h in [(4.9, 6.5, 10.45), (-4.6, 11.5, 9.75)]:
        c = T(u, v)
        g.box("wall", [c[0], h-1.1, -c[1]], [0.85, 2.6, 0.85], yaw=yaw)
        g.box("trim", [c[0], h+0.28, -c[1]], [1.05, 0.18, 1.05], yaw=yaw)
    def at(u): return (u-U0)/(U1-U0)
    def atv(v): return v/V1
    # quoins: alternating trim blocks at 4 corners, both faces
    for seg, t in [(front, 0.012), (front, 0.988), (se, 0.012), (se, 0.988),
                   (rear, 0.012), (rear, 0.988), (nw, 0.012), (nw, 0.988)]:
        for k in range(7):
            h0 = 1.35 + k*0.78
            if h0 > EAVE-0.75: break
            B.rect(seg[0], seg[1], t, 0.52 if k % 2 else 0.38, h0, h0+0.5,
                   mat="trim", trim=False, mullions=0)
    # front 2nd floor: 3 wide windows (photo p.1)
    for u in (-4.1, 0, 4.1):
        B.rect(front[0], front[1], at(u), 1.85, 4.95, 6.55, mullions=2)
    # front ground (recessed): central door + transom, windows flanking
    B.door(gf[0], gf[1], at(0), w=1.25, h0=1.1, h1=3.55, double=True, transom=True)
    for u in (-4.1, 4.1):
        B.rect(gf[0], gf[1], at(u), 1.85, 1.75, 3.55, mullions=2)
    # basement windows front (below porch deck sides) + sides
    for u in (-4.6, 4.6):
        B.rect(front[0], front[1], at(u), 1.5, 0.32, 0.92, mullions=1)
    # porch: deck/basement podium, entablature roof, paired Doric columns
    # podium front+sides as walls; deck slab via roof quad at 1.1
    B.wall(front[0], front[1], 1.1, "trim", 0, 0.02)
    B.roof_quad("trim", (T(U0, 0), 1.1), (T(U1, 0), 1.1),
                (T(U1, 2.3), 1.1), (T(U0, 2.3), 1.1))
    B.strip(front[0], front[1], 3.88, 4.28, "trim", 0.16)        # entablature
    B.strip(front[0], front[1], 4.28, 4.42, "trim", 0.30)        # porch crown
    for seg in (S(U0, 0, U0, 2.3), S(U1, 2.3, U1, 0)):
        B.strip(seg[0], seg[1], 3.88, 4.42, "trim", 0.16)
    for u in (-6.25, -5.75, -1.55, -1.05, 1.05, 1.55, 5.75, 6.25):
        c = T(u, 0.38)
        B.column(c[0], c[1], 1.1, 3.92, r=0.14)                  # Doric pairs
    # porch railing between outer columns (photo: iron rail right bay)
    for u0_, u1_ in [(-5.75, -1.55), (1.55, 5.75)]:
        seg = S(u0_, 0.38, u1_, 0.38)
        B.strip(seg[0], seg[1], 1.95, 2.05, "accent", 0.0)
        for i in range(8):
            B.rect(seg[0], seg[1], (i+0.5)/8, 0.04, 1.15, 1.95,
                   mat="accent", trim=False, mullions=0)
    # wide central steps through podium
    B.steps(front[0], front[1], 0.5, w=2.6, top=1.1, n=6)
    for u in (-1.65, 1.65):                                      # step cheek piers
        c = T(u, -0.35)
        g.box("trim", [c[0], 0.75, -c[1]], [0.5, 1.5, 0.5], yaw=yaw)
    # SE side (photo p.3): asymmetrical windows repeated floors + basement
    for v, w_ in [(3.2, 1.1), (6.4, 1.7), (10.2, 1.1), (12.6, 0.9)]:
        B.rect(se[0], se[1], atv(v), w_, 4.95, 6.5, mullions=1)
        B.rect(se[0], se[1], atv(v), w_, 1.8, 3.6, mullions=1)
        B.rect(se[0], se[1], atv(v), w_*0.8, 0.35, 0.95, mullions=0)
    # NW side: similar, offset pattern
    for v, w_ in [(4.2, 1.5), (8.0, 1.0), (11.6, 1.6)]:
        B.rect(nw[0], nw[1], 1-atv(v), w_, 4.95, 6.5, mullions=1)
        B.rect(nw[0], nw[1], 1-atv(v), w_, 1.8, 3.6, mullions=1)
        B.rect(nw[0], nw[1], 1-atv(v), w_*0.8, 0.35, 0.95, mullions=0)
    # rear: windows + 1-story enclosed sunroom (SE photo) + shed addition
    for u in (-4.2, 0.4):
        B.rect(rear[0], rear[1], 1-at(u), 1.5, 4.95, 6.5, mullions=1)
        B.rect(rear[0], rear[1], 1-at(u), 1.5, 1.8, 3.6, mullions=1)
    sun = [S(5.9, V1+2.0, 1.4, V1+2.0), S(1.4, V1+2.0, 1.4, V1), S(5.9, V1, 5.9, V1+2.0)]
    for seg in sun:
        B.wall(seg[0], seg[1], 3.55, "trim", 0, 0)
    B.roof_quad("roof", (T(6.15, V1+2.25), 3.62), (T(1.15, V1+2.25), 3.62),
                (T(1.15, V1-0.1), 4.05), (T(6.15, V1-0.1), 4.05))
    for t in (0.2, 0.5, 0.8):
        B.rect(sun[0][0], sun[0][1], t, 1.25, 1.55, 3.25, mullions=1)
    shed = [S(6.6, V1+3.4, 4.3, V1+3.4), S(4.3, V1+3.4, 4.3, V1+2.0),
            S(6.6, V1+2.0, 6.6, V1+3.4)]
    for seg in shed:
        B.wall(seg[0], seg[1], 2.45, "trim", 0, 0)
    B.roof_quad("roof", (T(6.8, V1+3.6), 2.52), (T(4.1, V1+3.6), 2.52),
                (T(4.1, V1+1.9), 2.95), (T(6.8, V1+1.9), 2.95))
    B.rect(shed[0][0], shed[0][1], 0.5, 0.8, 1.1, 2.0, mullions=0)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Yegen, Peter, House", GERS, B,
        [0.86, 0.75, 0.56, 1], [0.32, 0.29, 0.27, 1], [0.16, 0.20, 0.24, 1],
        EAVE, RIDGE,
        "Manual bespoke from S7 and Photos pp.1,3,5 viewed (West/SW/SE "
        "elevations). 2.5-story buff brick Colonial Revival, quoins, cast "
        "stone basement band, full-width inset porch with paired Doric "
        "columns, raised basement + wide steps, modillioned cornice, hip "
        "roof with wide front shed dormer (3 windows), tall side chimney, "
        "rear enclosed sunroom. Eave 7.08/ridge 9.59 kept from Overture. "
        "Footprint front edge 13.4m vs text 35ft/10.7m width - flagged; "
        "depth 14.6 vs 50ft/15.2m matches. No generator/photo textures.",
        texture="brick")

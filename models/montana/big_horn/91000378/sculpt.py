#!/usr/bin/env python3
"""MANUAL bespoke: Reno Apartments (91000378), Hardin, 1919, Prairie Commercial.
Read Section 7 + Photos pp.1,3 (captions 2,4: front-west/side-south;
garage front-west/south end).
Evidence: two-story brick-bearing-wall rectangular apartment block on
concrete foundation, flared hipped asphalt roof, wide eaves; front (west)
three bays: central entry with pair of 6-over-1 windows above, flanked
each side/floor by triplicate windows (6-over-1 pair flanking 8-over-1);
side elevations: near-centre triplicate-ish groupings plus single
6-over-1 windows (photo p.1 south: single, triple, single, single);
rowlock sills, steel lintels, second-floor sills extend as continuous
string course, basement soldier-course belt, basement 8-over-1 windows
in light wells; concrete stoop with paneled guardrails/newells, flat
roof on brick columns sheltering entry, wood door with four-pane
sidelights; centrally located brick chimney, corbelled top, concrete cap.
Rear porch re-sided (simulation brick north / plywood south) - modeled
as plain rear porch block. Contributing wood-frame garage at rear of lot
(photo p.3, hipped, 4 stalls + shed 5th) is a separate building: NOT
modeled, flagged.
FOOTPRINT FLAG: Overture ML polygon is L-shaped 23.9x13.8 m: main block
18.8 (E-W) x 13.4 (N-S) m plus a 5.0x7.9 m SE rear wing merged in
(garage/rear-porch mass). Model is the 18.8x13.4 m apartment block only,
front west; SE wing excluded. Match confidence low/provisional in
manifest, but front-west/south-side photo + address agree with block.
Heights: ML 5.30 m / manifest eave 5.3 total 9.97 m cannot both hold
(4.7 m hip rise); eave 7.1 m (basement + 2 floors), ridge 9.7 m,
chimney 10.57 m by photo proportion.
Local: u south(-) -> north(+) along west front, v west front(-) -> east
rear(+); origin at main-block centre (-1.6, 0.25) in footprint coords.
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
 {'gersId':'bded8cdd-af32-4da5-a4f9-5cd40a8a5404','version':4,
  'outline':[[-107.6070375,45.7360553],[-107.6070992,45.7360545],[-107.6071005,45.7361051],[-107.6073429,45.7361019],[-107.6073396,45.7359803],[-107.6070356,45.7359842],[-107.6070375,45.7360553]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "91000378", "bded8cdd-af32-4da5-a4f9-5cd40a8a5404"
EU = (0.019, 0.9998)     # north along front
EV = (0.9998, -0.019)    # east, inward
ORIGIN = (-1.6, 0.25)

def T(u, v):
    return [ORIGIN[0] + u * EU[0] + v * EV[0],
            ORIGIN[1] + u * EU[1] + v * EV[1]]

def S(u0, v0, u1, v1):
    return T(u0, v0), T(u1, v1)

EAVE, RIDGE = 7.1, 9.7
U0, U1, V0, V1 = -6.7, 6.7, -9.4, 9.4   # S,N front corners; W front, E rear

def build():
    pts, _b = footprint(GERS)
    B = Builder([T(U0, V0), T(U1, V0), T(U1, V1), T(U0, V1)])
    g = B.g

    def wall(u0, v0, u1, v1, h=EAVE, h0=0.0, mat="wall", off=0.0):
        a, b = S(u0, v0, u1, v1)
        B.wall(a, b, h, mat, h0, off)
        return a, b

    def win(seg, t, w, h0, h1, mullions=0):
        a, b = seg
        # steel lintel (trim) + rowlock sill via rect trim frame
        B.rect(a, b, t, w, h0, h1, mat="accent", trim=True, mullions=mullions)

    def triple(seg, t, h0, h1):
        """6-over-1 pair flanking wider 8-over-1 (front/side groupings)."""
        a, b = seg
        n, L = B.outward(a, b)
        for dt, w in ((-1.05, 0.78), (0.0, 0.95), (1.05, 0.78)):
            win(seg, t + dt / L, w, h0, h1)

    front = wall(U0, V0, U1, V0)          # west, S->N
    south = wall(U0, V1, U0, V0)          # south, E->W (t from rear)
    north = wall(U1, V0, U1, V1)          # north, W->E
    rear = wall(U1, V1, U0, V1)           # east, N->S
    for seg in (front, south, north, rear):
        B.strip(seg[0], seg[1], 0, 1.05, "trim", 0.05)      # concrete base
        B.strip(seg[0], seg[1], 1.05, 1.28, "wall", 0.1)    # basement belt
        B.strip(seg[0], seg[1], 4.42, 4.62, "trim", 0.09)   # string course
        B.strip(seg[0], seg[1], 6.82, EAVE, "trim", 0.14)   # eave soffit band

    # ---- flared hipped roof: flare stage + main hip, wide eaves ----
    def hip_stage(u0, u1, v0, v1, h0, iu, iv, h1):
        # rectangle (u,v) at h0 -> inset rectangle at h1, ridge along v
        a = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
        b = [(u0 + iu, v0 + iv), (u1 - iu, v0 + iv),
             (u1 - iu, v1 - iv), (u0 + iu, v1 - iv)]
        for k in range(4):
            p, q = a[k], a[(k + 1) % 4]
            r, s = b[(k + 1) % 4], b[k]
            B.roof_quad("roof", (T(*p), h0), (T(*q), h0),
                        (T(*r), h1), (T(*s), h1))
        return b
    # eave overhang 0.85 m, flare rises gently then steepens
    hip_stage(U0 - 0.85, U1 + 0.85, V0 - 0.85, V1 + 0.85, EAVE, 0.55, 0.55, 7.78)
    hip_stage(U0 - 0.3, U1 + 0.3, V0 - 0.3, V1 + 0.3, 7.78, 6.95, 5.1, RIDGE)
    # ridge cap slab
    c0, c1 = T(0, V0 + 5.5), T(0, V1 - 5.5)
    yaw = math.atan2(-EV[1], EV[0])
    mid = [(c0[0] + c1[0]) / 2, (c0[1] + c1[1]) / 2]
    g.box("roof", [mid[0], RIDGE + 0.03, -mid[1]], [9.2, 0.12, 0.5], yaw=yaw)

    # ---- front (west) fenestration: 3 bays ----
    def at_front(u):
        return (u - U0) / (U1 - U0)
    for uc in (-4.35, 4.35):
        triple(front, at_front(uc), 1.7, 3.55)    # ground triplicate
        triple(front, at_front(uc), 4.7, 6.55)    # second triplicate
    # central pair above entry
    a, b = front
    n, L = B.outward(a, b)
    for dt in (-0.55, 0.55):
        win(front, at_front(0) + dt / L, 0.85, 4.7, 6.55)
    # entry door + four-pane sidelights
    B.door(a, b, at_front(0), w=1.15, h0=1.05, h1=3.35, transom=False)
    for dt in (-1.05, 1.05):
        win(front, at_front(0) + dt / L, 0.5, 1.35, 3.3, mullions=0)
    # basement windows front
    for uc in (-4.35, 4.35):
        win(front, at_front(uc), 1.3, 0.35, 0.95, mullions=1)

    # ---- entry stoop: concrete, paneled guardrails, flat roof, brick cols ----
    # stoop platform + steps west of front (v < V0)
    def box_uv(u0, u1, v0, v1, h0, h1, mat="trim"):
        c = T((u0 + u1) / 2, (v0 + v1) / 2)
        g.box(mat, [c[0], (h0 + h1) / 2, -c[1]],
              [v1 - v0, h1 - h0, u1 - u0], yaw=yaw)
    box_uv(-1.9, 1.9, V0 - 1.75, V0, 0, 1.05)                 # stoop block
    for i in range(3):                                        # front steps
        box_uv(-0.95, 0.95, V0 - 1.75 - (3 - i) * 0.34,
               V0 - 1.75 - (2 - i) * 0.34, 0, 0.28 + i * 0.26)
    for side in (-1, 1):                                      # guardrails
        u = side * 1.78
        box_uv(u - 0.12, u + 0.12, V0 - 1.75, V0 - 0.1, 1.05, 1.95)
        box_uv(u - 0.2, u + 0.2, V0 - 1.85, V0 - 1.55, 1.05, 2.15)  # newell
    box_uv(-2.25, 2.25, V0 - 2.05, V0 + 0.1, 3.62, 3.85, mat="roof")  # flat roof
    for side in (-1, 1):                                      # brick columns
        c = T(side * 1.68, V0 - 1.8)
        g.box("wall", [c[0], 2.33, -c[1]], [0.42, 2.56, 0.42], yaw=yaw)

    # ---- side elevations (south photo p.1; north mirrored, text) ----
    # south seg t: 0 at rear (E), 1 at front (W); v = V1 - t*(V1-V0)
    def at_south(v):
        return (V1 - v) / (V1 - V0)
    def at_north(v):
        return (v - V0) / (V1 - V0)
    for seg, at in ((south, at_south), (north, at_north)):
        win(seg, at(-7.6), 0.85, 1.7, 3.55)
        win(seg, at(-7.6), 0.85, 4.7, 6.55)
        triple(seg, at(-2.2), 1.7, 3.55)
        triple(seg, at(-2.2), 4.7, 6.55)
        for v in (2.6, 6.4):
            win(seg, at(v), 0.85, 1.7, 3.55)
            win(seg, at(v), 0.85, 4.7, 6.55)
        for v in (-7.6, -2.2, 2.6, 6.4):
            win(seg, at(v), 0.95, 0.35, 0.95)

    # ---- rear (east): plain windows + re-sided porch block ----
    def at_rear(u):
        return (U1 - u) / (U1 - U0)
    for uc in (-4.4, 4.4):
        win(rear, at_rear(uc), 0.9, 1.7, 3.55)
        win(rear, at_rear(uc), 0.9, 4.7, 6.55)
    # rear porch, centre, two levels, flat-ish roof (altered siding: trim)
    porch = wall(1.9, V1 + 1.35, -1.9, V1 + 1.35, h=5.9, mat="wall")
    wall(-1.9, V1 + 1.35, -1.9, V1, h=5.9, mat="wall")
    wall(1.9, V1, 1.9, V1 + 1.35, h=5.9, mat="wall")
    B.roof_quad("roof", (T(-2.05, V1 + 1.5), 5.95), (T(2.05, V1 + 1.5), 5.95),
                (T(2.05, V1 - 0.1), 6.35), (T(-2.05, V1 - 0.1), 6.35))
    win(porch, 0.28, 0.95, 1.6, 3.2)
    win(porch, 0.72, 0.95, 4.35, 5.55)
    a, b = porch
    B.door(a, b, 0.72, w=0.95, h0=0.35, h1=2.5, transom=False)

    # ---- central brick chimney, corbelled top, concrete cap ----
    c = T(0.4, 0.6)
    g.box("wall", [c[0], 9.65, -c[1]], [1.0, 1.9, 1.0], yaw=yaw)
    g.box("wall", [c[0], 10.32, -c[1]], [1.18, 0.24, 1.18], yaw=yaw)
    g.box("trim", [c[0], 10.5, -c[1]], [1.24, 0.14, 1.24], yaw=yaw)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Reno Apartments", GERS, B,
                [0.58, 0.36, 0.29, 1], [0.36, 0.34, 0.33, 1],
                [0.17, 0.21, 0.25, 1], EAVE, 10.57,
                "Manual bespoke from S7+Photos pp.1,3 viewed. Two-story "
                "brick Prairie Commercial, flared hipped roof wide eaves, "
                "front-west 3 bays triplicate 6/8-over-1 windows, string "
                "course + basement belt, stoop with paneled guardrails, "
                "flat entry roof on brick columns, corbelled chimney, "
                "rear porch. Contributing garage excluded. Footprint ML "
                "L-shape merges SE rear wing - model 18.8x13.4m block "
                "only (flagged). Eave 7.1m ridge 9.7m chimney 10.57m "
                "photo proportion; ML heights rejected. No generator, "
                "no photo textures.",
                texture="brick")

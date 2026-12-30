#!/usr/bin/env python3
"""MANUAL bespoke: US Post Office and Courthouse--Glasgow Main (86000679).
Read Section 7 + Photos pp.1 (front, view S),3 (front+east, view SE),
5 (front+west, view SW); captions pp.2,4,6.
Evidence: three stories on raised/full basement, Starved Classicism;
buff brick, Montana travertine detailing, granite basement/entry stairs/
landing/flanking buttresses; flat built-up roof; front (north) flat
symmetrical: slightly recessed travertine central section, 3 central
bays divided by four flat fluted piers (partial piers at junctures),
two-bayed end wings; 3 entry bays center (central blocked) with double
aluminum glass doors, transom bar + 6-light transom; incised inscription
in travertine band over entries (modeled blank, no lettering); first
floor end windows double-hung 6/9, travertine sill + recessed panel to
granite; flat travertine belt course between 1st/2nd; 2nd/3rd seven
bays aligned, 6/6 sash linked by plain wooden spandrels; plain frieze
with four incised circles over piers; simple molded cornice; wide flat
travertine entablature course ties end wings. East/west identical five
bays (west center 1st partly bricked, center 2nd paired 2/2; east
north-corner 1971 door+ramp). Rear (south) seven bays, square brick
chimney between 2nd/3rd western bays, central triple-hung courtroom
windows spanning 2nd-3rd, mail platform at east corner with flat metal
roof+marquee, fire escapes at SE bays.
Footprint: Overture/OSM rectangle 28.33 x 19.06 m (extra collinear
point on front edge), front = NE long edge; used as-is.
Heights: raised basement 1.4 + tall first floor to belt 5.6 + upper
floors to frieze 13.1 + cornice 14.9 by photo proportion (26-ft
courtroom ceiling spans upper floors). Manifest 9.6 m overture-floors
(3 x 3.2) rejected as too low, flagged.
Local: u along front NW(-)..SE(+)? u+ toward SE corner, v front->rear SW.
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
 {'gersId':'18ff148e-f350-46ea-ae3d-f4213d99135f','version':1,
  'outline':[[-106.6388423,48.1945297],[-106.6389584,48.1943759],[-106.6386169,48.1942613],[-106.6385007,48.1944151],[-106.6386721,48.1944726],[-106.6388423,48.1945297]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "86000679", "18ff148e-f350-46ea-ae3d-f4213d99135f"
W, D = 28.33, 19.06
BASE, BELT, FRIEZE, TOP = 1.4, 5.6, 13.1, 14.9

def build():
    pts, b = footprint(GERS)
    # front edge pts[3]->pts[0] (NE long edge); u toward pts[3] (SE), v inward SW
    e = [pts[3][0] - pts[0][0], pts[3][1] - pts[0][1]]
    L = math.hypot(*e); EU = (e[0] / L, e[1] / L)
    EV = (-EU[1], EU[0])
    if EV[0] * (0 - pts[0][0]) + EV[1] * (0 - pts[0][1]) < 0:
        EV = (-EV[0], -EV[1])
    def T(u, v): return [u * EU[0] + (v - D / 2) * EV[0],
                         u * EU[1] + (v - D / 2) * EV[1]]
    def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    B = Builder([T(-W/2, 0), T(W/2, 0), T(W/2, D), T(-W/2, D)]); g = B.g
    yaw = math.atan2(-EU[1], EU[0])

    front = S(-W/2, 0, W/2, 0)
    rear = S(W/2, D, -W/2, D)
    east = S(W/2, 0, W/2, D)      # u+ side
    west = S(-W/2, D, -W/2, 0)
    faces = [front, rear, east, west]
    for seg in faces:
        B.wall(seg[0], seg[1], TOP - 0.35, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, BASE, "roof", 0.07)              # granite basement
        B.strip(seg[0], seg[1], BASE, BASE + 0.16, "trim", 0.10)    # granite cap
        B.strip(seg[0], seg[1], BELT, BELT + 0.28, "trim", 0.21)    # belt course
        B.strip(seg[0], seg[1], FRIEZE, TOP - 0.35, "trim", 0.10)   # frieze/entablature
        B.strip(seg[0], seg[1], TOP - 0.35, TOP, "trim", 0.24)      # molded cornice
    # flat roof slab behind parapet
    a, bb, c, d = T(-W/2 + .3, .3), T(W/2 - .3, .3), T(W/2 - .3, D - .3), T(-W/2 + .3, D - .3)
    g.quad("roof", P(a, TOP - 0.30), P(bb, TOP - 0.30), P(c, TOP - 0.30), P(d, TOP - 0.30),
           u=10, v=7, normal=[0, 1, 0])
    # basement windows
    for seg, n in [(front, 7), (rear, 7), (east, 5), (west, 5)]:
        for i in range(n):
            B.rect(seg[0], seg[1], (i + .5) / n, 0.95, 0.42, 1.18, mullions=1)

    def pane(seg, t, w, h0, h1, off):
        B.poly(seg[0], seg[1], t, w + 0.16, [(-.5, h0 - .05), (.5, h0 - .05),
                                             (.5, h1 + .05), (-.5, h1 + .05)], "trim", off)
        B.poly(seg[0], seg[1], t, w, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)],
               "accent", off + 0.02)
        n, Lf = B.outward(seg[0], seg[1])
        for k in (-1, 1):
            B.poly(seg[0], seg[1], t + k * w / 6 / Lf, 0.06,
                   [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], "trim", off + 0.04)
        B.poly(seg[0], seg[1], t, w, [(-.5, (h0 + h1) / 2 - .035), (.5, (h0 + h1) / 2 - .035),
                                      (.5, (h0 + h1) / 2 + .035), (-.5, (h0 + h1) / 2 + .035)],
               "trim", off + 0.04)
    def upper_window(seg, t, w=1.25, off=0.055):
        # linked 2nd+3rd windows with wooden spandrel between
        pane(seg, t, w, 6.45, 9.15, off)
        B.poly(seg[0], seg[1], t, w + 0.10, [(-.5, 9.15), (.5, 9.15), (.5, 9.85), (-.5, 9.85)],
               "accent", off + 0.01)
        pane(seg, t, w, 9.85, 12.55, off)
    def first_window(seg, t, w=1.35, off=0.055):
        B.poly(seg[0], seg[1], t, w + 0.12, [(-.5, BASE + .18), (.5, BASE + .18),
                                             (.5, 2.05), (-.5, 2.05)], "trim", off + 0.035)
        pane(seg, t, w, 2.05, 5.05, off)

    # --- front: projecting end wings, recessed travertine center ---
    for u0, u1 in [(-W/2, -6.1), (6.1, W/2)]:
        seg = S(u0, 0, u1, 0)
        B.wall(seg[0], seg[1], FRIEZE, "wall", BASE, 0.14)
    seg = S(-6.1, 0, 6.1, 0)
    B.wall(seg[0], seg[1], FRIEZE, "trim", BASE, 0.04)   # travertine center
    bays = [-12.0, -8.0, -4.0, 0.0, 4.0, 8.0, 12.0]
    def tf(u): return (u + W / 2) / W
    for u in bays:
        upper_window(front, tf(u), off=0.20 if abs(u) > 6.1 else 0.055)
    for u in (-12.0, -8.0, 8.0, 12.0):
        first_window(front, tf(u), off=0.20)
    # fluted piers between central bays + partial piers at junctures
    for u in (-6.0, -2.0, 2.0, 6.0):
        B.poly(front[0], front[1], tf(u), 0.85,
               [(-.5, BELT + .28), (.5, BELT + .28), (.5, FRIEZE), (-.5, FRIEZE)], "trim", 0.16)
        for du in (-0.24, 0.0, 0.24):   # fluting grooves
            B.poly(front[0], front[1], tf(u + du), 0.07,
                   [(-.5, BELT + .45), (.5, BELT + .45), (.5, FRIEZE - .15), (-.5, FRIEZE - .15)],
                   "wall", 0.185)
        B.disc(front[0], front[1], tf(u), 0.55, (FRIEZE + TOP) / 2 - 0.1,
               mat="wall", off=0.13, ring=True)   # incised circle in frieze
    # entries: three double doors w/ transoms, center blocked
    for u in (-4.0, 0.0, 4.0):
        if u == 0.0:
            B.poly(front[0], front[1], tf(u), 1.85,
                   [(-.5, BASE), (.5, BASE), (.5, 4.35), (-.5, 4.35)], "wall", 0.09)
        else:
            B.door(front[0], front[1], tf(u), w=1.85, h0=BASE, h1=4.35,
                   double=True, transom=False)
        B.rect(front[0], front[1], tf(u), 1.85, 4.52, 5.18, mullions=2)  # 6-light transom
        B.poly(front[0], front[1], tf(u), 2.05,
               [(-.5, 4.35), (.5, 4.35), (.5, 4.52), (-.5, 4.52)], "accent", 0.10)
    # inscription band over entries (blank)
    B.poly(front[0], front[1], 0.5, 11.6,
           [(-.5, 5.22), (.5, 5.22), (.5, BELT), (-.5, BELT)], "trim", 0.09)
    # entry landing, granite steps, flanking buttresses + globe lamps
    B.steps(front[0], front[1], 0.5, w=7.5, top=BASE, n=5)
    for u in (-6.6, 6.6):
        c = T(u, -0.55)
        g.box("roof", [c[0], BASE / 2 + 0.25, -c[1]], [0.85, BASE + 0.5, 0.85], yaw=yaw)
        B.column(c[0], c[1], BASE + 0.5, BASE + 1.55, r=0.055, mat="accent")
        B.disc(front[0], front[1], tf(u), 0.34, BASE + 1.78, mat="trim", off=0.62)

    # --- sides: five bays ---
    for seg, is_east in [(east, True), (west, False)]:
        # seg parameter t: east front->rear, west rear->front
        for i in range(5):
            t = (i + .5) / 5
            upper_window(seg, t, w=1.2)
            if is_east and i == 0:
                B.door(seg[0], seg[1], t, w=1.05, h0=0.55, h1=2.95, transom=False)  # 1971 door
                B.steps(seg[0], seg[1], t, w=1.6, top=0.55, n=3)
            elif not is_east and i == 2:
                # partly bricked center window, small swing window
                B.poly(seg[0], seg[1], t, 1.35, [(-.5, 2.05), (.5, 2.05), (.5, 5.05), (-.5, 5.05)],
                       "wall", 0.08)
                B.rect(seg[0], seg[1], t, 0.8, 2.9, 4.3, mullions=0)
            else:
                first_window(seg, t, w=1.25)
    # west center 2nd paired 2/2 (overlay mullion emphasis)
    B.rect(west[0], west[1], 0.5, 0.16, 6.45, 9.15, mat="trim", trim=False, mullions=0)

    # --- rear: seven bays, courtroom tall center, chimney, platform ---
    def tr(u): return (W / 2 - u) / W   # rear seg runs u+ -> u-
    for u in bays:
        if abs(u) <= 4.0:
            B.rect(rear[0], rear[1], tr(u), 1.5, 6.45, 12.55, mullions=2)  # triple-hung courtroom
            B.rect(rear[0], rear[1], tr(u), 0.95, 2.05, 5.05, mullions=1)
        else:
            upper_window(rear, tr(u))
            first_window(rear, tr(u))
    # square brick chimney between 2nd/3rd western bays (u=-10)
    c = T(-10.0, D - 0.35)
    g.box("wall", [c[0], (TOP + 2.2) / 2, -c[1]], [1.25, TOP + 2.2, 1.25], yaw=yaw)
    g.box("trim", [c[0], TOP + 2.05, -c[1]], [1.5, 0.3, 1.5], yaw=yaw)
    # mail platform at east corner (u+ end of rear): slab, posts, flat roof, marquee
    pc = T(W/2 - 2.6, D + 1.55)
    g.box("roof", [pc[0], 0.62, -pc[1]], [5.6, 1.24, 3.1], yaw=yaw)
    rc = T(W/2 - 2.6, D + 1.85)
    g.box("accent", [rc[0], 4.35, -rc[1]], [5.9, 0.18, 3.9], yaw=yaw)
    for du, dv in [(-2.6, 3.1), (2.6, 3.1), (-2.6, 0.5), (2.6, 0.5)]:
        cc = T(W/2 - 2.6 + du, D + dv)
        B.column(cc[0], cc[1], 1.24, 4.28, r=0.09, mat="accent", square=True)
    B.door(rear[0], rear[1], tr(W/2 - 2.6), w=1.7, h0=1.24, h1=3.85, double=True, transom=False)
    # fire escape platforms at SE rear bay (u=12), 2nd/3rd floors
    for h in (6.35, 9.75):
        cc = T(12.0, D + 0.55)
        g.box("accent", [cc[0], h, -cc[1]], [2.0, 0.09, 1.05], yaw=yaw)
        cc2 = T(12.0, D + 1.05)
        g.box("accent", [cc2[0], h + 0.95, -cc2[1]], [2.0, 0.07, 0.07], yaw=yaw)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "US Post Office and Courthouse--Glasgow Main", GERS, B,
                [0.83, 0.72, 0.54, 1], [0.38, 0.37, 0.36, 1], [0.15, 0.19, 0.23, 1],
                TOP, TOP + 2.2,
                "Manual bespoke from Section 7 + Photos pp.1,3,5 viewed. Starved "
                "Classicism buff brick, recessed travertine center with fluted piers "
                "and frieze medallions, granite raised basement, belt course, linked "
                "upper windows with spandrels, 7-bay front/rear, 5-bay sides, rear "
                "chimney, mail platform, fire escape. Cornice 14.9m by photo "
                "proportion (manifest overture-floors 9.6m rejected); chimney top "
                "17.1m. Footprint rectangle 28.33x19.06m used as-is, front NE edge. "
                "No generator, no photo textures, inscription band blank.",
                texture="brick")

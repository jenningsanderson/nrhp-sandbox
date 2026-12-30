#!/usr/bin/env python3
"""MANUAL bespoke: Troy Jail (06001179), 1924, 316 E. Yaak Ave., Troy.
Read Section 7 + Photos pp.1,3,5,7 (exteriors),9 interior; captions
pp.2,4,6,8,10. Evidence: 20x40 ft poured-concrete compact building;
nonoriginal corrugated metal roof slopes gently to rear, visible only
from rear; east facade on Yaak Ave: two 30-in double-hung windows
screened with steel mesh flanking central heavy door (only ingress);
concrete pediment-shaped lintels; TROY JAIL stamped in recessed panel
above door beneath bracketed concrete cornice; north side three-stepped
parapet, single 1x1 ft barred vent at west third; west rear unadorned;
south side mirrors stepped parapet, two ceiling-high 21-in barred
windows on western portion, filled stovepipe opening east portion.
Photos: white-painted concrete, dark shuttered/meshed facade windows,
recessed name panel (modeled blank, no lettering), dark cornice
brackets, stepped side parapets descending to rear.
FOOTPRINT FLAG (MAJOR): matched Overture polygon is the Troy Fire
Department building (21x42 m, named as such in Overture), NOT the
6.1x12.2 m jail. Model is the evidence-form jail centered on the
polygon centroid, facade facing ESE along the street grid implied by
the polygon axes; polygon itself is not filled.
Heights by photo proportion: front parapet/cornice 4.35 m, rear
parapet 3.75 m. Overture ML height 5.05 m belongs to fire dept.
Local: u along facade (NNE), v front(0)->rear(12.2) toward WNW.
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
 {'gersId':'33ae7394-73a8-4ac0-9236-d039abc0b784','version':2,
  'outline':[[-115.8901781,48.4628177],[-115.8899099,48.4628874],[-115.8901191,48.4632414],[-115.8903873,48.4631717],[-115.8901781,48.4628177]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "06001179", "33ae7394-73a8-4ac0-9236-d039abc0b784"
W, D = 6.10, 12.19            # 20 x 40 ft
FRONT_H, REAR_H = 4.35, 3.75

def build():
    pts, b = footprint(GERS)
    # street grid from polygon long axis (NNE); facade faces ESE
    e = [pts[2][0] - pts[1][0], pts[2][1] - pts[1][1]]
    L = math.hypot(*e); EU = (e[0] / L, e[1] / L)          # along facade, NNE
    EV = (-EU[1], EU[0])                                    # inward, WNW
    def T(u, v): return [u * EU[0] + (v - D / 2) * EV[0],
                         u * EU[1] + (v - D / 2) * EV[1]]
    def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    B = Builder([T(-W/2, 0), T(W/2, 0), T(W/2, D), T(-W/2, D)]); g = B.g
    yaw = math.atan2(-EU[1], EU[0])

    front = S(-W/2, 0, W/2, 0)
    rear = S(W/2, D, -W/2, D)
    north = S(W/2, 0, W/2, D)     # u=+W/2 side
    south = S(-W/2, D, -W/2, 0)
    # front + rear walls
    B.wall(front[0], front[1], FRONT_H, "wall", 0, 0)
    B.wall(rear[0], rear[1], REAR_H, "wall", 0, 0)
    # side walls in three stepped parapet sections descending to rear
    steps = [(0, 4.1, FRONT_H), (4.1, 8.2, 4.05), (8.2, D, REAR_H)]
    for side_u, flip in [(W/2, False), (-W/2, True)]:
        for v0, v1, h in steps:
            seg = S(side_u, v1, side_u, v0) if flip else S(side_u, v0, side_u, v1)
            B.wall(seg[0], seg[1], h, "wall", 0, 0)
            B.strip(seg[0], seg[1], h - 0.14, h, "trim", 0.07)   # parapet cap
    # form-board lines on concrete (photos show horizontal board marks)
    for seg, hmax in [(north, FRONT_H), (south, FRONT_H), (rear, REAR_H)]:
        h = 0.55
        while h < hmax - 0.25:
            B.strip(seg[0], seg[1], h, h + 0.025, "trim", 0.015)
            h += 0.55
    # corrugated metal roof sloping gently to rear, behind parapets
    a, bb, c, d = T(-W/2 + .12, .15), T(W/2 - .12, .15), T(W/2 - .12, D - .1), T(-W/2 + .12, D - .1)
    g.quad("roof", P(a, FRONT_H - 0.38), P(bb, FRONT_H - 0.38),
           P(c, REAR_H - 0.28), P(d, REAR_H - 0.28), u=5, v=8)
    for i in range(9):  # corrugation ribs
        u = -W/2 + 0.4 + i * (W - 0.8) / 8
        p0, p1 = T(u, .2), T(u, D - .15)
        g.quad("accent", P(p0, FRONT_H - 0.355), P([p0[0] + EU[0] * .05, p0[1] + EU[1] * .05], FRONT_H - 0.355),
               P([p1[0] + EU[0] * .05, p1[1] + EU[1] * .05], REAR_H - 0.255),
               P(p1, REAR_H - 0.255), u=1, v=6)

    def pediment(seg, t, w, h):
        # concrete pediment-shaped lintel: shallow triangle over opening
        B.poly(seg[0], seg[1], t, w, [(-.5, h), (.5, h), (0, h + 0.22)], "trim", 0.10)
        B.rect(seg[0], seg[1], t, w, h - 0.09, h + 0.02, mat="trim", trim=False, mullions=0)

    # --- east facade: central heavy door, flanking meshed windows ---
    B.door(front[0], front[1], 0.5, w=1.02, h0=0.06, h1=2.28, transom=False)
    B.poly(front[0], front[1], 0.5, 0.88, [(-.5,0.12),(.5,0.12),(.5,2.20),(-.5,2.20)], "trim", 0.09)  # white-painted heavy door (photo)
    pediment(front, 0.5, 1.35, 2.36)
    for t in (0.185, 0.815):
        B.rect(front[0], front[1], t, 0.76, 0.78, 2.42, mullions=0)   # 30-in window
        pediment(front, t, 1.08, 2.50)
        for k in range(5):  # steel mesh bars
            B.rect(front[0], front[1], t + (k - 2) * 0.028, 0.03, 0.82, 2.38,
                   mat="trim", trim=False, mullions=0)
        B.rect(front[0], front[1], t, 0.76, 1.56, 1.62, mat="trim", trim=False, mullions=0)
    # recessed name panel above door (blank - no lettering), trim frame
    B.poly(front[0], front[1], 0.5, 3.55, [(-.5,3.02),(.5,3.02),(.5,3.82),(-.5,3.82)], "trim", 0.045)
    B.poly(front[0], front[1], 0.5, 3.38, [(-.5,3.10),(.5,3.10),(.5,3.74),(-.5,3.74)], "wall", 0.065)
    # bracketed concrete cornice
    B.strip(front[0], front[1], FRONT_H - 0.30, FRONT_H - 0.06, "wall", 0.16)
    B.strip(front[0], front[1], FRONT_H - 0.06, FRONT_H + 0.08, "trim", 0.24)
    for i in range(7):
        t = (i + .5) / 7
        n, Lf = B.outward(front[0], front[1])
        cx = front[0][0] + (front[1][0] - front[0][0]) * t + n[0] * 0.13
        cy = front[0][1] + (front[1][1] - front[0][1]) * t + n[1] * 0.13
        g.box("accent", [cx, FRONT_H - 0.40, -cy], [0.12, 0.22, 0.18], yaw=yaw)
    B.steps(front[0], front[1], 0.5, w=1.5, top=0.18, n=1)

    # --- north side: single 1x1 barred vent, west (rear) third, high ---
    B.rect(north[0], north[1], 0.76, 0.31, 2.85, 3.16, mullions=0)
    for k in range(3):
        B.rect(north[0], north[1], 0.76 + (k - 1) * 0.012, 0.025, 2.87, 3.14,
               mat="trim", trim=False, mullions=0)
    # --- south side: two ceiling-high 21-in barred windows, western part;
    #     filled stovepipe disc on eastern part. south seg runs rear->front,
    #     so t small = rear/west. ---
    for t in (0.14, 0.30):
        B.rect(south[0], south[1], t, 0.53, 0.85, 3.30, mullions=0)
        for k in range(3):
            B.rect(south[0], south[1], t + (k - 1) * 0.014, 0.03, 0.89, 3.26,
                   mat="trim", trim=False, mullions=0)
    B.disc(south[0], south[1], 0.80, 0.34, 3.05, mat="trim", off=0.04)
    # rear: unadorned (form lines only, above)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Troy Jail", GERS, B,
                [0.97, 0.95, 0.91, 1], [0.45, 0.46, 0.47, 1], [0.13, 0.13, 0.14, 1],
                FRONT_H, FRONT_H + 0.08,
                "Manual bespoke from Section 7 + Photos pp.1,3,5,7 viewed. 20x40ft "
                "white-painted poured concrete, recessed blank name panel, pediment "
                "lintels, bracketed cornice, meshed facade windows, stepped side "
                "parapets, corrugated roof sloping to rear, north vent, south barred "
                "windows. Parapet 4.35m by photo proportion. MAJOR footprint mismatch: "
                "Overture polygon is Troy Fire Department (21x42m), not the jail; "
                "evidence form centered on centroid, facade ESE. No generator, "
                "no photo textures, no lettering.",
                texture="stucco")

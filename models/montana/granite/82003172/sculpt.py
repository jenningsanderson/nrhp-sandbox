#!/usr/bin/env python3
"""MANUAL bespoke: Rock Creek Guard Station (82003172), Philipsburg vicinity.
Read Description + Photos pp.1,3,5,7 (captions 2,6: cabin + springhouse).
Evidence: one-and-one-half-story cabin of broad-axe squared logs,
dovetail (compound-angle) notched, cement daubing/chinking (photo p.3
detail); clapboard gables; cabin measures 27x26 ft (8.23x7.92 m) with
attached front porch extending 8 ft (2.44 m) beyond southwest wall;
cement foundation; brick chimney vents Majestic stove; cedar shake roof
(1975), steep gable, main roof slope extended over full-width front
porch on posts with raised deck (photo p.1); front door centre, windows
either side under porch (paired small windows right), small window in
gable end. Springhouse 82 ft NE (13x11.75 ft log, green shingle roof,
photo p.5) and corral/fence are separate: NOT modeled, flagged.
FOOTPRINT FLAG: Overture/OSM rectangle 11.18x10.33 m. Depth matches
26 ft cabin + 8 ft porch = 10.36 m exactly, but width 11.18 m exceeds
the 27 ft (8.23 m) cabin by ~2.95 m (deck/roof overhang cannot explain
it). Model is the evidence form 8.23 m wide centred in the footprint,
porch to the SSW front edge; excess width flagged, not fabricated to fit.
Heights: ML 7.63 m / manifest eave 7.63 total 11.17 m are impossible for
a 1.5-story cabin; porch eave 2.55 m, wall eave 3.1 m, ridge 5.9 m,
chimney 6.5 m by photo proportion + 27x26 ft plan.
Local: u WNW(-) -> ESE(+) along front, v SSW front(-) -> NNE rear(+).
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
 {'gersId':'5cba2702-7e89-428c-9fae-23d7e7248968','version':2,
  'outline':[[-113.7167105,46.4223521],[-113.7168456,46.4223143],[-113.7167947,46.4222278],[-113.7166596,46.4222657],[-113.7167105,46.4223521]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "82003172", "5cba2702-7e89-428c-9fae-23d7e7248968"
EU = (0.927, 0.375)     # ESE along front
EV = (-0.375, 0.927)    # NNE, inward

def T(u, v):
    return [u * EU[0] + v * EV[0], u * EU[1] + v * EV[1]]

def S(u0, v0, u1, v1):
    return T(u0, v0), T(u1, v1)

EAVE, RIDGE = 3.1, 5.9          # cabin wall eave / ridge
U0, U1 = -4.115, 4.115          # 27 ft cabin width
VF, VR = -5.16, 5.16            # footprint front/rear (10.33 m)
VW = VF + 2.44                  # cabin front wall, behind 8 ft porch

def build():
    pts, _b = footprint(GERS)
    B = Builder([T(U0, VF), T(U1, VF), T(U1, VR), T(U0, VR)])
    g = B.g

    def wall(u0, v0, u1, v1, h=EAVE, h0=0.0, mat="wall", off=0.0):
        a, b = S(u0, v0, u1, v1)
        B.wall(a, b, h, mat, h0, off)
        return a, b

    def log_courses(seg, h1=EAVE):
        """Cream chinking strips between squared logs (photo p.3)."""
        a, b = seg
        h = 0.42
        while h < h1 - 0.1:
            B.strip(a, b, h, h + 0.06, "trim", 0.035)
            h += 0.38

    def win(seg, t, w, h0, h1, mullions=0):
        a, b = seg
        B.rect(a, b, t, w, h0, h1, mat="accent", trim=True, mullions=mullions)

    front = wall(U0, VW, U1, VW)            # cabin front, under porch
    rear = wall(U1, VR, U0, VR)
    wnw = wall(U0, VR, U0, VW)              # WNW gable end
    ese = wall(U1, VW, U1, VR)              # ESE gable end
    for seg in (front, rear, wnw, ese):
        B.strip(seg[0], seg[1], 0, 0.35, "trim", 0.05)   # cement foundation
        log_courses(seg)
    # dovetail corner blocks: alternating protruding log ends
    for cu, cv in ((U0, VW), (U1, VW), (U1, VR), (U0, VR)):
        for i in range(7):
            h = 0.35 + i * 0.38
            c = T(cu, cv)
            yaw = math.atan2(-EU[1], EU[0])
            g.box("wall", [c[0], h + 0.14, -c[1]],
                  [0.34, 0.28, 0.34], yaw=yaw)

    # ---- steep gable roof, front slope extended over porch ----
    ridge_v = (VW + VR) / 2
    # rear (NNE) slope
    B.roof_quad("roof", (T(U1 + 0.55, VR + 0.45), EAVE),
                (T(U0 - 0.55, VR + 0.45), EAVE),
                (T(U0 - 0.55, ridge_v), RIDGE), (T(U1 + 0.55, ridge_v), RIDGE))
    # front slope: ridge -> cabin eave -> porch eave (single extended plane,
    # slight break at wall line as photographed)
    B.roof_quad("roof", (T(U0 - 0.55, VW - 0.3), EAVE + 0.12),
                (T(U1 + 0.55, VW - 0.3), EAVE + 0.12),
                (T(U1 + 0.55, ridge_v), RIDGE), (T(U0 - 0.55, ridge_v), RIDGE))
    B.roof_quad("roof", (T(U0 - 0.55, VF - 0.35), 2.55),
                (T(U1 + 0.55, VF - 0.35), 2.55),
                (T(U1 + 0.55, VW - 0.3), EAVE + 0.12),
                (T(U0 - 0.55, VW - 0.3), EAVE + 0.12))
    # clapboard gable triangles (trim mat reads pale against logs)
    for u in (U0, U1):
        g.triangle("trim", P(T(u, VW), EAVE), P(T(u, VR), EAVE),
                   P(T(u, ridge_v), RIDGE))
        # small loft window in each gable
        seg = S(u, VW, u, VR) if u == U1 else S(u, VR, u, VW)
        win(seg, 0.5, 0.55, 3.9, 4.7)

    # ---- porch: deck, posts, beam ----
    def box_uv(u0, u1, v0, v1, h0, h1, mat="trim"):
        c = T((u0 + u1) / 2, (v0 + v1) / 2)
        yaw = math.atan2(-EU[1], EU[0])
        g.box(mat, [c[0], (h0 + h1) / 2, -c[1]],
              [u1 - u0, h1 - h0, v1 - v0], yaw=yaw)
    box_uv(U0 - 0.25, U1 + 0.25, VF - 0.15, VW, 0.18, 0.42, mat="roof")  # deck
    box_uv(U0 - 0.25, U1 + 0.25, VF - 0.28, VF - 0.05, 2.32, 2.55, mat="wall")
    for u in (U0 + 0.15, -1.45, 1.45, U1 - 0.15):
        c = T(u, VF - 0.16)
        B.column(c[0], c[1], 0.42, 2.38, r=0.09, mat="wall", square=True)
    # deck steps at centre front
    for i in range(2):
        box_uv(-0.8, 0.8, VF - 0.75 + i * 0.3, VF - 0.45 + i * 0.3,
               0, 0.16 + i * 0.14, mat="roof")

    # ---- fenestration (photo p.1) ----
    def at_front(u):
        return (u - U0) / (U1 - U0)
    a, b = front
    B.door(a, b, at_front(0.25), w=0.98, h0=0.42, h1=2.5, transom=False)
    win(front, at_front(-2.55), 1.05, 1.25, 2.35, mullions=1)
    for u in (2.15, 3.25):                       # paired small windows right
        win(front, at_front(u), 0.72, 1.35, 2.3)
    # gable-end ground windows
    win(wnw, 0.5, 0.85, 1.25, 2.3, mullions=1)
    win(ese, 0.5, 0.85, 1.25, 2.3, mullions=1)
    # rear windows + door (unseen, inferred, flagged in review)
    def at_rear(u):
        return (U1 - u) / (U1 - U0)
    win(rear, at_rear(-2.4), 0.95, 1.25, 2.35, mullions=1)
    win(rear, at_rear(2.4), 0.95, 1.25, 2.35, mullions=1)
    a, b = rear
    B.door(a, b, at_rear(0), w=0.95, h0=0.35, h1=2.4, transom=False)

    # ---- brick chimney near ridge, ESE of centre (stove vent) ----
    c = T(1.7, ridge_v + 0.4)
    yaw = math.atan2(-EU[1], EU[0])
    g.box("accent", [c[0], 5.85, -c[1]], [0.62, 1.5, 0.62], yaw=yaw)
    g.box("trim", [c[0], 6.56, -c[1]], [0.76, 0.14, 0.76], yaw=yaw)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Rock Creek Guard Station (24GN165)", GERS, B,
                [0.52, 0.39, 0.27, 1], [0.48, 0.43, 0.38, 1],
                [0.28, 0.20, 0.16, 1], EAVE, 6.63,
                "Manual bespoke from Description+Photos pp.1,3,5,7 viewed. "
                "Squared-log cabin 27x26ft, dovetail corners, cream "
                "chinking, clapboard gables, steep shake roof extended "
                "over full-width SW porch on posts with deck, brick "
                "chimney. Springhouse excluded. Footprint depth matches "
                "cabin+porch 10.36m but width 11.18m exceeds 27ft cabin "
                "by 2.95m - evidence form centred, excess flagged. Wall "
                "eave 3.1m ridge 5.9m chimney 6.63m; ML heights rejected. "
                "No generator, no photo textures.",
                texture="clapboard")

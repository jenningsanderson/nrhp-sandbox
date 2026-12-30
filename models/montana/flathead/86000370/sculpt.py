#!/usr/bin/env python3
"""MANUAL bespoke: Slide Lake-Otatso Creek Patrol Cabin and Woodshed (86000370).
Read nomination text + Photos pp.1,3,5 (captions 2,4,6). Evidence: one-story
rectangular frame cabin, medium-gauge clapboard, wood-shingled gable roof,
gable overdoor on square posts with diagonal bracing, windows both sides of
entry and centered on side walls (boarded), vertical corner boards, exposed
rafter ends, bracketed eaves, symmetrical fenestration, alpine/rustic.
Woodshed: small rectangular gabled, unshingled exposed roof boards, vertical
board-and-batten, solid door centered beneath gable end (photo p.3); photo
p.5 shows both buildings, woodshed separate to the east/rear.
FOOTPRINT: Overture polygon (4.9x5.8m rotated rectangle) is the cabin only;
woodshed has no footprint in the join. Woodshed placed ~10m east per photo
p.5 relative arrangement - placement inferred, flagged. Front gable taken as
SW short edge (caption gives no compass direction - flagged).
Heights: eave 2.8 / ridge 4.7 by photo proportion (steep alpine gable);
manifest area-default 3.0/4.2 superseded, flagged."""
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
 {'gersId':'ea5f742f-3d90-492f-aa18-9e5bb5a26a52','version':2,
  'outline':[[-113.5997953,48.9101845],[-113.5998475,48.9102123],[-113.5998975,48.9101718],[-113.5998453,48.910144],[-113.5997953,48.9101845]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86000370", "ea5f742f-3d90-492f-aa18-9e5bb5a26a52"
EAVE, RIDGE = 2.8, 4.7

def cabin(B, corners, eave, ridge, woodshed=False):
    # corners: [E, N, W, S] diamond order; front gable edge W-S, rear E-N
    E, N, W, S = corners
    for a, b in [(W, S), (S, E), (E, N), (N, W)]:
        B.wall(a, b, eave, "wall")
    # corner boards
    for a, b, t in [(W, S, 0.03), (W, S, 0.97), (E, N, 0.03), (E, N, 0.97),
                    (S, E, 0.03), (N, W, 0.97)]:
        B.rect(a, b, t, 0.16, 0, eave, mat="trim", trim=False, mullions=0)
    # roof: ridge mid(front)->mid(rear), wide bracketed eaves (overhang)
    def mid(a, b): return [(a[0]+b[0])/2, (a[1]+b[1])/2]
    cen = mid(mid(W, S), mid(E, N))
    def exp(p, d):  # expand from centre
        vx, vy = p[0]-cen[0], p[1]-cen[1]; L = math.hypot(vx, vy)
        return [p[0]+vx/L*d, p[1]+vy/L*d]
    eE, eN, eW, eS = [exp(p, 0.55) for p in (E, N, W, S)]
    rF, rR = mid(W, S), mid(E, N)
    B.roof_quad("roof", (eS, eave), (eE, eave), (rR, ridge), (rF, ridge))
    B.roof_quad("roof", (eN, eave), (eW, eave), (rF, ridge), (rR, ridge))
    B.g.triangle("wall", P(W, eave), P(S, eave), P(rF, ridge))
    B.g.triangle("wall", P(N, eave), P(E, eave), P(rR, ridge))
    # exposed rafter ends under side eaves
    for a, b in [(S, E), (N, W)]:
        for i in range(7):
            B.rect(a, b, (i+0.5)/7, 0.12, eave-0.28, eave-0.02,
                   mat="trim", trim=False, mullions=0)
    return rF, rR

def build():
    pts, b = footprint(GERS); B = Builder(pts)
    E, N, W, S = pts
    cabin(B, pts, EAVE, RIDGE)
    # front (W-S): central door, boarded/papered windows flanking (photo p.1)
    B.rect(W, S, 0.5, 0.95, 0.05, 2.15, mat="accent", mullions=0)  # dark entry
    for t in (0.18, 0.82):
        B.rect(W, S, t, 0.7, 1.1, 1.9, mat="accent", mullions=1)  # boarded
    # gable overdoor on square posts with diagonal bracing
    n, L = B.outward(W, S)
    d = [(S[0]-W[0])/L, (S[1]-W[1])/L]
    cx, cy = (W[0]+S[0])/2, (W[1]+S[1])/2
    posts = []
    for s in (-0.85, 0.85):
        px, py = cx+d[0]*s+n[0]*1.05, cy+d[1]*s+n[1]*1.05
        posts.append((px, py)); B.column(px, py, 0, 2.35, r=0.09, square=True)
    # small gable roof over door, ridge perpendicular to facade
    apex_f = [cx+n[0]*1.25, cy+n[1]*1.25]; apex_b = [cx+n[0]*0.05, cy+n[1]*0.05]
    for s in (-1, 1):
        e1 = [cx+d[0]*1.15*s+n[0]*1.25, cy+d[1]*1.15*s+n[1]*1.25]
        e2 = [cx+d[0]*1.15*s+n[0]*0.05, cy+d[1]*1.15*s+n[1]*0.05]
        B.roof_quad("roof", (e1, 2.35), (e2, 2.35), (apex_b, 3.05), (apex_f, 3.05))
    # diagonal braces in overdoor gable end (thin quads on facade plane, offset out)
    for s in (-1, 1):
        B.poly(W, S, 0.5+s*0.09, 0.09,
               [(-0.5, 2.3), (0.5, 2.3), (0.5+s*2.2, 2.95), (-0.5+s*2.2, 2.95)],
               "trim", off=1.08)
    B.rect(W, S, 0.5, 0.1, 2.35, 3.0, mat="trim", trim=False, mullions=0)
    # side windows centered, boarded; rear small window
    for a, bb in [(S, E), (N, W)]:
        B.rect(a, bb, 0.5, 0.75, 1.1, 1.9, mat="accent", mullions=1)
    B.rect(E, N, 0.5, 0.7, 1.2, 1.9, mat="accent", mullions=0)
    B.steps(W, S, 0.5, w=1.3, top=0.18, n=1)
    # --- woodshed (separate building, photo pp.3,5; placement inferred) ---
    # same orientation axes as cabin, scaled 3.8 wide x 4.8 deep, centre E
    u = [(S[0]-W[0])/4.9, (S[1]-W[1])/4.9]      # along front edge
    v = [(E[0]-S[0])/5.78, (E[1]-S[1])/5.78]    # along side (to rear)
    c = (10.5, 2.5); hw, hd = 1.9, 2.4
    def pt(su, sv): return [c[0]+u[0]*su+v[0]*sv, c[1]+u[1]*su+v[1]*sv]
    wE, wN, wW, wS = pt(hw, hd), pt(-hw, hd), pt(-hw, -hd), pt(hw, -hd)
    # note corner order for cabin(): [E,N,W,S] with front edge W-S
    B2 = Builder([wE, wN, wW, wS])
    cabin(B2, [wE, wN, wW, wS], 2.4, 3.9, woodshed=True)
    for a, bb in [(wW, wS), (wS, wE), (wN, wW)]:
        for i in range(9):
            B2.rect(a, bb, (i+0.5)/9, 0.09, 0, 2.4, mat="trim", trim=False, mullions=0)
    B2.rect(wW, wS, 0.5, 0.9, 0.05, 2.0, mat="accent", mullions=0)
    for mat, bk in B2.g.materials.items():
        dst = B.g._bucket(mat); base = len(dst["positions"]) // 3
        for k in ("positions", "normals", "uvs"): dst[k].extend(bk[k])
        dst["indices"].extend(i + base for i in bk["indices"])
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Slide Lake-Otatso Creek Patrol Cabin and Woodshed", GERS, B,
        [0.32, 0.24, 0.17, 1], [0.30, 0.27, 0.24, 1], [0.10, 0.09, 0.08, 1],
        EAVE, RIDGE,
        "Manual bespoke from nomination text + Photos pp.1,3,5 viewed. Dark clapboard 1-story cabin, steep wood-shingle gable, gable overdoor on square posts with diagonal bracing, boarded windows flanking entry and centered on sides, corner boards, exposed rafter ends. Board-and-batten woodshed modeled as separate building east of cabin per photo p.5 (no GERS footprint; placement inferred, flagged). Eave 2.8/ridge 4.7 by photo proportion. No generator, no photo textures.",
        texture="clapboard")

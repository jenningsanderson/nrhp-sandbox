#!/usr/bin/env python3
"""MANUAL bespoke: Saint Mary Ranger Station (86000367), Glacier NP, 1913.
Read S7/description + Photos pp.1,3,5,7 (shed/barn/outhouse pp.9+ are other
resources, not modeled). Evidence: measures roughly 27x27 ft, two-story
(about 25 ft high), log-on-log, double saddle-notched corners, cement/oakum
chinking, regular gable pole roof sharply inclined, cedar shingles, brick
stove chimney through center, 1-over-1 double-hung, front+rear doors, full
shed-roofed front porch pole supports, 1.5-story full log wall. Photos:
dark horizontal logs, white-trim windows, paired windows on one long side,
single+paired on other, gable-end door+small upper window, porch across
front gable end, wide eaves.
FOOTPRINT FLAG (MAJOR): Overture polygon 20.2x12.7m, class=garage - merged
ranger-station complex / wrong building vs text 8.2x8.2m cabin. Sculpted
evidence form 8.2x8.2m, 7.6m ridge (25ft), centred in footprint, ridge
along footprint long axis (NE front inferred, facing lake NE per text);
Overture heights 6.87/11.33 rejected. Local u=rear->front(NE), v=NW side.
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
 {'gersId':'b2c6adc1-bf8f-4fd1-8407-7bfce3e9f522','version':2,
  'outline':[[-113.4284792,48.7376867],[-113.4287166,48.7377798],[-113.4287974,48.7376782],[-113.4285647,48.737588],[-113.4284792,48.7376867]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86000367", "b2c6adc1-bf8f-4fd1-8407-7bfce3e9f522"
EAVE, TOTAL = 4.4, 7.62  # 25 ft ridge per text

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def norm(p, q):
        dx, dy = q[0]-p[0], q[1]-p[1]; L = math.hypot(dx, dy); return (dx/L, dy/L)
    EU = norm(pts[3], pts[0]); EV = norm(pts[0], pts[1])
    def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
    def F(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    YAW = math.atan2(-EU[1], EU[0])
    def box(u, v, w, d, h0, h1, mat="wall"):
        c = T(u, v); g.box(mat, [c[0], (h0+h1)/2, -c[1]], [w, h1-h0, d], yaw=YAW)
    H = 4.11  # 27 ft / 2
    faces = {"S":F(-H,-H,H,-H), "E":F(H,-H,H,H), "N":F(H,H,-H,H), "W":F(-H,H,-H,-H)}
    for s in faces.values():
        B.wall(s[0], s[1], EAVE, "wall", 0)
        # horizontal log courses as dark strips over clapboard-textured wall
        for i in range(14):
            B.strip(s[0], s[1], 0.18+i*0.31, 0.30+i*0.31, "accent", 0.035)
    # saddle-notched corner log ends: alternating protruding blocks
    for cu, cv in [(H,H),(H,-H),(-H,H),(-H,-H)]:
        for i in range(7):
            h = 0.25+i*0.62
            if i % 2 == 0: box(cu, cv, 0.72, 0.34, h, h+0.3, "wall")
            else: box(cu, cv, 0.34, 0.72, h, h+0.3, "wall")
    # steep gable roof, ridge along u, wide eaves, log gable ends
    over = 0.55
    B.roof_quad("roof",(T(-H-over,-H-over),EAVE),(T(H+over,-H-over),EAVE),(T(H+over,0),TOTAL),(T(-H-over,0),TOTAL))
    B.roof_quad("roof",(T(H+over,H+over),EAVE),(T(-H-over,H+over),EAVE),(T(-H-over,0),TOTAL),(T(H+over,0),TOTAL))
    for u in (-H, H):
        g.triangle("wall", P(T(u,-H),EAVE), P(T(u,H),EAVE), P(T(u,0),TOTAL))
        # log strips on gable
        for i in range(4):
            hh = EAVE+0.35+i*0.62; half = H*(TOTAL-hh)/(TOTAL-EAVE)
            s = F(u, -half, u, half); B.strip(s[0], s[1], hh, hh+0.12, "accent", 0.035)
    # purlin ends under gable eaves
    for u in (-H-0.35, H+0.35):
        for v in (-2.7, 0, 2.7): box(u, v, 0.45, 0.18, EAVE+ (TOTAL-EAVE)*(1-abs(v)/H)-0.35, EAVE+(TOTAL-EAVE)*(1-abs(v)/H)-0.12, "wall")
    # brick chimney through centre of ridge
    box(0, 0, 0.85, 0.85, 5.6, 8.35, "wall")
    box(0, 0, 1.05, 1.05, 8.22, 8.4, "trim")
    for du in (-0.18, 0.18): box(du, 0, 0.24, 0.24, 8.4, 8.72, "accent")
    # front (NE gable end, +u): door, windows, small upper window, full porch
    E = faces["E"]  # south->north
    B.door(E[0], E[1], 0.38, w=0.95, h0=0.25, h1=2.35, transom=False)
    B.rect(E[0], E[1], 0.68, 0.9, 1.05, 2.55, mullions=0)
    B.rect(E[0], E[1], 0.14, 0.75, 1.05, 2.45, mullions=0)
    B.rect(E[0], E[1], 0.5, 0.8, 5.15, 6.55, mullions=0)   # gable window
    # shed-roofed front porch, pole supports
    B.roof_quad("roof",(T(H+2.05,-H-0.25),2.95),(T(H+2.05,H+0.25),2.95),(T(H-0.1,H+0.25),3.65),(T(H-0.1,-H-0.25),3.65))
    for v in (-3.85, -1.3, 1.3, 3.85):
        c = T(H+1.8, v); g.cylinder("wall", [c[0], 0.0, -c[1]], 0.11, 2.95, segments=9)
    box(H+0.95, 0, 2.1, 8.5, 0.0, 0.22, "wall")            # porch deck
    # rear gable end: rear door + window + upper window (p.1)
    W = faces["W"]  # north->south
    B.door(W[0], W[1], 0.62, w=0.95, h0=0.25, h1=2.35, transom=False)
    B.rect(W[0], W[1], 0.30, 0.85, 1.05, 2.5, mullions=0)
    B.rect(W[0], W[1], 0.5, 0.8, 5.15, 6.55, mullions=0)
    # long sides: paired + single 1-over-1 windows (p.1 SE side, p.3 NW side)
    S = faces["S"]
    B.rect(S[0], S[1], 0.36, 0.85, 1.05, 2.6, mullions=0)
    B.rect(S[0], S[1], 0.52, 0.85, 1.05, 2.6, mullions=0)
    B.rect(S[0], S[1], 0.82, 0.9, 1.05, 2.6, mullions=0)
    N = faces["N"]  # front->rear
    B.rect(N[0], N[1], 0.24, 0.9, 1.05, 2.6, mullions=0)
    B.rect(N[0], N[1], 0.72, 0.9, 1.05, 2.6, mullions=0)
    B.rect(N[0], N[1], 0.5, 0.75, 1.2, 2.45, mullions=0)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Saint Mary Ranger Station", GERS, B,
        [0.38,0.27,0.18,1], [0.33,0.27,0.21,1], [0.16,0.12,0.09,1], EAVE, TOTAL,
        "Manual bespoke from description+Photos pp.1,3,5,7 viewed. Log-on-log 27x27ft cabin, steep cedar gable, saddle-notched corners, log courses, brick centre chimney, shed front porch pole supports, 1-over-1 windows. Ridge 7.62m=25ft text. MAJOR footprint mismatch: Overture 20.2x12.7m garage-class polygon vs 8.2x8.2m cabin; evidence form centred, flagged. No generator, no photo textures.",
        texture="clapboard")

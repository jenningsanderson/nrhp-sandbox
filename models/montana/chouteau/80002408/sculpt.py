#!/usr/bin/env python3
"""MANUAL bespoke model: Masonic Building / Benton Pharmacy (80002408), Fort Benton.
Read Section 7 (.cache-nrhp-text/80002408.txt) + viewed Photos PDF pp.1
(facade east),3 (rear+south wall) (sheet 4pp; cache-first, no NPS fetch).
No generic generator, no photo textures.
Evidence: two-story soft local brick, 30ft wide x 100ft long x 30ft high,
1418 Front St facing levee; lower front altered: two large display windows,
angled windows to inset door covered by second story; second story unaltered,
cut granite lintels straight bottom/fan top over four bays double-sashed;
top facade corbelled intricate + raised corner pillars above cornice;
cornerstone upper left dated 1882; original first story three arched bays +
narrower fourth (stair door); side walls plain even-course brick, common wall
with removed twin; left outside wall one window mid second story; rear alley
wall three bays second + one first with door; rear addition 12ft long, full
width, 1.5 stories, different brick.
FOOTPRINT MISMATCH (major, flagged): Overture polygon is merged block
32.1x20.1m in local u=-36deg/v=54deg frame (relation r20420729, provisional
match, NRHP point 421.9m away). Model = inferred 9.1m-wide segment at south
end v[-10.2,-1.1], depth u[-14.3,15.5]=29.8m (~100ft), front on u=15.5 edge
(facing SE/east), south wall on polygon south edge per photo p.3 caption.
Segment position is inference; coordinator review before manifest merge.
Height 30ft=9.14m parapet from text; Overture floors=1/height none rejected.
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
 {'gersId':'b0ccd476-8edd-455e-8405-65d1dc51f555','version':6,
  'outline':[[-110.6682565,47.817352],[-110.6682015,47.8173253],[-110.668166,47.817308],[-110.6679322,47.8171942],[-110.6678531,47.8172684],[-110.6678146,47.8173045],[-110.667776,47.8173407],[-110.6680847,47.8174909],[-110.6681242,47.8175101],[-110.6682018,47.8174381],[-110.6681768,47.8174259],[-110.6682565,47.817352]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "80002408", "b0ccd476-8edd-455e-8405-65d1dc51f555"
PARAPET, CORNICE = 9.14, 8.25
ANG = math.radians(-36); U = (math.cos(ANG), math.sin(ANG)); V = (-math.sin(ANG), math.cos(ANG))

def rotate(B):
    for bucket in B.g.materials.values():
        for key in ("positions", "normals"):
            a = bucket[key]
            for i in range(0, len(a), 3):
                u, h, v = a[i], a[i+1], -a[i+2]
                if key == "positions":
                    a[i] = u*U[0] + v*V[0]; a[i+2] = -(u*U[1] + v*V[1])
                else:
                    a[i] = u*U[0] + v*V[0]; a[i+2] = -(u*U[1] + v*V[1]); a[i+1] = h

def build():
    pts, _b = footprint(GERS)  # merged block; segment inferred (docstring)
    loc = [[-14.3, -10.2], [15.5, -10.2], [15.5, -1.1], [-14.3, -1.1]]
    B = Builder(loc); g = B.g
    south, front, north, rear = (loc[0], loc[1]), (loc[1], loc[2]), (loc[2], loc[3]), (loc[3], loc[0])
    ADD_U = -10.6  # rear addition front wall (12ft zone at rear)
    # main block walls (front/south/north full depth; rear upper above addition)
    B.wall(front[0], front[1], PARAPET, "wall")
    B.wall(south[0], south[1], PARAPET, "wall")
    B.wall(north[0], north[1], PARAPET, "wall")
    B.wall([ADD_U, -1.1], [ADD_U, -10.2], PARAPET, "wall", 5.1, 0.0)
    B.box("roof", ADD_U, 15.3, -10.0, -1.3, PARAPET-0.35, PARAPET-0.22)  # flat roof
    # rear addition: 1.5 story, different brick (banded), shed roof (p.3)
    B.wall(rear[0], rear[1], 5.1, "wall")
    B.wall([ADD_U, -10.2], [-14.3, -10.2], 5.1, "wall")
    B.wall([-14.3, -1.1], [ADD_U, -1.1], 5.1, "wall")
    B.roof_quad("roof", ([-14.5, -10.4], 4.55), ([-14.5, -0.9], 4.55),
                ([ADD_U+0.2, -0.9], 5.25), ([ADD_U+0.2, -10.4], 5.25))
    B.strip(rear[0], rear[1], 2.45, 2.62, "trim", 0.06)
    # --- front facade ---
    # corbelled top: stepped bands + arch/dentil row + raised corner pillars
    B.strip(front[0], front[1], CORNICE, CORNICE+0.32, "wall", 0.18)
    B.strip(front[0], front[1], CORNICE+0.32, PARAPET-0.18, "wall", 0.30)
    for i in range(13):
        B.disc(front[0], front[1], (i+0.5)/13, 0.42, CORNICE+0.58, "wall", 0.33, seg=10)
    B.strip(front[0], front[1], PARAPET-0.18, PARAPET, "trim", 0.36)
    for t in (0.015, 0.985):
        B.rect(front[0], front[1], t, 0.62, CORNICE-0.1, PARAPET+0.42, mat="wall", trim=False, mullions=0)
        B.rect(front[0], front[1], t, 0.78, PARAPET+0.30, PARAPET+0.48, mat="trim", trim=False, mullions=0)
    # belt courses + cornerstone plaque upper left (1882, no lettering)
    B.strip(front[0], front[1], 5.18, 5.38, "trim", 0.10)
    B.strip(front[0], front[1], 7.95, 8.08, "trim", 0.08)
    B.rect(front[0], front[1], 0.90, 0.85, 7.55, 7.92, mat="trim", trim=False, mullions=0)
    # four upper bays: double-sash, granite fan lintel (disc behind window head)
    for t in (0.16, 0.39, 0.62, 0.85):
        B.disc(front[0], front[1], t, 1.35, 7.72, "trim", 0.055, seg=14)
        B.rect(front[0], front[1], t, 1.05, 5.62, 7.72, mat="accent", mullions=0)
    # altered storefront: sign band (blank), display windows, inset door
    B.poly(front[0], front[1], 0.5, 7.6, [(-.5,3.95),(.5,3.95),(.5,5.05),(-.5,5.05)], "trim", 0.07)
    B.poly(front[0], front[1], 0.5, 7.0, [(-.5,4.12),(.5,4.12),(.5,4.88),(-.5,4.88)], "accent", 0.09)
    for t in (0.24, 0.76):
        B.poly(front[0], front[1], t, 3.1, [(-.5,0.55),(.5,0.55),(.5,3.80),(-.5,3.80)], "accent", 0.08)
        for dt in (-0.055, 0.0, 0.055):
            B.poly(front[0], front[1], t+dt, 0.08, [(-.5,0.55),(.5,0.55),(.5,3.80),(-.5,3.80)], "trim", 0.10)
        B.poly(front[0], front[1], t, 3.3, [(-.5,0.18),(.5,0.18),(.5,0.55),(-.5,0.55)], "wall", 0.08)
    B.poly(front[0], front[1], 0.5, 1.35, [(-.5,0.15),(.5,0.15),(.5,3.80),(-.5,3.80)], "accent", 0.06)  # inset entry shadow
    B.door(front[0], front[1], 0.5, w=1.05, h0=0.15, h1=2.95, double=True, transom=True)
    for t in (0.035, 0.965):  # brick piers
        B.rect(front[0], front[1], t, 0.55, 0.0, 5.18, mat="wall", trim=False, mullions=0)
    # --- south wall: plain brick, one upper window mid + small rear window ---
    B.strip(south[0], south[1], PARAPET-0.30, PARAPET, "wall", 0.12)
    B.rect(south[0], south[1], 0.52, 0.95, 5.9, 7.7, mat="accent")
    B.rect(south[0], south[1], 0.16, 0.80, 6.1, 7.5, mat="accent")
    B.rect(south[0], south[1], 0.08, 0.85, 1.6, 3.1, mat="accent")   # addition side window
    # north party wall: blank (twin removed; inferred)
    B.strip(north[0], north[1], PARAPET-0.30, PARAPET, "wall", 0.12)
    # --- rear: three upper bays above addition, door in addition rear ---
    rear_up = ([ADD_U, -1.1], [ADD_U, -10.2])
    for t in (0.22, 0.5, 0.78):
        B.rect(rear_up[0], rear_up[1], t, 0.95, 6.0, 7.8, mat="accent")
    B.door(rear[0], rear[1], 0.30, w=1.0, h0=0.12, h1=2.75, transom=False)
    B.rect(rear[0], rear[1], 0.68, 1.15, 1.5, 3.2, mat="accent")
    B.rect(rear[0], rear[1], 0.68, 1.15, 3.65, 4.45, mat="accent")  # boarded upper (p.3)
    # chimneys (p.3 tall brick stacks rear + mid)
    B.chimney(-9.2, -8.9, PARAPET-0.4, PARAPET+1.7, w=0.75)
    B.chimney(2.0, -2.4, PARAPET-0.4, PARAPET+1.4, w=0.7)
    rotate(B)
    return B

def main():
    B = build()
    write_model(REF, "Masonic Building", GERS, B,
                wall=[0.50, 0.30, 0.22, 1], roof=[0.32, 0.30, 0.28, 1],
                accent=[0.15, 0.17, 0.20, 1], eave=CORNICE, total=PARAPET+0.48,
                note="Manual model from nomination Section 7 + Photos pp.1,3; "
                     "30x100x30ft text dimensions, parapet 9.14m. MAJOR footprint "
                     "mismatch: Overture polygon is merged 32x20m block; model is "
                     "inferred 9.1m-wide south segment, front on SE edge, rear "
                     "1.5-story addition zone. Segment inference flagged.",
                texture="brick")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""MANUAL bespoke: Graf Building (87001811), c.1941, Bozeman duplex,
vernacular International style, Fred F. Willson (attr.).
Read inventory S7-equivalent + Photos p.1 (caption p.2: looking NE).
Evidence: detached 2-story double-family, square plan, flat-roofed
attached garages either side, frame/stucco smooth white walls, horizontal
2-over-2 sash, corner windows, front entrance vestibule protrudes w/
pair of entrances + balcony on vestibule roof, two porthole windows
above balcony, portholes in entrance doors, triple curved pipe railings
up concrete steps, balcony rail strap metal, flat roof axis parallel
street, plastic shutters + aluminium storm doors (alterations).
Photo p.1: white block, left garage open w/ car, corner windows left
unit, dark shutters, central vestibule+balcony rail, porthole above,
curved rails, right garage/unit partly tree-hidden.
Footprint (u=east,v=north, axis -2deg): main u-9.8..10 v-3.4..4.2 incl
garage ends; vestibule/steps protrude south to v-6.0, u-2.3..4.0
(asymmetric - steps/rails; modelled centred u-2.2..2.2, flagged minor).
Height: ML 4.46m rejected for 2 stories; parapet 6.6m.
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
 {'gersId':'7104fe43-08ba-400c-98bc-4ae446a816ca','version':2,
  'outline':[[-111.0412535,45.6683395],[-111.0412502,45.6684016],[-111.0415049,45.6684081],[-111.0415085,45.6683395],[-111.041412,45.668337],[-111.0414132,45.6683138],[-111.0413327,45.6683118],[-111.0413312,45.6683415],[-111.0412535,45.6683395]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87001811", "7104fe43-08ba-400c-98bc-4ae446a816ca"
ANG = math.radians(-2); EU = (math.cos(ANG), math.sin(ANG)); EV = (-math.sin(ANG), math.cos(ANG))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
PAR = 6.6
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    yaw = math.atan2(-EU[1], EU[0])
    # central 2-story block u-6.2..6.2, v-3.3..4.1
    plan = [(-6.2,-3.3),(6.2,-3.3),(6.2,4.1),(-6.2,4.1)]
    for i in range(4):
        a, bb = plan[i], plan[(i+1)%4]
        B.wall(T(*a), T(*bb), PAR, "wall")
        B.strip(T(*a), T(*bb), PAR-0.22, PAR, "trim", 0.07)
    c = T(0, 0.4); g.box("roof", [c[0], PAR-0.1, -c[1]], [12.3, 0.14, 7.3], yaw=yaw)
    front = S(-6.2,-3.3,6.2,-3.3); back = S(6.2,4.1,-6.2,4.1)
    west = S(-6.2,4.1,-6.2,-3.3); east = S(6.2,-3.3,6.2,4.1)
    def at(u): return (u+6.2)/12.4
    # front windows: each unit paired horizontal sash + corner windows
    for u in (-4.6, 4.6):
        B.rect(front[0], front[1], at(u), 2.2, 1.15, 2.55, mullions=1)
        B.rect(front[0], front[1], at(u), 2.2, 4.35, 5.7, mullions=1)
        # dark shutters flanking ground pair (photo alteration)
        for du in (-1.35, 1.35):
            B.poly(front[0], front[1], at(u+du), 0.42, [(-0.5,1.15),(0.5,1.15),(0.5,2.55),(-0.5,2.55)], "accent", 0.06)
    for face, t in [(west,0.88),(east,0.12)]:   # corner window wraps (side leg)
        B.rect(face[0], face[1], t, 1.1, 1.15, 2.55, mullions=0)
        B.rect(face[0], face[1], t, 1.1, 4.35, 5.7, mullions=0)
    for u in (-5.85, 5.85):                     # front leg of corner windows
        B.rect(front[0], front[1], at(u), 0.65, 1.15, 2.55, mullions=0)
        B.rect(front[0], front[1], at(u), 0.65, 4.35, 5.7, mullions=0)
    # two portholes above balcony
    for u in (-1.15, 1.15):
        B.disc(front[0], front[1], at(u), 0.62, 5.55, "accent", 0.08, ring=True)
    # back + side windows
    for u in (-4.6,-1.6,1.6,4.6):
        B.rect(back[0], back[1], (6.2-u)/12.4, 1.5, 1.2, 2.55, mullions=1)
        B.rect(back[0], back[1], (6.2-u)/12.4, 1.5, 4.35, 5.7, mullions=1)
    B.door(back[0], back[1], 0.5, w=1.0, h0=0.15, h1=2.35, transom=False)
    for face in (west, east):
        B.rect(face[0], face[1], 0.45, 1.4, 4.35, 5.7, mullions=1)
    # garages either side, 1-story flat, doors south
    for (u0, u1) in [(-9.8,-6.2),(6.2,10.0)]:
        gp = [(u0,-3.3),(u1,-3.3),(u1,4.1),(u0,4.1)]
        for i in range(4):
            a, bb = gp[i], gp[(i+1)%4]
            if abs(a[0]) < 6.3 and abs(bb[0]) < 6.3: continue
            B.wall(T(*a), T(*bb), 3.05, "wall"); B.strip(T(*a), T(*bb), 2.85, 3.05, "trim", 0.07)
        gc = T((u0+u1)/2, 0.4); g.box("roof", [gc[0], 3.0, -gc[1]], [abs(u1-u0)-0.1, 0.14, 7.3], yaw=yaw)
        gf = S(u0,-3.3,u1,-3.3)
        B.poly(gf[0], gf[1], 0.5, 2.6, [(-0.5,0.05),(0.5,0.05),(0.5,2.4),(-0.5,2.4)], "accent", 0.07)
        for h in (0.62, 1.22, 1.82):
            B.poly(gf[0], gf[1], 0.5, 2.6, [(-0.5,h),(0.5,h),(0.5,h+0.05),(-0.5,h+0.05)], "trim", 0.09)
        # small side window on outer wall
        outer = S(u0,4.1,u0,-3.3) if u0 < 0 else S(u1,-3.3,u1,4.1)
        B.rect(outer[0], outer[1], 0.5, 0.8, 1.6, 2.3, mullions=0)
    # entrance vestibule protruding south, balcony on its roof
    vp = [(-2.2,-5.0),(2.2,-5.0),(2.2,-3.3),(-2.2,-3.3)]
    for i in range(3):
        a, bb = vp[i], vp[(i+1)%4]
        B.wall(T(*a), T(*bb), 3.15, "wall")
    vc = T(0,-4.15); g.box("roof", [vc[0], 3.18, -vc[1]], [4.6, 0.16, 1.95], yaw=yaw)
    vf = S(-2.2,-5.0,2.2,-5.0)
    for u in (-1.1, 1.1):  # pair of entrances w/ porthole in each door
        B.poly(vf[0], vf[1], (u+2.2)/4.4, 1.14, [(-0.5,0.32),(0.5,0.32),(0.5,2.62),(-0.5,2.62)], "trim", 0.055)
        B.poly(vf[0], vf[1], (u+2.2)/4.4, 1.0, [(-0.5,0.35),(0.5,0.35),(0.5,2.55),(-0.5,2.55)], "accent", 0.075)
        B.disc(vf[0], vf[1], (u+2.2)/4.4, 0.42, 1.95, "trim", 0.11, ring=False)
    for seg in [S(-2.2,-3.3,-2.2,-5.0), S(2.2,-5.0,2.2,-3.3)]:
        B.rect(seg[0], seg[1], 0.5, 0.7, 1.5, 2.4, mullions=0)
    # balcony strap-metal rail: posts + 3 horizontal bars, front+sides
    rail_segs = [S(-2.2,-4.95,2.2,-4.95), S(-2.2,-3.4,-2.2,-4.95), S(2.2,-4.95,2.2,-3.4)]
    for seg in rail_segs:
        for h in (3.55, 3.85, 4.15):
            B.strip(seg[0], seg[1], h, h+0.05, "accent", 0.03)
        n, L = B.outward(seg[0], seg[1])
        for k in range(int(L/0.75)+1):
            B.rect(seg[0], seg[1], k/max(1,int(L/0.75)), 0.05, 3.26, 4.2, mat="accent", trim=False, mullions=0)
    # concrete steps to each entrance + triple curved pipe railings (sloped bars)
    for u in (-1.1, 1.1):
        B.steps(vf[0], vf[1], (u+2.2)/4.4, w=1.7, top=0.35, n=3)
        for side in (-0.85, 0.85):
            for j, hh in enumerate((0.95, 0.75, 0.55)):  # triple pipes, curved approx by 2 segments
                for (v0, v1, h0, h1) in [(-5.05,-5.75,hh+0.35,hh+0.12),(-5.75,-6.25,hh+0.12,hh-0.18)]:
                    a, bb = T(u+side, v0), T(u+side, v1)
                    # sloped thin quad as roof_quad in vertical plane
                    g.quad("accent", P(a,h0), P(bb,h1), P(bb,h1+0.05), P(a,h0+0.05), u=1, v=1)
            for v, h in [(-5.1,1.3),(-5.8,1.05),(-6.2,0.75)]:
                cc = T(u+side, v); B.column(cc[0], cc[1], 0, h, r=0.03, mat="accent")
    # chimney (photo: small stack rear)
    cc = T(-3.5, 3.2); g.box("wall", [cc[0], 7.0, -cc[1]], [0.7, 1.0, 0.7], yaw=yaw)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Graf Building", GERS, B,
      [0.96,0.94,0.90,1],[0.42,0.41,0.40,1],[0.16,0.19,0.23,1], PAR, PAR,
      "Manual bespoke from inventory description+Photos p.1 viewed (looking NE). White stucco International-style duplex, flat parapet 6.6m (ML 4.46m rejected for 2 stories, flagged), flanking flat garages, protruding vestibule w/ balcony+strap rail, portholes above balcony and in doors, triple pipe railings, corner windows. No generator, no photo textures.",
      texture="stucco")

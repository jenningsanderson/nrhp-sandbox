#!/usr/bin/env python3
"""MANUAL bespoke: Rankin Ranch / Jeannette Rankin Residence (76001119), c.1923.
Read nomination text + Photos PDF pp.1,3,5 (rear from SE; NW side+front;
landscape; captions pp.2,4,6).
Evidence: simple 1-story gable-roofed white-painted frame dwelling; ~25ft-sq
main block, similar gable wing off right (south) side, 30ft gable ell rear,
small enclosed gable porch left side; full-length front porch under roof-slope
overhang on 4 uncoursed-fieldstone piers + high fieldstone railing; full-length
gallery across end of 3-bay south wing, 4 square wood columns; smaller porch
NE corner of rear ell; brick chimney rear ell, 2 fieldstone fireplace chimneys
(one outside north gable end main, one inside opposite gable); mostly 1/1 sash;
rectangular shed-roofed bays both sides of south wing, 6/6 mullion sash; 5
entrances incl. double glass-panel door NE corner of main block.
Footprint (OSM) L: bar u-10.8..15.2 x v-0.6..7.8 (26x8.4m), south leg
u-9..1.4 x v-12.3..-0.7. Bar longer than text blocks alone (25ft main+similar
wing) - model footprint-rooted, wing elongated, flagged. Front = north (v+)
per 'NW side and front' photo: main gable end west w/ exterior fieldstone
chimney, front porch along north, ell extends south. Eave 3.2, ridge 5.9,
chimney 6.4 (ML 4.18/7.38 too tall for 1 story, flagged).
Local: u ESE along bar, v NNE (front)."""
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
 {'gersId':'1206b7d7-ea35-47f7-9cbd-e9e132f1e761','version':2,
  'outline':[[-111.569412,46.6294736],[-111.5697478,46.6295107],[-111.5697671,46.6294284],[-111.5697438,46.6294258],[-111.5697664,46.6293295],[-111.5696321,46.6293147],[-111.5696079,46.6294181],[-111.5694296,46.6293984],[-111.569412,46.6294736]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "76001119", "1206b7d7-ea35-47f7-9cbd-e9e132f1e761"
EU = (0.987, -0.16); EV = (0.16, 0.987)
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
YAW = math.atan2(-EU[1], EU[0])

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def wall(u0, v0, u1, v1, h, mat="wall", h0=0.0, off=0.0):
        a, bb = S(u0, v0, u1, v1); B.wall(a, bb, h, mat, h0, off)
    def box_uv(u0, u1, v0, v1, h0, h1, mat="trim"):
        c = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, v1-v0], yaw=YAW)
    def gable_uv(u0, u1, v0, v1, eave, top, axis="u", over=0.45):
        # axis u: ridge along u, gable faces at u ends; axis v: ridge along v
        if axis == "u":
            vm = (v0+v1)/2
            B.roof_quad("roof", (T(u0-over,v0-over),eave), (T(u1+over,v0-over),eave),
                        (T(u1+over,vm),top), (T(u0-over,vm),top))
            B.roof_quad("roof", (T(u1+over,v1+over),eave), (T(u0-over,v1+over),eave),
                        (T(u0-over,vm),top), (T(u1+over,vm),top))
            for u in (u0, u1):
                g.triangle("wall", P(T(u,v0),eave), P(T(u,v1),eave), P(T(u,vm),top))
        else:
            um = (u0+u1)/2
            B.roof_quad("roof", (T(u1+over,v0-over),eave), (T(u1+over,v1+over),eave),
                        (T(um,v1+over),top), (T(um,v0-over),top))
            B.roof_quad("roof", (T(u0-over,v1+over),eave), (T(u0-over,v0-over),eave),
                        (T(um,v0-over),top), (T(um,v1+over),top))
            for v in (v0, v1):
                g.triangle("wall", P(T(u0,v),eave), P(T(u1,v),eave), P(T(um,v),top))
    def block(u0, u1, v0, v1, eave, top, axis):
        wall(u0, v1, u1, v1, eave); wall(u1, v1, u1, v0, eave)
        wall(u1, v0, u0, v0, eave); wall(u0, v0, u0, v1, eave)
        wall(u0, v1, u1, v1, 0.45, "trim", 0, 0.04)   # foundation skirt front
        gable_uv(u0, u1, v0, v1, eave, top, axis)
    # main block (west): u-10.5..-2.9, v0.2..7.6 ; ridge along v (gable N/S)
    block(-10.5, -2.9, 0.2, 7.6, 3.2, 5.9, "v")
    # south/east wing: u-2.9..12.3, v0.6..7.2 ; ridge along u
    block(-2.9, 12.3, 0.6, 7.2, 2.8, 4.75, "u")
    # rear ell (south leg): u-8.8..-0.2, v-12.0..0.4 ; ridge along v
    block(-8.8, -0.2, -12.0, 0.4, 2.85, 4.95, "v")
    # enclosed porch, left/west side of main: u-12.3..-10.5? footprint west edge
    # is u-10.8, so inset: small gable porch on west face within bar width
    block(-10.5, -8.9, 2.2, 5.4, 2.5, 3.7, "u")
    # --- front porch (north, v7.6..9.0 overhang is outside footprint north
    # edge v7.8: porch roof slope from main/wing eave to piers at v8.6,
    # flagged slight overhang beyond OSM line as roof overhang in text)
    B.roof_quad("roof", (T(-10.6,8.75),2.55), (T(6.0,8.75),2.55),
                (T(6.0,7.0),3.35), (T(-10.6,7.0),3.35))
    box_uv(-10.6, 6.0, 7.55, 8.75, 0, 0.35, "trim")            # porch deck
    a, bb = S(-10.6, 8.78, 6.0, 8.78); B.strip(a, bb, 2.32, 2.58, "trim", 0)  # porch fascia
    for u in (-10.0, -5.2, -0.4, 4.4):                          # 4 fieldstone piers
        box_uv(u-0.42, u+0.42, 8.15, 8.75, 0.35, 2.55, "trim")
    for u0, u1 in [(-9.58,-5.62), (-4.78,-0.82), (0.02,3.98)]:  # high stone railing
        box_uv(u0, u1, 8.38, 8.68, 0.35, 1.25, "trim")
    # east-end gallery of south wing: u12.3..15.0, 4 square columns
    B.roof_quad("roof", (T(15.1,0.4),2.5), (T(15.1,7.4),2.5),
                (T(12.1,7.4),3.1), (T(12.1,0.4),3.1))
    box_uv(12.3, 15.0, 0.6, 7.2, 0, 0.35, "trim")
    for v in (1.0, 2.9, 4.8, 6.7):
        c = T(14.75, v); B.column(c[0], c[1], 0.35, 2.52, r=0.13, mat="trim", square=True)
    a, bb = S(14.75, 0.9, 14.75, 6.9); B.strip(a, bb, 1.15, 1.28, "trim", 0)
    # small porch NE corner of rear ell (east side, v-2.6..0.2)
    B.roof_quad("roof", (T(1.35,-2.7),2.45), (T(1.35,0.3),2.45),
                (T(-0.3,0.3),3.05), (T(-0.3,-2.7),3.05))
    box_uv(-0.2, 1.25, -2.6, 0.2, 0, 0.32, "trim")
    for v in (-2.35, -0.05):
        c = T(1.1, v); B.column(c[0], c[1], 0.32, 2.47, r=0.11, mat="trim", square=True)
    # shed-roofed bays both sides of south wing (6/6 sash)
    for v0, v1, sgn in [(7.2, 7.95, 1), (-0.15, 0.6, -1)]:
        box_uv(3.2, 6.4, min(v0,v1), max(v0,v1), 0.45, 2.35, "wall")
        B.roof_quad("roof", (T(3.05, v1+0.12*sgn), 2.42), (T(6.55, v1+0.12*sgn), 2.42),
                    (T(6.55, v0), 2.85), (T(3.05, v0), 2.85))
        a, bb = S(3.2, v1, 6.4, v1)
        for t in (0.2, 0.5, 0.8):
            B.rect(a, bb, t, 0.8, 0.85, 2.15, mullions=1)
    # chimneys: exterior fieldstone north gable main; interior opposite gable;
    # brick chimney rear ell
    box_uv(-7.35, -6.05, 7.55, 8.45, 0, 6.4, "trim")
    box_uv(-7.5, -5.9, 7.5, 8.5, 6.15, 6.4, "trim")
    c = T(-6.7, 0.9); g.box("trim", [c[0], 4.6, -c[1]], [1.0, 3.2, 1.0], yaw=YAW)
    c = T(-4.5, -8.5); g.box("accent", [c[0], 4.9, -c[1]], [0.75, 2.6, 0.75], yaw=YAW)
    c = T(8.5, 3.9); g.box("trim", [c[0], 4.7, -c[1]], [0.85, 2.4, 0.85], yaw=YAW)  # wing stone chimney in rear photo
    # --- fenestration 1/1 sash
    def win(u0, v0, u1, v1, ts, w=0.95, h0=0.95, h1=2.45):
        a, bb = S(u0, v0, u1, v1)
        for t in ts: B.rect(a, bb, t, w, h0, h1, mullions=0)
    def door(u0, v0, u1, v1, t, w=1.05, double=False):
        a, bb = S(u0, v0, u1, v1); B.door(a, bb, t, w=w, h0=0.35, h1=2.4, double=double, transom=False)
    # front (north): main windows flanking chimney, double glass door NE main,
    # wing windows + door
    win(-10.5, 7.6, -2.9, 7.6, [0.16, 0.84])
    door(-10.5, 7.6, -2.9, 7.6, 0.965, w=1.5, double=True)
    win(-2.9, 7.2, 12.3, 7.2, [0.08, 0.62, 0.78, 0.93])
    door(-2.9, 7.2, 12.3, 7.2, 0.30)
    # west gable end + enclosed porch window/door
    win(-10.5, 0.2, -10.5, 7.6, [0.14, 0.88])
    win(-10.5, 2.2, -10.5, 5.4, [0.5], w=0.85)
    # south side of wing + east gable/gallery door (3-bay end)
    win(12.3, 0.6, -2.9, 0.6, [0.12, 0.30, 0.72, 0.90])
    door(12.3, 0.6, -2.9, 0.6, 0.52)
    win(12.3, 7.2, 12.3, 0.6, [0.22, 0.78])
    door(12.3, 7.2, 12.3, 0.6, 0.5)
    # rear ell: east side windows + porch door, west side, south gable
    win(-0.2, 0.4, -0.2, -12.0, [0.42, 0.66, 0.88])
    door(-0.2, 0.4, -0.2, -12.0, 0.14)
    win(-8.8, -12.0, -8.8, 0.4, [0.18, 0.45, 0.72])
    win(-0.2, -12.0, -8.8, -12.0, [0.28, 0.72])
    door(-0.2, -12.0, -8.8, -12.0, 0.5)
    # main south face (into ell court) windows
    win(-2.9, 0.2, -10.5, 0.2, [0.18, 0.55])
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Rankin Ranch", GERS, B,
      [0.92,0.91,0.87,1], [0.45,0.44,0.42,1], [0.18,0.22,0.25,1], 3.2, 6.4,
      "Manual bespoke from nomination text + Photos pp.1,3,5 viewed. White 1-story frame: main block, east/south wing, rear ell south, enclosed west porch, front porch on 4 fieldstone piers+stone railing, east gallery 4 square columns, ell porch, shed bays 6/6, fieldstone+brick chimneys. Eave 3.2/ridge 5.9/chimney 6.4 by 1-story proportion (ML 4.18/7.38 rejected); 26m footprint bar longer than text blocks, flagged. No generator, no photo textures.",
      texture="clapboard")

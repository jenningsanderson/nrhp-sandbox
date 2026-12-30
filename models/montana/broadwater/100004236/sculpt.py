#!/usr/bin/env python3
"""MANUAL bespoke: Valley Masonic Lodge No. 21, Townsend (100004236).
Photos PDF fetch returned 1965-byte PNG placeholder (not a PDF); nomination
Text PDF embeds photos - viewed Text pp.28-32 (photo 0001 view NE, 0002 west
facade view E, 0003 view NE/south porch, 0004 south view N) + basement plan
p.27. Read S7. Evidence: 1948 one-story L-shaped Minimal Traditional, full
daylight basement, intersecting hip roofs asphalt shingles, base of L fronts
west on S Spruce, wood frame, asbestos-cement shingle siding (light grey-blue
in photos), entries W/S/E, interior brick chimney pierces north slope,
rectangular vented cupola central to N-S section, windows paired horizontal
2/2 double-hung except facade fixed picture windows; west facade recessed
central alcove, paired copper-clad doors + 2-light transom, 8-step concrete
stair flanked by planters, ribbon of four picture windows N and S of entry,
basement paired windows flanking steps; south main: paired windows upper+
lower, small enclosed porch pedimented gable off-centre west; east main:
small windows + shed-roof addition; south L: four ground openings, upper
blank; east L: two entries, wood stair to upper door; north longest: five
paired ground, three upper. Dark red-brown window frames in photos.
FOOTPRINT: Overture L polygon fits plan (rotated 22deg): main block
12.3 x 20.2 m, east wing to u=15.8, depth 11.4 m. Heights by photo:
basement+main eave 6.3 m, main hip 9.3, wing eave 5.9/hip 8.2, cupola 10.09;
Overture height 5.4 m is eave-ish, total overridden. Manifest total 14.14
rejected as implausible.
Local: u WSW->ENE (22deg), v SSE->NNW. Main u -11.8..0.5, v -11.9..8.3;
wing u 0.5..15.8, v -3.1..8.3. West facade u=-11.8.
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
 {'gersId':'52b35b29-0782-45c4-adf3-da7fa278d26c','version':3,
  'outline':[[-111.5176508,46.3193274],[-111.5179832,46.319235],[-111.5178847,46.319066],[-111.517737,46.3191071],[-111.5177802,46.3191813],[-111.5175955,46.3192326],[-111.5176508,46.3193274]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100004236", "52b35b29-0782-45c4-adf3-da7fa278d26c"
A = math.radians(22); EU = (math.cos(A), math.sin(A)); EV = (-math.sin(A), math.cos(A))
def T(u, v): return [u * EU[0] + v * EV[0], u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
YAW = math.atan2(-EU[1], EU[0]); EAVE, TOP = 6.3, 9.3
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = tuple(T(-2, 0))
    # L walls: main block taller, wing slightly lower eave
    walls = [
        (S(-11.8, -11.9, -11.8, -3.4), EAVE), (S(-11.8, -0.2, -11.8, 8.3), EAVE),  # west facade split at alcove
        (S(-11.8, 8.3, 15.8, 8.3), EAVE),         # north (longest)
        (S(15.8, 8.3, 15.8, -3.1), 5.9),          # east L rear
        (S(15.8, -3.1, 0.5, -3.1), 5.9),          # south L
        (S(0.5, -3.1, 0.5, -11.9), EAVE),         # east main (inner step)
        (S(0.5, -11.9, -11.8, -11.9), EAVE),      # south main
    ]
    for seg, h in walls:
        B.wall(seg[0], seg[1], h, "wall")
        B.strip(seg[0], seg[1], 0, 0.5, "trim", 0.09)            # concrete foundation
        B.strip(seg[0], seg[1], 2.62, 2.78, "trim", 0.06)        # floor band
        B.strip(seg[0], seg[1], h - 0.28, h, "trim", 0.20)       # truncated eave fascia
    def hip(u0, u1, v0, v1, eave, top, over=0.45):
        u0 -= over; u1 += over; v0 -= over; v1 += over
        if (u1 - u0) >= (v1 - v0):
            vm = (v0 + v1) / 2; inset = (v1 - v0) / 2 * 0.92
            r0, r1 = T(u0 + inset, vm), T(u1 - inset, vm)
            B.roof_quad("roof", (T(u0, v0), eave), (T(u1, v0), eave), (r1, top), (r0, top))
            B.roof_quad("roof", (T(u1, v1), eave), (T(u0, v1), eave), (r0, top), (r1, top))
            g.triangle("roof", P(T(u1, v0), eave), P(T(u1, v1), eave), P(r1, top))
            g.triangle("roof", P(T(u0, v1), eave), P(T(u0, v0), eave), P(r0, top))
        else:
            um = (u0 + u1) / 2; inset = (u1 - u0) / 2 * 0.92
            r0, r1 = T(um, v0 + inset), T(um, v1 - inset)
            B.roof_quad("roof", (T(u1, v0), eave), (T(u1, v1), eave), (r1, top), (r0, top))
            B.roof_quad("roof", (T(u0, v1), eave), (T(u0, v0), eave), (r0, top), (r1, top))
            g.triangle("roof", P(T(u0, v1), eave), P(T(u1, v1), eave), P(r1, top))
            g.triangle("roof", P(T(u1, v0), eave), P(T(u0, v0), eave), P(r0, top))
    hip(-11.8, 0.5, -11.9, 8.3, EAVE, TOP)          # main N-S hip
    hip(0.5, 15.8, -3.1, 8.3, 5.9, 8.2)             # east wing hip (intersecting)
    # vented cupola central to N-S section + brick chimney north slope
    c = T(-5.6, 1.5); g.box("wall", [c[0], 9.45, -c[1]], [2.2, 0.85, 1.3], yaw=YAW)
    g.box("roof", [c[0], 9.98, -c[1]], [2.5, 0.22, 1.6], yaw=YAW)
    for du in (-0.6, 0.6):
        cc = T(-5.6 + du, 0.82); g.box("accent", [cc[0], 9.45, -cc[1]], [0.55, 0.45, 0.1], yaw=YAW)
    c = T(-8.5, 6.2); g.box("accent", [c[0], 8.15, -c[1]], [0.75, 1.7, 0.75], yaw=YAW)
    # west facade: recessed alcove, copper doors, ribbon picture windows, basement pairs
    B.c = tuple(T(-5.6, -1.8))
    west = S(-11.8, -11.9, -11.8, 8.3)
    def wt(v): return (v + 11.9) / 20.2
    seg=S(-11.8,-3.4,-11.8,-0.2); B.wall(seg[0],seg[1],2.7,"wall")
    alc = S(-11.35, -3.4, -11.35, -0.2)
    B.wall(alc[0], alc[1], 5.9, "wall", 2.7, 0)
    for seg in [S(-11.8, -3.4, -11.35, -3.4), S(-11.35, -0.2, -11.8, -0.2)]:
        B.wall(seg[0], seg[1], 5.9, "wall", 2.7, 0)
    B.door(alc[0], alc[1], 0.5, w=1.9, h0=2.7, h1=5.15, double=True, transom=True)
    B.steps(west[0], west[1], wt(-1.8), w=3.0, top=2.7, n=8)
    for v in (-3.9, 0.3):  # concrete planters flanking stair
        cc = T(-12.7, v); g.box("trim", [cc[0], 1.15, -cc[1]], [1.7, 2.3, 1.0], yaw=YAW)
    for v0 in (-10.6, 1.2):  # ribbon of four picture windows each side
        for i in range(4):
            B.rect(west[0], west[1], wt(v0 + i * 1.55), 1.35, 3.85, 5.55, mullions=0)
    for v in (-6.2, 2.6):    # basement paired windows flanking steps
        B.rect(west[0], west[1], wt(v), 1.9, 0.75, 1.95, mullions=1)
    def paired(seg, t, h0=3.9):
        B.rect(seg[0], seg[1], t, 1.85, h0, h0 + 1.25, mullions=1)
    # south main: paired upper+lower, enclosed porch off-centre west
    B.c = tuple(T(-5.6, -4))
    south = S(0.5, -11.9, -11.8, -11.9)
    def st(u): return (0.5 - u) / 12.3
    for u in (-10.2, -2.2):
        paired(south, st(u)); paired(south, st(u), 0.85)
    porch = S(-7.6, -13.15, -5.4, -13.15)
    B.wall(porch[0], porch[1], 3.15, "wall")
    for seg in [S(-7.6, -11.9, -7.6, -13.15), S(-5.4, -13.15, -5.4, -11.9)]:
        B.wall(seg[0], seg[1], 3.15, "wall")
    B.door(porch[0], porch[1], 0.5, w=1.0, h0=0.25, h1=2.45, transom=False)
    B.rect(S(-7.6, -11.9, -7.6, -13.15)[0], S(-7.6, -11.9, -7.6, -13.15)[1], 0.5, 0.8, 1.5, 2.4, mullions=0)
    g.triangle("wall", P(T(-7.75, -13.3), 3.15), P(T(-5.25, -13.3), 3.15), P(T(-6.5, -13.3), 3.95))
    B.roof_quad("roof", (T(-7.85, -13.35), 3.15), (T(-6.5, -13.35), 3.95),
                (T(-6.5, -11.75), 3.95), (T(-7.85, -11.75), 3.15))
    B.roof_quad("roof", (T(-6.5, -13.35), 3.95), (T(-5.15, -13.35), 3.15),
                (T(-5.15, -11.75), 3.15), (T(-6.5, -11.75), 3.95))
    # north longest: five paired ground, three upper
    B.c = tuple(T(2, 2))
    north = S(-11.8, 8.3, 15.8, 8.3)
    for u in (-8.5, -3.5, 2.5, 8.0, 13.0):
        paired(north, (u + 11.8) / 27.6, 0.95)
    for u in (-7.0, 0.5, 8.0):
        paired(north, (u + 11.8) / 27.6, 4.0)
    # south L: four ground openings, upper blank
    B.c = tuple(T(8, 2.6))
    sl = S(15.8, -3.1, 0.5, -3.1)
    B.rect(sl[0], sl[1], (15.8 - 2.6) / 15.3, 1.0, 0.95, 2.2, mullions=0)
    for u in (6.2, 10.0, 13.8):
        paired(sl, (15.8 - u) / 15.3, 0.95)
    # east L rear: upper door + wood stair, ground door
    east = S(15.8, 8.3, 15.8, -3.1)
    B.door(east[0], east[1], (8.3 - 1.5) / 11.4, w=1.0, h0=2.7, h1=4.9, transom=False)
    B.door(east[0], east[1], (8.3 - 6.5) / 11.4, w=1.0, h0=0.15, h1=2.35, transom=False)
    for i in range(7):
        cc = T(16.55, 0.2 - i * 0.38)
        g.box("trim", [cc[0], 2.45 - i * 0.34, -cc[1]], [1.15, 0.14, 0.42], yaw=YAW)
    # east main inner step: small windows + shed addition
    B.c = tuple(T(-5.6, -7))
    em = S(0.5, -3.1, 0.5, -11.9)
    B.rect(em[0], em[1], 0.35, 0.95, 4.1, 5.25, mullions=0)
    paired(em, 0.55, 3.9); paired(em, 0.8, 0.95)
    c = T(1.55, -5.2); g.box("wall", [c[0], 1.35, -c[1]], [2.1, 2.7, 3.4], yaw=YAW)
    B.roof_quad("roof", (T(0.4, -7.0), 3.05), (T(2.75, -7.0), 2.62),
                (T(2.75, -3.4), 2.62), (T(0.4, -3.4), 3.05))
    B.door(S(2.6, -3.4, 2.6, -7.0)[0], S(2.6, -3.4, 2.6, -7.0)[1], 0.5, w=0.95, h0=0.15, h1=2.3, transom=False)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Valley Masonic Lodge No. 21", GERS, B,
      [0.72, 0.76, 0.78, 1], [0.45, 0.47, 0.48, 1], [0.35, 0.20, 0.16, 1], EAVE, 10.09,
      "Manual bespoke from S7 + Text-PDF embedded photos pp.28-32 viewed (Photos PDF placeholder PNG). L-plan asbestos-shingle lodge, daylight basement, intersecting hips eave 6.3 top 8.9, vented cupola 10.09, west ribbon picture windows + copper doors + 8-step stair/planters, south enclosed porch, paired 2/2 windows. No generator, no photo textures.",
      texture="clapboard")

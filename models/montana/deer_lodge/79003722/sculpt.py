#!/usr/bin/env python3
"""MANUAL bespoke: City Hall (79003722), Anaconda, 1895, late Victorian
eclectic. Read S7 + Photos pp.1 (west/Cedar, fire hall) & 3 (north/
Commercial entrance), captions pp.2,4. Cache-first, no NPS fetch.
Local u=east(-13deg), v=north(77deg). OSM footprint 16.5x29.4m vs text
53x102ft=16.2x31.1 (length 1.7m short, flagged). Brick on rock-faced
granite foundation; N entrance dentiled arch/Corinthian pilasters,
keyhole window, Roman-arch dormer, inset between NW stair tower
(diagonal 1/1 windows, clock tower removed 1970s - NOT modeled) and
NE bay w/ French chateau (steep hip) roof; W facade council bay
(square->arcuated->rounded dormer 3 lancets, circular+keyhole) and
fire pavilion (2 vehicle bays, 2 large Romanesque windows, Loire
gable dormer 3 arched, end piers); plain S wing w/ garage (p.1).
Heights photo-ratio; ML 6.20 superseded."""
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
 {'gersId':'86d9e915-3d11-4d85-8c04-b0288d2f7544','version':2,
  'outline':[[-112.9480743,46.1293934],[-112.9482828,46.1294274],[-112.9483706,46.1291684],[-112.9481621,46.1291345],[-112.9480743,46.1293934]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "79003722", "86d9e915-3d11-4d85-8c04-b0288d2f7544"
ANG = math.radians(-13)
def T(u, v): return [u*math.cos(ANG)-v*math.sin(ANG), u*math.sin(ANG)+v*math.cos(ANG)]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def centre(u, v): B.c = tuple(T(u, v))
    def walls(u0, u1, v0, v1, h, mat="wall", h0=0.0):
        centre((u0+u1)/2, (v0+v1)/2)
        for a, bb in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.wall(a, bb, h, mat, h0, 0)
    def hip(u0, u1, v0, v1, eave, top, inset_v, mat="roof", over=0.35):
        um = (u0+u1)/2
        B.roof_quad(mat, (T(u1+over, v0-over), eave), (T(u1+over, v1+over), eave),
                    (T(um, v1-inset_v), top), (T(um, v0+inset_v), top))
        B.roof_quad(mat, (T(u0-over, v1+over), eave), (T(u0-over, v0-over), eave),
                    (T(um, v0+inset_v), top), (T(um, v1-inset_v), top))
        g.triangle(mat, P(T(u0-over, v1+over), eave), P(T(u1+over, v1+over), eave), P(T(um, v1-inset_v), top))
        g.triangle(mat, P(T(u1+over, v0-over), eave), P(T(u0-over, v0-over), eave), P(T(um, v0+inset_v), top))

    # main block + granite foundation + cornice
    walls(-8.2, 8.2, -14.7, 14.7, 8.8, "wall")
    centre(0, 0)
    for a, bb in [S(-8.2, -14.7, 8.2, -14.7), S(8.2, -14.7, 8.2, 14.7),
                  S(8.2, 14.7, -8.2, 14.7), S(-8.2, 14.7, -8.2, -14.7)]:
        B.strip(a, bb, 0, 1.15, "roof", 0.09)          # rock-faced granite
        B.strip(a, bb, 8.35, 8.8, "trim", 0.16)        # ashlar cornice
        B.strip(a, bb, 4.55, 4.78, "trim", 0.07)       # string course
    hip(-8.2, 8.2, -14.7, 12.5, 8.8, 12.3, 5.5)

    # NW stair tower (projecting, flat top; clock tower removed)
    walls(-8.55, -4.6, 10.3, 15.05, 10.15, "wall")
    centre(-6.6, 12.7)
    for a, bb in [S(-8.55, 15.05, -4.6, 15.05), S(-8.55, 10.3, -8.55, 15.05)]:
        B.strip(a, bb, 0, 1.15, "roof", 0.09); B.strip(a, bb, 9.75, 10.15, "trim", 0.15)
    p = T(-6.6, 12.7); g.box("roof", [p[0], 10.12, -p[1]], [3.9, 0.14, 4.7], yaw=-ANG)
    # diagonal stair windows: west face rising S->N, north face pair
    a, bb = S(-8.55, 10.3, -8.55, 15.05)
    for t, h0 in [(0.22, 1.7), (0.48, 3.9), (0.74, 6.1)]:
        B.arch(a, bb, t, 0.72, h0, h0+1.7)
    B.rect(a, bb, 0.5, 1.5, 8.55, 9.6, mullions=1)
    a, bb = S(-8.55, 15.05, -4.6, 15.05)
    for t, h0 in [(0.3, 2.0), (0.3, 5.2), (0.72, 3.6), (0.72, 6.8)]:
        B.arch(a, bb, t, 0.68, h0, h0+1.55)

    # NE bay + French chateau steep hip roof + classical dormer
    walls(4.2, 8.45, 9.3, 15.0, 9.15, "wall")
    centre(6.3, 12.2)
    for a, bb in [S(4.2, 15.0, 8.45, 15.0), S(8.45, 15.0, 8.45, 9.3)]:
        B.strip(a, bb, 0, 1.15, "roof", 0.09); B.strip(a, bb, 8.7, 9.15, "trim", 0.15)
    hip(4.2, 8.45, 9.3, 15.0, 9.15, 13.9, 2.6)
    a, bb = S(4.2, 15.0, 8.45, 15.0)
    B.rect(a, bb, 0.5, 1.15, 1.8, 4.1, mullions=1)
    B.arch(a, bb, 0.5, 1.15, 5.5, 8.1)
    a, bb = S(8.45, 15.0, 8.45, 9.3)   # east face (p.3 blank-ish, 1+1)
    B.rect(a, bb, 0.35, 1.0, 1.9, 4.0, mullions=0)
    B.arch(a, bb, 0.35, 0.9, 5.6, 7.9)
    # dormer on chateau north slope
    centre(6.3, 14.6); a, bb = S(5.55, 14.85, 7.05, 14.85)
    B.wall(a, bb, 11.15, "wall", 9.3, 0); B.arch(a, bb, 0.5, 0.85, 9.65, 11.0)
    g.triangle("trim", P(T(5.45, 14.9), 11.15), P(T(7.15, 14.9), 11.15), P(T(6.3, 14.9), 11.75))

    # north entrance bay between towers
    centre(0, 10); a, bb = S(-4.6, 14.7, 4.2, 14.7)
    for t in (0.14, 0.30):  # paired tall arched upper + rect ground (p.3 left)
        B.arch(a, bb, t, 1.05, 5.45, 8.15); B.rect(a, bb, t, 1.05, 1.75, 4.25, mullions=1)
    # central dentiled arch, pilasters, double door, fanlight, keyhole
    B.poly(a, bb, 0.565, 2.5, [(-.5, 0.9), (.5, 0.9), (.5, 4.35), (0, 5.15), (-.5, 4.35)], "trim", 0.10)
    B.poly(a, bb, 0.565, 2.05, [(-.5, 0.95), (.5, 0.95), (.5, 4.25), (0, 4.95), (-.5, 4.25)], "accent", 0.13)
    B.poly(a, bb, 0.565, 0.09, [(-.5, 0.95), (.5, 0.95), (.5, 3.6), (-.5, 3.6)], "trim", 0.16)
    for t in (0.425, 0.705):  # Corinthian pilasters approx
        B.poly(a, bb, t, 0.42, [(-.5, 1.1), (.5, 1.1), (.5, 4.5), (-.5, 4.5)], "trim", 0.15)
        B.poly(a, bb, t, 0.6, [(-.5, 4.5), (.5, 4.5), (.5, 4.85), (-.5, 4.85)], "trim", 0.17)
    for i in range(9):  # dentils over arch
        B.poly(a, bb, 0.44+i*0.031, 0.16, [(-.5, 5.02), (.5, 5.02), (.5, 5.24), (-.5, 5.24)], "trim", 0.16)
    B.steps(a, bb, 0.565, w=2.6, top=0.95, n=4)
    # Moorish keyhole above door: disc + tapered stem
    B.disc(a, bb, 0.565, 1.25, 6.85, "accent", 0.10, ring=True)
    B.poly(a, bb, 0.565, 0.62, [(-.5, 5.45), (.5, 5.45), (.28, 6.45), (-.28, 6.45)], "accent", 0.10)
    # Roman-arch dormer with pediment above entrance
    a2, bb2 = S(-1.15, 14.35, 1.15, 14.35); centre(0, 10)
    B.wall(a2, bb2, 10.9, "wall", 8.8, 0); B.arch(a2, bb2, 0.5, 1.0, 9.15, 10.7)
    for t in (0.08, 0.92): B.poly(a2, bb2, t, 0.22, [(-.5, 8.9), (.5, 8.9), (.5, 10.9), (-.5, 10.9)], "trim", 0.10)
    g.triangle("trim", P(T(-1.35, 14.4), 10.9), P(T(1.35, 14.4), 10.9), P(T(0, 14.4), 11.65))

    # ---- west facade: council bay v[1.5,9.5] projecting ----
    walls(-8.75, -8.2, 1.5, 9.5, 8.8, "wall")
    centre(-8.5, 5.5); a, bb = S(-8.75, 1.5, -8.75, 9.5)
    for t in (0.22, 0.5, 0.78):
        B.rect(a, bb, t, 1.15, 1.8, 4.15, mullions=1)          # square 1/1 stone lintels
        B.poly(a, bb, t, 1.3, [(-.5, 4.35), (.5, 4.35), (.5, 5.05), (-.5, 5.05)], "trim", 0.08)  # garland panel
        B.arch(a, bb, t, 1.15, 5.45, 8.05)                      # arcuated 2nd
    # rounded dormer, 3 lancets (gothic tracery)
    a2, bb2 = S(-8.85, 2.6, -8.85, 8.4); centre(-6, 5.5)
    B.wall(a2, bb2, 10.55, "wall", 8.8, 0)
    for t in (0.28, 0.5, 0.72): B.gothic(a2, bb2, t, 0.85, 9.0, 10.45)
    # barrel cap over dormer (half-cylinder approx via roof quads arc)
    for i in range(6):
        ang0, ang1 = math.pi*i/6, math.pi*(i+1)/6
        def arc(ang, v): return (T(-8.85+0.0, v), 0)  # placeholder replaced below
        u0 = -8.85 + 0.55*math.sin(ang0); h0 = 10.55 + 0.85*math.cos(ang0)*0+0.0
        # simple: sloped cap from face top back to main roof
        B.roof_quad("roof", (T(-8.95, 2.5), 10.55), (T(-8.95, 8.5), 10.55),
                    (T(-6.9, 8.5), 11.7), (T(-6.9, 2.5), 11.7)) if i == 0 else None
    centre(-4, 0); a, bb = S(-8.2, -1.0, -8.2, 10.3)
    B.disc(a, bb, 0.13, 1.05, 6.9, "accent", 0.10, ring=True)   # circular S of bay
    B.disc(a, bb, 0.93, 0.95, 7.0, "accent", 0.10, ring=True)   # keyhole-ish N
    B.poly(a, bb, 0.93, 0.5, [(-.5, 5.7), (.5, 5.7), (.28, 6.65), (-.28, 6.65)], "accent", 0.10)

    # ---- west fire pavilion v[-11,-1] projecting, Loire gable dormer
    walls(-8.85, -8.2, -11.0, -1.0, 8.8, "wall")
    centre(-8.5, -6.0); a, bb = S(-8.85, -11.0, -8.85, -1.0)
    for t in (0.27, 0.73):
        # vehicle bay: tall dark opening, pier between
        B.poly(a, bb, t, 3.35, [(-.5, 0.25), (.5, 0.25), (.5, 4.55), (-.5, 4.55)], "accent", 0.09)
        B.poly(a, bb, t, 3.55, [(-.5, 4.55), (.5, 4.55), (.5, 4.85), (-.5, 4.85)], "trim", 0.10)
        B.arch(a, bb, t, 2.7, 5.35, 8.2)                       # large Romanesque
        for dt in (-0.09, 0, 0.09):
            B.poly(a, bb, t+dt, 0.09, [(-.5, 5.35), (.5, 5.35), (.5, 7.7), (-.5, 7.7)], "trim", 0.13)
    for t in (0.03, 0.5, 0.97):  # brick piers / end piers
        B.poly(a, bb, t, 0.65, [(-.5, 0), (.5, 0), (.5, 9.6), (-.5, 9.6)], "wall", 0.14)
    # gable dormer: face + 3 arched (Palladian) + cross-gable roof to E
    a2, bb2 = S(-8.9, -9.6, -8.9, -2.4); centre(-6, -6.0)
    B.wall(a2, bb2, 11.35, "wall", 8.8, 0)
    for t, hh in [(0.28, 10.9), (0.5, 11.2), (0.72, 10.9)]:
        B.arch(a2, bb2, t, 1.0, 9.35, hh)
    g.triangle("wall", P(T(-8.9, -9.6), 11.35), P(T(-8.9, -2.4), 11.35), P(T(-8.9, -6.0), 13.35))
    B.roof_quad("roof", (T(-9.15, -9.85), 11.35), (T(-5.2, -9.85), 11.35),
                (T(-5.2, -6.0), 13.35), (T(-9.15, -6.0), 13.35))
    B.roof_quad("roof", (T(-5.2, -2.15), 11.35), (T(-9.15, -2.15), 11.35),
                (T(-9.15, -6.0), 13.35), (T(-3.5, -6.0), 13.35))

    # plain south wing west face + garage door (p.1 right)
    centre(-4, -12.85); a, bb = S(-8.2, -14.7, -8.2, -11.0)
    B.poly(a, bb, 0.5, 3.4, [(-.5, 0), (.5, 0), (.5, 6.1), (-.5, 6.1)], "trim", 0.05)
    B.rect(a, bb, 0.5, 2.7, 0.2, 2.9, mullions=2)
    B.rect(a, bb, 0.5, 1.4, 5.6, 7.1, mullions=1)

    # east + south elevations inferred (plain brick, regular windows)
    centre(4, 0); a, bb = S(8.2, 9.3, 8.2, -14.7)
    for t in (0.18, 0.38, 0.58, 0.78, 0.93):
        B.arch(a, bb, t, 1.05, 5.5, 8.05); B.rect(a, bb, t, 1.05, 1.85, 4.2, mullions=1)
    centre(0, -10); a, bb = S(8.2, -14.7, -8.2, -14.7)
    for t in (0.2, 0.42, 0.68, 0.87):
        B.arch(a, bb, t, 1.05, 5.5, 8.05); B.rect(a, bb, t, 1.05, 1.85, 4.2, mullions=1)
    B.door(a, bb, 0.55, w=1.1, h0=0.4, h1=2.7, transom=True)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "City Hall", GERS, B,
        [0.48, 0.27, 0.20, 1], [0.28, 0.27, 0.28, 1], [0.15, 0.17, 0.19, 1],
        8.8, 13.9,
        "Manual bespoke S7+Photos pp.1,3: eave8.8 main hip12.3 chateau13.9 fire gable13.35 photo-ratio (ML6.20 superseded, clock tower removed not modeled); footprint 29.4m vs text 102ft flagged. No generator/photo textures.",
        texture="brick")

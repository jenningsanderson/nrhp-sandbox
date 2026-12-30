#!/usr/bin/env python3
"""MANUAL bespoke: St. Joseph Catholic Church (91000379), Hardin, 1919.
Read S7 + Photos pp.1,3,5 (captions 2,4,6: north side, facing east/front,
west(rear)+south side).
Evidence: Late Gothic Revival, rectangular gable-roofed, vestibule + steepled
tower centrally on front (west) end, brick bearing walls on elevated concrete
foundation tooled as cut stone, concrete steps + iron rails, pair of wooden
doors under Gothic transom with simple tracery, bracketed overdoor/gabled
porch, two small Gothic windows above overdoor below architrave moulding
wrapping square tower, second architrave at main-gable-peak level forming
square base for octagonal steeple roof, large louvered Gothic opening with
tracery between mouldings, sides 8 bays by brick buttresses with diagonal
corner buttresses, Gothic tracery windows in middle 6 bays each side, dark
brown brick surrounds vs light brown body, basement 1-over-1 under each side
window, small gabled rear vestibule centrally at rear (east) with small round
stained window over its roof peak, single Gothic window each side of tower,
small shed-roof enclosure north side of tower, chimney near rear ridge (photo).
Footprint (OSM w815131171, named Saint Joseph Catholic Church): 24.4x12.8m
rectangle x-12.28..12.16,y-6.35..6.41. Interpreted as including projecting
tower/porch at west and rear vestibule at east: nave front x=-10.8, rear
x=10.6. Heights by photo proportion: eave 6.6, ridge 10.6, spire cross 16.9;
manifest area-default total 13.84m rejected as too low for tower+spire in
photos, flagged. Plan x=east,y=north; front faces west.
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
 {'gersId':'bb2b8eb7-f664-4d01-bf8b-329f3270d59c','version':1,
  'outline':[[-107.6077956,45.735869],[-107.6081101,45.7358672],[-107.6081087,45.7357536],[-107.6080295,45.735754],[-107.6078302,45.7357538],[-107.6077956,45.7357538],[-107.6077956,45.7358168],[-107.6077956,45.735869]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "91000379", "bb2b8eb7-f664-4d01-bf8b-329f3270d59c"
EAVE, RIDGE, TOTAL = 6.6, 10.6, 16.9

def gothic_win(B, a, b, t, w, h0, h1):
    """Gothic window, dark-brown brick surround (roof mat) + tracery mullion."""
    def outline(wid, hh0, hh1):
        return [(-.5, hh0), (.5, hh0), (.5, hh1 - wid * .55), (0, hh1),
                (-.5, hh1 - wid * .55)]
    B.poly(a, b, t, w + 0.34, outline(w + 0.34, h0 - 0.06, h1 + 0.14), "roof", 0.055)
    B.poly(a, b, t, w, outline(w, h0, h1), "accent", 0.075)
    B.poly(a, b, t, 0.08, [(-.5, h0), (.5, h0), (.5, h1 - w * .35),
                           (-.5, h1 - w * .35)], "roof", 0.09)
    B.poly(a, b, t, w + 0.3, [(-.5, h0 - .16), (.5, h0 - .16), (.5, h0 - .03),
                              (-.5, h0 - .03)], "trim", 0.09)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = (0.0, 0.0)
    XF, XR, YS, YN = -10.8, 10.6, -6.35, 6.35
    faces = {"north": ([XF, YN], [XR, YN]), "south": ([XR, YS], [XF, YS]),
             "front": ([XF, YS], [XF, YN]), "rear": ([XR, YN], [XR, YS])}
    for name, (a, bb) in faces.items():
        B.wall(a, bb, EAVE, "wall", 0, 0)
        B.strip(a, bb, 0, 1.25, "trim", 0.06)       # elevated concrete foundation
        B.strip(a, bb, EAVE - 0.28, EAVE, "roof", 0.10)  # dark eave band
    # steep gable roof, ridge E-W, gable triangles front/rear
    B.gable(XF, XR, YS, YN, EAVE, RIDGE, axis="x", over=0.35)
    # side windows: 6 bays, buttresses between, basement windows below
    win_x = [-7.6, -4.55, -1.5, 1.55, 4.6, 7.65]
    for name in ("north", "south"):
        a, bb = faces[name]; L = XR - XF
        for x in win_x:
            t = (x - XF) / L if name == "north" else (XR - x) / L
            gothic_win(B, a, bb, t, 1.15, 2.7, 5.95)
            B.rect(a, bb, t, 0.85, 0.35, 1.1, mullions=0)
        for x in [-9.1, -6.05, -3.0, 0.05, 3.1, 6.15, 9.2]:  # buttresses
            yy = YN if name == "north" else YS
            s = 1 if name == "north" else -1
            B.box("wall", x - 0.36, x + 0.36, min(yy, yy + s * 0.30),
                  max(yy, yy + s * 0.30), 0, 4.6)
            B.box("wall", x - 0.30, x + 0.30, min(yy, yy + s * 0.30),
                  max(yy, yy + s * 0.30), 4.6, 5.5)
            B.box("roof", x - 0.38, x + 0.38, min(yy, yy + s * 0.32),
                  max(yy, yy + s * 0.32), 5.5, 5.68)
    # diagonal corner buttresses at front corners (photo p.3)
    for yy in (YS, YN):
        s = 1 if yy > 0 else -1
        g.box("wall", [XF - 0.05, 2.1, -(yy + s * 0.1)], [0.58, 4.2, 0.58],
              yaw=math.radians(45))
        g.box("roof", [XF - 0.05, 4.3, -(yy + s * 0.1)], [0.68, 0.18, 0.68],
              yaw=math.radians(45))
    # front facade flanking Gothic windows + basement windows
    a, bb = faces["front"]
    for t in (0.17, 0.83):
        gothic_win(B, a, bb, t, 1.2, 2.7, 5.95)
        B.rect(a, bb, t, 0.85, 0.35, 1.1, mullions=0)
    # rear: round window over vestibule roof, flanking Gothic windows
    a, bb = faces["rear"]
    B.disc(a, bb, 0.5, 1.15, 8.15, "accent", 0.08, ring=True)
    B.disc(a, bb, 0.5, 0.4, 8.15, "trim", 0.10)
    for t in (0.16, 0.84):
        gothic_win(B, a, bb, t, 1.1, 2.7, 5.8)
        B.rect(a, bb, t, 0.8, 0.35, 1.1, mullions=0)
    # rear gabled vestibule (within footprint east edge)
    B.c = (11.4, 0.0)
    rv = {"e": ([12.16, -2.1], [12.16, 2.1]), "n": ([XR, 2.1], [12.16, 2.1]),
          "s": ([12.16, -2.1], [XR, -2.1])}
    for a, bb in rv.values():
        B.wall(a, bb, 4.1, "wall", 0, 0); B.strip(a, bb, 0, 1.25, "trim", 0.06)
    B.gable(XR - 0.2, 12.16, -2.1, 2.1, 4.1, 5.6, axis="x", over=0.25)
    B.door(rv["e"][0], rv["e"][1], 0.5, w=1.1, h0=0.15, h1=2.5, transom=True)
    B.steps(rv["e"][0], rv["e"][1], 0.5, w=1.8, top=0.5, n=3)
    # tower: square, projecting west of facade, to architrave at ridge level
    B.c = (-11.15, 0.0)
    TX0, TX1, TY = -12.35, -9.95, 1.95
    tf = {"w": ([TX0, -TY], [TX0, TY]), "n": ([TX0, TY], [TX1, TY]),
          "s": ([TX1, -TY], [TX0, -TY])}
    for a, bb in tf.values():
        B.wall(a, bb, 11.15, "wall", 0, 0)
        B.strip(a, bb, 0, 1.25, "trim", 0.06)
        B.strip(a, bb, 7.55, 7.85, "roof", 0.14)    # lower architrave
        B.strip(a, bb, 10.55, 10.9, "roof", 0.16)   # upper architrave / spire base
    a, bb = tf["w"]
    gothic_win(B, a, bb, 0.5, 1.35, 8.25, 10.45)    # louvered Gothic opening
    for t in (0.32, 0.68):                          # two small Gothic windows
        gothic_win(B, a, bb, t, 0.55, 6.55, 7.45)
    for name in ("n", "s"):                         # tower side Gothic windows
        a, bb = tf[name]
        gothic_win(B, a, bb, 0.5, 0.95, 3.4, 6.2)
    # gabled entry porch/vestibule projecting from tower base (photo p.3)
    B.c = (-13.0, 0.0)
    PX0 = -13.55
    pf = {"w": ([PX0, -1.55], [PX0, 1.55]), "n": ([PX0, 1.55], [TX0, 1.55]),
          "s": ([TX0, -1.55], [PX0, -1.55])}
    for a, bb in pf.values():
        B.wall(a, bb, 4.35, "wall", 0, 0); B.strip(a, bb, 0, 1.25, "trim", 0.06)
    B.gable(PX0, TX0 + 0.3, -1.55, 1.55, 4.35, 6.05, axis="x", over=0.28)
    a, bb = pf["w"]
    B.gothic(a, bb, 0.5, 1.9, 3.55, 5.15)           # Gothic transom w/ tracery
    B.door(a, bb, 0.5, w=1.8, h0=1.25, h1=3.55, double=True, transom=False)
    B.steps(a, bb, 0.5, w=2.6, top=1.25, n=6)
    for yy in (-1.75, 1.75):                        # iron guardrails (accent)
        B.box("accent", -15.1, PX0, yy - 0.04, yy + 0.04, 1.55, 1.65)
    # shed-roof enclosure north side of tower
    B.c = (-11.2, 2.6)
    B.box("wall", -12.3, -10.1, TY, 3.15, 0, 2.9)
    B.roof_quad("roof", ([-12.4, 3.25], 2.9), ([-10.0, 3.25], 2.9),
                ([-10.0, TY], 3.55), ([-12.4, TY], 3.55))
    # octagonal spire on square base + corner gablets + cross
    cx, cy = (TX0 + TX1) / 2, 0.0
    base = [(cx + 1.88 * math.cos(math.pi / 8 + i * math.pi / 4),
             cy + 1.88 * math.sin(math.pi / 8 + i * math.pi / 4)) for i in range(8)]
    for i in range(8):
        p, q = base[i], base[(i + 1) % 8]
        g.triangle("roof", P(p, 11.15), P(q, 11.15), P([cx, cy], 16.15))
    for dx, dy in [(-1.75, -1.75), (-1.75, 1.75), (1.75, -1.75), (1.75, 1.75)]:
        g.box("roof", [cx + dx, 11.55, -(cy + dy)], [0.42, 0.7, 0.42],
              yaw=math.radians(45))                # corner pinnacle/gablet
    B.box("accent", cx - 0.05, cx + 0.05, -0.05, 0.05, 16.05, TOTAL)
    B.box("accent", cx - 0.05, cx + 0.05, -0.34, 0.34, 16.45, 16.55)
    # chimney near rear ridge (photo p.1)
    B.chimney(8.9, 0.9, 9.6, 11.6, w=0.65)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "St. Joseph Catholic Church", GERS, B,
                [0.72, 0.57, 0.44, 1], [0.37, 0.31, 0.27, 1], [0.17, 0.19, 0.22, 1],
                EAVE, TOTAL,
                "Manual bespoke from S7+Photos pp.1,3,5 viewed. Light-brown brick, "
                "dark-brown surrounds, steep gable eave 6.6/ridge 10.6m, central "
                "west tower with architraves, louvered Gothic opening, octagonal "
                "spire+cross 16.9m by photo proportion (area-default 13.84m "
                "rejected, flagged), 6 Gothic bays/side between buttresses, "
                "raised concrete foundation, rear gabled vestibule + round "
                "window. Footprint incl. tower/porch+rear vestibule. No "
                "generator, no photo textures.",
                texture="brick")

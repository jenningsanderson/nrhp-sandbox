#!/usr/bin/env python3
"""MANUAL bespoke model: Miles City Steam Laundry (79001400), Miles City.

Sculpted from nomination DESCRIPTION (.cache-nrhp-text/79001400.txt) and
Photos PDF p.1 viewed from cache (looking SE at NW corner, caption p.2),
NOT the generic generator. No photo textures, no NPS fetch.
Evidence: detached two-story unreinforced brick, 51'x116', erected 1908
one story, second floor c.1910-12; tall 1/1 double-hung windows in
flattened/segmental soldier-brick arches; Bridge St (NW/front) first
floor casements with transoms in original openings, single glazed door
+ transom, 3 concrete steps ~20in above sidewalk; Eighth St (SW/west)
facade five bays divided by two-story pilasters to cornice, two doors
plus overhead door installed 1978 in fourth bay replacing two windows;
brick corner pilasters, front pilasters first floor only; five corbelled
brick courses at cornice, three-course corbelling above first-floor
windows, string courses under first-floor sills and at second-floor
line, interrupted by pilasters; single brick chimney above roof
adjacent to parapet on Eighth St facade. Photo p.1: front 6 upper
windows, lower 2+2 casements + door near west corner + 1 casement;
west 5 bays x paired upper windows, lower window/door/window, 3
windows, window/door, overhead door, 2 windows; flat roof behind
raised parapet, chimney toward rear of west side.
FOOTPRINT MISMATCH FLAGGED (major): Overture/OSM rectangle is only
15.1x9.6m vs text 35.4x15.5m (116x51ft), match provisional/low.
Model is rooted in that footprint (front=NW short face, west=SW long
face, local theta=24deg) with evidence fenestration counts compressed
onto it; do not trust plan dimensions. Overture height 3.27m rejected
(one story); parapet 7.7m, chimney 9.3m by photo/13ft ceilings.
Rear (SE) and east (NE) elevations unseen: inferred plain brick,
segmental windows, labeled inference.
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
from manual_common import Builder, footprint, P
import footprints
FOOTPRINTS=[
 {'gersId':'b6f6eeda-9aff-4874-978e-bcfb60709ef3','version':2,
  'outline':[[-105.8470267,46.4061286],[-105.8469441,46.4060045],[-105.8468308,46.4060403],[-105.8469134,46.4061644],[-105.8470267,46.4061286]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import write_model

REF, GERS = "79001400", "b6f6eeda-9aff-4874-978e-bcfb60709ef3"
THETA = math.radians(24)          # local X = Bridge front, west->east
X0, X1, Y0, Y1 = -4.8, 4.8, -7.55, 7.55   # local rect (front +Y, west -X)
PARAPET, CHIM = 7.7, 9.3
FLOOR2 = 3.85                     # second-floor string course

def rotate(B):
    c, s = math.cos(THETA), math.sin(THETA)
    for bucket in B.g.materials.values():
        pos, nor = bucket["positions"], bucket["normals"]
        for i in range(0, len(pos), 3):
            x, z = pos[i], pos[i + 2]          # plan (x, -z)
            px, py = x, -z
            pos[i], pos[i + 2] = px * c - py * s, -(px * s + py * c)
            nx, nz = nor[i], nor[i + 2]
            px, py = nx, -nz
            nor[i], nor[i + 2] = px * c - py * s, -(px * s + py * c)

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    CTR = [0, 0]
    front = ([X0, Y1], [X1, Y1]); west = ([X0, Y1], [X0, Y0])
    east = ([X1, Y0], [X1, Y1]); rear = ([X1, Y0], [X0, Y0])
    faces = [front, west, east, rear]
    for a, b in faces:
        B.wall(a, b, PARAPET, "wall", 0.0, 0.0, ref=CTR)
        B.strip(a, b, 0.0, 0.5, "roof", 0.06, ref=CTR)            # plinth
        B.strip(a, b, 0.95, 1.12, "wall", 0.13, ref=CTR)          # sill string
        B.strip(a, b, FLOOR2 - 0.14, FLOOR2 + 0.06, "wall", 0.15, ref=CTR)
        B.strip(a, b, 3.45, 3.62, "wall", 0.12, ref=CTR)          # 3-course corbel
        for k in range(3):                                        # 5 corbelled courses
            B.strip(a, b, PARAPET - 0.95 + k * 0.22, PARAPET - 0.73 + k * 0.22,
                    "wall", 0.10 + k * 0.07, ref=CTR)
        B.strip(a, b, PARAPET - 0.28, PARAPET, "wall", 0.26, ref=CTR)  # parapet cap
    B.roof_slab([[X0, Y0], [X1, Y0], [X1, Y1], [X0, Y1]], PARAPET - 0.35, "roof")

    def seg(a, b, t, w, h0, h1):
        """Tall window in flattened segmental soldier-brick arch."""
        def outline(wid, hh0, hh1):
            o = [(-0.5, hh0), (0.5, hh0), (0.5, hh1 - wid * 0.16)]
            for i in range(1, 7):
                u = 0.5 - i / 6
                o.append((u, hh1 - wid * 0.16 * (2 * u) ** 2))
            o.append((-0.5, hh1 - wid * 0.16)); return o
        B.poly_on_face(a, b, t, w + 0.24, outline(w + 0.24, h0 - 0.04, h1 + 0.10),
                       "trim", 0.055, ref=CTR)
        B.poly_on_face(a, b, t, w, outline(w, h0, h1), "accent", 0.075, ref=CTR)
        B.rect(a, b, t, w, (h0 + h1) / 2 - 0.035, (h0 + h1) / 2 + 0.035,
               "trim", 0.09, ref=CTR)                              # 1/1 meeting rail
        B.rect(a, b, t, w + 0.2, h0 - 0.15, h0 - 0.03, "trim", 0.09, ref=CTR)

    # corner pilasters (all corners, two-story on west, front 1st floor)
    for a, b, ts, h1 in [(front[0], front[1], (0.035, 0.965), FLOOR2),
                         (west[0], west[1], (0.025, 0.975), PARAPET - 0.95),
                         (east[0], east[1], (0.025, 0.975), PARAPET - 0.95),
                         (rear[0], rear[1], (0.035, 0.965), PARAPET - 0.95)]:
        for t in ts:
            B.rect(a, b, t, 0.55, 0.0, h1, "wall", 0.16, ref=CTR)
    # west five bays: two-story pilasters between bays
    a, b = west
    for i in range(1, 5):
        B.rect(a, b, i / 5, 0.6, 0.0, PARAPET - 0.95, "wall", 0.18, ref=CTR)
    # front first-floor pilasters between openings
    a, b = front
    for t in (0.17, 0.36, 0.67):
        B.rect(a, b, t, 0.5, 0.0, FLOOR2, "wall", 0.15, ref=CTR)

    # ---- Bridge St front: 6 upper, casements+transoms, door near west
    a, b = front
    for t in (0.10, 0.24, 0.42, 0.56, 0.74, 0.88):
        seg(a, b, t, 0.78, 4.55, 6.75)
    for t in (0.10, 0.44, 0.58, 0.76, 0.90):     # casements with transom lights
        B.window(a, b, t, 0.95, 1.15, 3.05, mullions=1, transom=True, ref=CTR)
    B.door(a, b, 0.265, w=1.05, h0=0.5, h1=2.75, transom_h=0.55, ref=CTR)
    B.steps(a, b, 0.265, w=1.7, top=0.5, nsteps=3, ref=CTR)

    # ---- Eighth St west: 5 bays, paired upper windows each bay
    a, b = west
    for i in range(5):
        for dt in (-0.045, 0.045):
            seg(a, b, (i + 0.5) / 5 + dt, 0.72, 4.55, 6.75)
    # lower, bay by bay from front (photo): win/door/win, 3 win,
    # win/door, overhead door (1978, bay 4), 2 win
    seg(a, b, 0.04, 0.48, 1.15, 3.05); seg(a, b, 0.16, 0.48, 1.15, 3.05)
    B.door(a, b, 0.10, w=0.95, h0=0.25, h1=2.6, ref=CTR)
    for t in (0.255, 0.30, 0.345):
        seg(a, b, t, 0.44, 1.15, 3.05)
    seg(a, b, 0.44, 0.72, 1.15, 3.05)
    B.door(a, b, 0.545, w=0.95, h0=0.25, h1=2.6, ref=CTR)
    B.rect(a, b, 0.70, 2.3, 0.05, 2.9, "trim", 0.06, ref=CTR)   # overhead door
    for k in range(4):
        B.rect(a, b, 0.70, 2.3, 0.65 + k * 0.6, 0.72 + k * 0.6, "accent", 0.085, ref=CTR)
    seg(a, b, 0.865, 0.72, 1.15, 3.05); seg(a, b, 0.935, 0.72, 1.15, 3.05)

    # ---- east + rear (unseen, inferred plain segmental rhythm)
    a, b = east
    for i in range(5):
        seg(a, b, (i + 0.5) / 5, 0.8, 4.55, 6.75)
        seg(a, b, (i + 0.5) / 5, 0.8, 1.15, 3.05)
    a, b = rear
    for t in (0.2, 0.5, 0.8):
        seg(a, b, t, 0.8, 4.55, 6.75)
        seg(a, b, t, 0.8, 1.15, 3.05)

    # brick chimney adjacent to parapet on Eighth St (west) side, rearward
    B.box_at([X0 + 0.55, -3.6], [0.95, CHIM - 6.8, 0.95], (CHIM + 6.8) / 2, "wall")
    B.box_at([X0 + 0.55, -3.6], [1.15, 0.22, 1.15], CHIM - 0.11, "trim")
    rotate(B)
    return B

def main():
    B = build()
    write_model(REF, "Miles City Steam Laundry", GERS, B,
                [0.62, 0.42, 0.32, 1],    # red-brown brick (photo tone)
                [0.42, 0.40, 0.38, 1],    # flat roof / plinth
                [0.16, 0.20, 0.24, 1],    # dark glass / doors
                PARAPET, CHIM,
                "Manual model from nomination DESCRIPTION + Photos PDF p.1 "
                "(looking SE); parapet 7.7m, chimney 9.3m by photo (Overture "
                "3.27m rejected). FOOTPRINT MISMATCH (major): footprint "
                "15.1x9.6m vs text 51x116ft, provisional/low match; evidence "
                "fenestration compressed onto footprint. No generic "
                "generator, no photo textures.",
                texture="brick")

if __name__ == "__main__":
    main()

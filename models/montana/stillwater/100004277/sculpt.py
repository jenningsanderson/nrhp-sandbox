#!/usr/bin/env python3
"""MANUAL bespoke: Stillwater County Courthouse (100004277), Columbus,
1920-21, Warren Dedrick. Photos PDF absent (endpoint returns placeholder
PNG); nomination Text PDF embeds photos pp.50-60,65-70 (south p.65,
SW p.67, east p.69, north p.70) - viewed. Section 7: four-story
Neoclassical Revival, 66x88ft (quoted p.1458), iron-spot brick cream to
dark orange, cast-stone trim, tripartite base/shaft/capital: rusticated
brick base to 2nd (entry) floor with segmental-arch windows + keystones,
two-story shaft, stone beltcourse/cornice, brick parapet/attic concealing
flat roof. South: central projecting portico, broad raised steps with
knee walls/newels, brick flank walls with recessed panels, two Ionic
columns, entablature with STILLWATER frieze, stone attic temple with
tripartite windows + shields, pediment; 3 windows each side at each of
4 floors (2nd floor elongated, eared/keystoned architraves). East/west:
6 windows per floor. North: 3+3, central stair tower, brick chimney in
west inside corner. Sheriff's Annex (1980) + 1913 jail north are separate
resources, NOT modeled (not in footprint either).
FOOTPRINT: OSM polygon is a clean rotated rectangle 26.91m (88ft) wide x
18.1m deep + portico projection 1.94m (total 20.0m = 66ft) - dimensions
match text exactly, BUT the portico notch is offset ~2.2m east of centre
(u 11.7-19.7) vs the symmetric facade in text/photos; model centres the
portico (u 9.45-17.45) and flags the offset. Building axis rotated
-18.2deg (south facade ESE); nomination 'south' is local, not cardinal.
Heights by photo proportion/floor stack: cornice 10.7m, parapet 13.6m,
pediment 14.6m; Overture ML 6.22m rejected (half the 4-story height).
Local: u west->east along south facade, v south->north, origin SW corner.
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
 {'gersId':'fa0c2d6d-f0c9-4a25-b19a-8b9430468138','version':2,
  'outline':[[-109.2536889,45.6410768],[-109.2537795,45.6410986],[-109.2538524,45.6409437],[-109.2537098,45.6409109],[-109.2537178,45.640894],[-109.2536197,45.6408714],[-109.2536125,45.6408868],[-109.2535245,45.6408665],[-109.2534509,45.6410231],[-109.2534558,45.6410248],[-109.2536889,45.6410768]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100004277", "fa0c2d6d-f0c9-4a25-b19a-8b9430468138"
ORIGIN = (-15.62, -4.02); ANG = math.radians(-18.2)
EU = (math.cos(ANG), math.sin(ANG)); EV = (-math.sin(ANG), math.cos(ANG))
W, D = 26.91, 18.1
PARAPET, PEDIMENT = 13.6, 14.6
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    yaw = math.atan2(-EU[1], EU[0])
    def box(u0, u1, v0, v1, h0, h1, mat="wall"):
        c = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, v1-v0], yaw=yaw)
    faces = {"south": S(0, 0, W, 0), "east": S(W, 0, W, D),
             "north": S(W, D, 0, D), "west": S(0, D, 0, 0)}
    for name, seg in faces.items():
        B.wall(seg[0], seg[1], PARAPET, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.55, "trim", 0.07)            # stone base course
        B.strip(seg[0], seg[1], 3.02, 3.32, "trim", 0.13)         # beltcourse at 2nd-floor sills
        B.strip(seg[0], seg[1], 9.95, 10.25, "trim", 0.12)        # architrave band
        B.strip(seg[0], seg[1], 10.25, 10.72, "trim", 0.22)       # stone cornice
        B.strip(seg[0], seg[1], PARAPET-0.32, PARAPET, "trim", 0.10)  # parapet coping
        # rusticated base banding
        for h in (1.05, 1.75, 2.45):
            B.strip(seg[0], seg[1], h, h+0.09, "trim", 0.045)
    # flat roof behind parapet
    g.quad("roof", P(T(0, 0), 13.25), P(T(W, 0), 13.25), P(T(W, D), 13.25),
           P(T(0, D), 13.25), u=6, v=4, normal=[0, 1, 0])
    # window rows: (h0,h1,width,style) floors 1-4
    rows = [(1.0, 2.65, 1.05, "arch"), (4.0, 6.25, 1.1, "tall"),
            (7.25, 9.35, 1.1, "plain"), (11.25, 12.65, 1.05, "attic")]
    def win(seg, t, row):
        h0, h1, w, style = row
        if style == "arch":
            B.arch(seg[0], seg[1], t, w, h0, h1, keystone=True)
        elif style == "tall":   # elaborate stone architrave, eared lintel
            B.poly(seg[0], seg[1], t, w+0.55, [(-.5,h0-0.12),(.5,h0-0.12),(.5,h1+0.3),(-.5,h1+0.3)], "trim", 0.055)
            B.poly(seg[0], seg[1], t, w, [(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)], "accent", 0.085)
            B.rect(seg[0], seg[1], t, w+0.7, h1+0.3, h1+0.52, mat="trim", trim=False, mullions=0)
        else:
            B.rect(seg[0], seg[1], t, w, h0, h1, mullions=0)
    south_us = [2.4, 4.9, 7.3, 19.6, 22.0, 24.5]
    for u in south_us:
        for row in rows: win(faces["south"], u/W, row)
    for name in ("east", "west"):
        for v in (1.8, 4.6, 7.4, 10.2, 13.0, 15.8):
            t = v/D if name == "east" else 1 - v/D
            for row in rows: win(faces[name], t, row)
    for u in south_us:   # north simplified: plain trim all floors
        for row in rows:
            h0, h1, w, _ = row
            if row[3] == "arch":
                B.arch(faces["north"][0], faces["north"][1], 1-u/W, w, h0, h1)
            else:
                B.rect(faces["north"][0], faces["north"][1], 1-u/W, w, h0, h1, mullions=0)
    # --- south portico (centred; footprint notch offset flagged) ---
    PU0, PU1, PV = 9.45, 17.45, -1.94
    for u in (PU0+0.35, PU1-0.35):   # brick flank walls w/ recessed panels
        box(u-0.35, u+0.35, PV, 0.1, 0, 10.72, "wall")
        seg = S(u, PV, u, 0.1)
        # panel on outer face approximated with trim rect on flank segment
        B.rect(seg[0], seg[1], 0.5, 1.2, 4.2, 9.6, mat="trim", trim=False, mullions=0)
    for u in (11.15, 15.75):         # two Ionic columns
        c = T(u, PV+0.45); B.column(c[0], c[1], 3.32, 10.0, r=0.42, mat="trim")
    box(PU0, PU1, PV, 0.15, 10.0, 10.72, "trim")          # entablature / STILLWATER frieze
    box(PU0-0.15, PU1+0.15, PV-0.12, 0.2, 10.72, 10.95, "trim")  # portico cornice
    # stone attic temple + tripartite windows + shields + pediment
    box(PU0+0.2, PU1-0.2, PV+0.1, 0.1, 10.95, 13.35, "trim")
    front = S(PU0+0.2, PV+0.1, PU1-0.2, PV+0.1)
    for t in (0.38, 0.50, 0.62):
        B.poly(front[0], front[1], t, 0.72, [(-.5,11.3),(.5,11.3),(.5,12.7),(-.5,12.7)], "accent", 0.085)
    for t in (0.14, 0.86):
        B.disc(front[0], front[1], t, 1.05, 12.15, mat="wall", ring=True)  # shields
    # pediment triangle (front) + sloped cap back to parapet
    a, bb = T(PU0+0.2, PV+0.1), T(PU1-0.2, PV+0.1); apex = T(W/2, PV+0.1)
    g.triangle("trim", P(a, 13.35), P(bb, 13.35), P(apex, PEDIMENT))
    g.quad("trim", P(a, 13.35), P(apex, PEDIMENT), P(T(W/2, 0.6), PEDIMENT-0.55),
           P(T(PU0+0.2, 0.6), 13.1), u=2, v=1)
    g.quad("trim", P(apex, PEDIMENT), P(bb, 13.35), P(T(PU1-0.2, 0.6), 13.1),
           P(T(W/2, 0.6), PEDIMENT-0.55), u=2, v=1)
    # entry door + window above, recessed behind columns; broad steps
    B.door(faces["south"][0], faces["south"][1], 0.5, w=1.9, h0=3.32, h1=6.1, double=True, transom=True)
    B.rect(faces["south"][0], faces["south"][1], 0.5, 1.6, 7.3, 9.35, mullions=1)
    for i in range(9):   # raised entry steps south from portico floor 3.32
        v1 = PV - i*0.42; hh = 3.32*(9-i)/9
        box(10.1, 16.8, v1-0.44, v1, 0, hh, "trim")
    for u in (9.75, 17.15):  # knee walls + newels
        box(u-0.32, u+0.32, PV-3.6, PV+0.1, 0, 1.15, "wall")
        box(u-0.45, u+0.45, PV-3.85, PV-3.15, 0, 1.75, "trim")
    # ground-floor door under portico (photo p.67)
    B.door(faces["south"][0], faces["south"][1], 0.5, w=1.3, h0=0.1, h1=2.7, transom=False)
    # --- north stair tower + chimney ---
    box(11.2, 15.7, D-0.1, D+0.95, 0, PARAPET-0.15, "wall")
    nfront = S(15.7, D+0.95, 11.2, D+0.95)
    B.rect(nfront[0], nfront[1], 0.5, 1.9, 10.6, 12.9, mullions=1)   # top landing window
    B.rect(nfront[0], nfront[1], 0.5, 1.7, 7.2, 9.4, mullions=1)
    B.rect(nfront[0], nfront[1], 0.5, 1.7, 1.0, 5.6, mullions=1)     # paired lower, stone panel
    B.rect(nfront[0], nfront[1], 0.5, 1.7, 3.15, 3.65, mat="trim", trim=False, mullions=0)
    box(10.15, 11.2, D-0.1, D+0.8, 0, PARAPET+0.75, "wall")          # chimney shaft
    box(10.0, 11.35, D-0.25, D+0.95, PARAPET+0.6, PARAPET+0.85, "trim")
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Stillwater County Courthouse", GERS, B,
        [0.84, 0.64, 0.44, 1], [0.42, 0.40, 0.38, 1], [0.17, 0.19, 0.22, 1],
        PARAPET, PEDIMENT,
        "Manual bespoke from Section 7 + Text-PDF photos pp.65-70 viewed (Photos PDF absent/placeholder). "
        "Four-story Neoclassical iron-spot brick, cast-stone trim, rusticated base, centred south portico "
        "with two Ionic columns, STILLWATER entablature, stone attic temple, pediment, broad raised steps; "
        "3+3 south/north and 6-per-floor side windows. Parapet 13.6m/pediment 14.6m by photo proportion "
        "(Overture ML 6.22m rejected, flagged). Footprint 26.91x18.1m+portico matches 88x66ft but portico "
        "notch offset ~2.2m east in OSM polygon - model centred, flagged. Jail/annex not modeled. "
        "No generator, no photo textures.", texture="brick")

#!/usr/bin/env python3
"""MANUAL bespoke: Lorraine Apartments (00001520), Anaconda, 1915-16.
Read S7 + Photos pp.1,3,5,7 (captions 2,4,6,8).
Evidence: two-story pressed-brick apartment block, rectangular, five
bays wide (south facade, symmetrical) and seven bays long (east/west);
concrete foundation with daylight basement giving 3-story appearance;
south engaged entry, flat projecting cornice on scrolled brackets,
15-light wood door, landing between first and basement levels; paired
1-light casements with fixed transom in every bay, identical on
non-primary elevations; engaged balconies with wood doors in central
bays on each level of east and west elevations; flat parapet with
wood-molded cornice; wood molding separating main levels from daylight
basement; upper windows brick segmental relieving arch (double header
course) + wood head, arches connected by brick belt course; other
levels flat brick relieving arch; south recessed herringbone brick
panel connecting upper sills to lower arches; no chimneys visible in
text BUT photo p.3 shows a tall brick chimney at the NE rear -- photo
wins, modeled and flagged; c.1940-50 wood-frame gable addition on north
elevation connecting to flat-roofed parapet garage on northern lot
perimeter (garage pp.5,7, separate outbuilding, not modeled).
FOOTPRINT FLAG (MAJOR): Overture/OSM polygon is a merged L 50x53 m
(west arm 17.8x42 m + south-east arm) containing neighbours/garage.
Lorraine sculpted as the 5-bay south edge of the L (16.3 m, pts7->0)
x 21 m deep (7 bays), south+west walls on footprint edges, east+north
walls internal to the merged polygon. Overture height 4.53 m is
impossible for basement+2 floors+parapet; parapet 9.3 m by photo
proportion, flagged.
Plan x=east y=north, footprint centroid origin.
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
from manual_lib import footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'cf0642d3-33fc-4c93-9de4-891b887f9eb5','version':2,
  'outline':[[-112.9518687,46.1296777],[-112.9518737,46.1296617],[-112.9514877,46.1296047],[-112.9514267,46.1298007],[-112.9517937,46.1298547],[-112.9517347,46.1300467],[-112.9519597,46.1300807],[-112.9520747,46.1297087],[-112.9518687,46.1296777]]},
]
footprints.use(FOOTPRINTS)
from manual_common import Builder

REF, GERS = "00001520", "cf0642d3-33fc-4c93-9de4-891b887f9eb5"
PARAPET = 9.3

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    SW, SE = pts[7], pts[0]                      # 16.26 m south facade edge
    n_dir = [(pts[6][0] - SW[0]) / 42.07, (pts[6][1] - SW[1]) / 42.07]
    DEPTH = 21.0
    NW = [SW[0] + n_dir[0] * DEPTH, SW[1] + n_dir[1] * DEPTH]
    NE = [SE[0] + n_dir[0] * DEPTH, SE[1] + n_dir[1] * DEPTH]
    C = [(SW[0] + NE[0]) / 2, (SW[1] + NE[1]) / 2]
    south, east, north, west = (SW, SE), (SE, NE), (NE, NW), (NW, SW)
    for a, b in (south, east, north, west):
        B.wall(a, b, PARAPET, "wall", 0, 0, C)
        B.strip(a, b, 0, 0.45, "trim", 0.07, C)          # concrete foundation
        B.strip(a, b, 2.32, 2.52, "trim", 0.13, C)       # molding above basement
        B.strip(a, b, 7.42, 7.60, "wall", 0.10, C)       # belt course at arch spring
        B.strip(a, b, 8.42, 8.68, "trim", 0.18, C)       # wood-molded cornice
        B.strip(a, b, 8.68, 8.96, "trim", 0.32, C)
    B.roof_slab([SW, SE, NE, NW], 9.02, "roof")

    def paired(a, b, t, h0, h1, arch=False):
        """Paired 1-light casements + fixed transom (text)."""
        if arch:
            B.arch(a, b, t, 1.55, h0, h1, ref=C, mullion=True)
        else:
            B.window(a, b, t, 1.55, h0, h1, mullions=1, transom=True, ref=C)
            B.rect(a, b, t, 1.75, h1 + 0.02, h1 + 0.20, "wall", 0.06, C)  # flat relieving arch

    # south facade: 5 bays, symmetrical; central entry at basement landing
    for i in range(5):
        t = 0.10 + i * 0.20
        paired(south[0], south[1], t, 5.95, 7.78, arch=True)    # upper, segmental arch
        paired(south[0], south[1], t, 2.90, 4.80)               # first level
        # herringbone recessed panel between levels
        B.rect(south[0], south[1], t, 1.65, 4.98, 5.82, "wall", 0.09, C)
        B.disc(south[0], south[1], t, 0.42, 5.40, "roof", 0.12, seg=4, ref=C)
        if i != 2:
            paired(south[0], south[1], t, 0.85, 2.05)           # daylight basement
    B.door(south[0], south[1], 0.50, w=1.15, h0=0.30, h1=2.35, ref=C, transom_h=0.35)
    B.steps(south[0], south[1], 0.50, w=1.9, top=0.30, nsteps=2, ref=C)
    # entry canopy: flat projecting cornice on scrolled brackets
    n_s, L_s = B.outward(south[0], south[1], C)
    cx = south[0][0] + (south[1][0] - south[0][0]) * 0.5 + n_s[0] * 0.55
    cy = south[0][1] + (south[1][1] - south[0][1]) * 0.5 + n_s[1] * 0.55
    yaw_s = math.atan2(-(south[1][1] - south[0][1]) / L_s, (south[1][0] - south[0][0]) / L_s)
    g.box("trim", [cx, 2.78, -cy], [2.3, 0.16, 1.15], yaw=yaw_s)
    for dt in (-0.85, 0.85):
        bx = south[0][0] + (south[1][0] - south[0][0]) * (0.5 + dt / L_s) + n_s[0] * 0.30
        by = south[0][1] + (south[1][1] - south[0][1]) * (0.5 + dt / L_s) + n_s[1] * 0.30
        g.box("trim", [bx, 2.48, -by], [0.16, 0.48, 0.55], yaw=yaw_s)  # brackets

    # east + west: 7 bays; central engaged balconies each main level
    for a, b in (east, west):
        n_f, L_f = B.outward(a, b, C)
        yaw_f = math.atan2(-(b[1] - a[1]) / L_f, (b[0] - a[0]) / L_f)
        for i in range(7):
            t = (i + 0.5) / 7
            if i == 3:
                for h0 in (2.62, 5.72):   # balcony doors, first + upper
                    B.door(a, b, t, w=1.25, h0=h0, h1=h0 + 2.15, ref=C)
                    bx = a[0] + (b[0] - a[0]) * t + n_f[0] * 0.34
                    by = a[1] + (b[1] - a[1]) * t + n_f[1] * 0.34
                    g.box("trim", [bx, h0 - 0.06, -by], [2.0, 0.14, 0.72], yaw=yaw_f)  # slab
                    g.box("accent", [bx + n_f[0] * 0.34, h0 + 0.85, -(by + n_f[1] * 0.34)],
                          [2.0, 0.08, 0.07], yaw=yaw_f)                                 # rail
                    for dt in (-0.9, -0.45, 0.0, 0.45, 0.9):
                        px = a[0] + (b[0] - a[0]) * (t + dt / L_f) + n_f[0] * 0.68
                        py = a[1] + (b[1] - a[1]) * (t + dt / L_f) + n_f[1] * 0.68
                        g.box("accent", [px, h0 + 0.42, -py], [0.06, 0.85, 0.06], yaw=yaw_f)
                B.rect(a, b, t, 1.9, 4.98, 5.60, "wall", 0.09, C)  # panel between balconies
            else:
                paired(a, b, t, 5.95, 7.78, arch=True)
                paired(a, b, t, 2.90, 4.80)
            paired(a, b, t, 0.85, 2.05)
    # north elevation: 5 bays + c.1940-50 gable connector addition centre
    for i in range(5):
        t = 0.10 + i * 0.20
        paired(north[0], north[1], t, 5.95, 7.78, arch=True)
        if i != 2:
            paired(north[0], north[1], t, 2.90, 4.80)
            paired(north[0], north[1], t, 0.85, 2.05)
    n_n, L_n = B.outward(north[0], north[1], C)
    mid_n = [(north[0][0] + north[1][0]) / 2, (north[0][1] + north[1][1]) / 2]
    # connector box projecting north 3.2 m, wood-frame (trim colour), gable roof
    d_n = [(north[1][0] - north[0][0]) / L_n, (north[1][1] - north[0][1]) / L_n]
    def NP(u, v):  # u along north face from centre, v outward
        return [mid_n[0] + d_n[0] * u + n_n[0] * v, mid_n[1] + d_n[1] * u + n_n[1] * v]
    conn = [NP(-2.1, 0), NP(2.1, 0), NP(2.1, 3.2), NP(-2.1, 3.2)]
    CC = NP(0, 1.6)
    for i in range(4):
        if i == 0:
            continue  # shared with north wall
        B.wall(conn[i], conn[(i + 1) % 4], 3.3, "trim", 0, 0, CC)
    g.quad("roof", P(conn[3], 3.3), P(conn[2], 3.3), P(NP(0, 3.2), 4.35), P(NP(0, 0), 4.35), u=2, v=1)
    g.quad("roof", P(conn[1], 3.3), P(conn[0], 3.3), P(NP(0, 0), 4.35), P(NP(0, 3.2), 4.35), u=2, v=1)
    g.triangle("trim", P(conn[3], 3.3), P(conn[2], 3.3), P(NP(0, 3.2), 4.35))
    B.door(conn[2], conn[3], 0.5, w=1.0, h0=0.12, h1=2.4, ref=CC)
    # tall brick chimney NE rear (photo p.3, contra text)
    ch = [NE[0] - n_dir[0] * 1.6 - 0.9, NE[1] - n_dir[1] * 1.6 + 0.2]
    g.box("wall", [ch[0], 10.35, -ch[1]], [1.05, 3.3, 1.05])
    g.box("trim", [ch[0], 11.95, -ch[1]], [1.3, 0.24, 1.3])
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Lorraine Apartments", GERS, B,
                [0.52, 0.30, 0.24, 1], [0.36, 0.34, 0.32, 1], [0.18, 0.22, 0.26, 1],
                8.96, PARAPET,
                "Manual bespoke from S7+Photos pp.1,3,5,7 viewed. Pressed brick 5x7 bays, "
                "daylight basement, paired casements+transoms, segmental arches+belt course, "
                "herringbone panels south, bracketed entry canopy, engaged balconies E/W centre, "
                "wood-molded cornice, north gable connector, NE chimney (photo, contra text). "
                "Merged L footprint: sculpted 16.3x21m at SW corner; height 9.3m by photo "
                "(Overture 4.53m rejected). No generator, no photo textures.", texture="brick")

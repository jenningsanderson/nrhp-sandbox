#!/usr/bin/env python3
"""MANUAL bespoke model: Bader--Jaquette and Westwang Houses and Rental
Property (94000871), Kalispell -- main Bader/Jaquette House, 46 5th Ave W.
Read Section 7 (.cache-nrhp-text/94000871.txt) + viewed Photos PDF all
24pp contact sheet, zoomed pp.3 (46 5th, east front),5 (south),7 (NE);
also pp.1 (NW),11/19 (521 1st rental),13/21/23 (36 5th Westwang).
Cache-first, no NPS fetch. No generic generator, no photo textures.
Evidence (text, Bader/Jaquette): two-story Queen Anne, hipped roof with
lower cross gable, pent roof enclosing front gable, recessed second-floor
porch with slightly curved arches, full front porch, two-story cutaway
bay windows on front gable, stained/leaded glass, pediment at entry,
two-story bay window on south, varied siding (wood shingles second floor,
clapboard first), front door sidelights+transom, recessed porch southwest,
lower rear wing, coursed native-rock (blue-gray argillite) foundation,
south porch of rear wing enclosed 1903-10, fluted square front-porch
columns, fiberglass shingle roof (1992).
Evidence (photos): east front full porch with railing + lattice skirt,
entry pediment over south-half door, recessed upper porch south half
behind curved arches, cutaway bay north half both floors with horizontal
stained window between tall windows, front gable with semicircular attic
window + pent roof, hip roof behind; south elevation two-story cutaway
bay under cross gable, rear wing lower gable roof + enclosed SW porch
door, brick chimney; NE view porch wraps north side, tall chimney.
FOOTPRINT: Overture/OSM polygon 16.3x10.4m local (u=ENE depth at 15.6deg,
v=NNW width; east front u=+8.15) is ONE house -- the 46 5th main house.
Listing has 3 contributing houses (46 + 36 5th Ave W + 521 1st St W);
Westwang/rental are separate footprints not in this GERS polygon and are
NOT modeled (flagged for coordinator). ML height 6.2m = main eave;
ridge 8.7m/gable peak 9.0m photo proportion.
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
 {'gersId':'5f41470a-4cdd-4302-aebb-f88cb859294e','version':2,
  'outline':[[-114.3211065,48.1967248],[-114.3213178,48.1966852],[-114.3212796,48.1965944],[-114.3210683,48.196634],[-114.3211065,48.1967248]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "94000871", "5f41470a-4cdd-4302-aebb-f88cb859294e"
ANG = math.radians(15.6); U = (math.cos(ANG), math.sin(ANG)); V = (-math.sin(ANG), math.cos(ANG))
EAVE, RIDGE = 6.2, 8.7
POLY = [[-8.15, -5.21], [8.15, -5.21], [8.15, 5.21], [-8.15, 5.21]]

def rotate(B):
    for bucket in B.g.materials.values():
        for key in ("positions", "normals"):
            a = bucket[key]
            for i in range(0, len(a), 3):
                u, h, v = a[i], a[i+1], -a[i+2]
                a[i] = u*U[0] + v*V[0]; a[i+2] = -(u*U[1] + v*V[1]); a[i+1] = h

def win(B, a, b, t, w=0.95, h0=1.15, h1=2.75):
    B.rect(a, b, t, w, h0, h1, mat="accent", mullions=0)

def build():
    _pts, _b = footprint(GERS)
    B = Builder(POLY); g = B.g
    # argillite foundation
    B.box("roof", -8.0, 6.6, -4.85, 4.85, 0.0, 0.62)
    # ---- main block + hip roof ----
    B.box("wall", -2.2, 6.3, -4.7, 4.7, 0.62, EAVE)
    B.hip(-2.2, 6.3, -4.7, 4.7, EAVE, RIDGE, 3.6, mat="roof", over=0.42)
    # floor band: clapboard below / shingles above (material change line)
    for a, b in [([-2.2, -4.7], [6.3, -4.7]), ([6.3, 4.7], [-2.2, 4.7]),
                 ([6.3, -4.7], [6.3, 4.7])]:
        B.strip(a, b, 3.42, 3.62, "trim", 0.09)
    # ---- front (east) gable wing, north half, + pent roof ----
    B.box("wall", 2.6, 6.55, 0.1, 4.85, 0.62, 6.45)
    B.gable(2.6, 6.55, 0.1, 4.85, 6.45, 9.0, axis="x", mat="roof", over=0.45)
    B.roof_quad("roof", ([7.02, 0.0], 6.62), ([7.02, 4.95], 6.62),
                ([6.45, 4.95], 7.05), ([6.45, 0.0], 7.05))      # pent roof at gable base
    # semicircular attic window in front gable
    front_gable = ([6.55, 0.1], [6.55, 4.85])
    B.arch(front_gable[0], front_gable[1], 0.5, 1.05, 7.35, 8.05, mat="accent")
    # ---- two-story cutaway bay, front north half ----
    B.box("wall", 6.3, 7.05, 0.85, 4.15, 0.62, 6.35)
    # angled cutaway sides
    for (y0, y1) in [(0.35, 0.85), (4.15, 4.65)]:
        B.wall([6.3, y0], [7.05, y1], 6.35, "wall", 0.62)
    bay_front = ([7.05, 0.85], [7.05, 4.15])
    win(B, bay_front[0], bay_front[1], 0.22, w=0.85, h0=4.05, h1=6.0)   # upper tall
    win(B, bay_front[0], bay_front[1], 0.78, w=0.85, h0=4.05, h1=6.0)
    win(B, bay_front[0], bay_front[1], 0.5, w=1.0, h0=5.25, h1=5.8)   # horizontal stained
    win(B, bay_front[0], bay_front[1], 0.5, w=1.7, h0=1.05, h1=2.95)    # ground bay window
    win(B, [6.3, 0.35], [7.05, 0.85], 0.5, w=0.55, h0=4.05, h1=6.0)    # cutaway side lights
    win(B, [7.05, 4.15], [6.3, 4.65], 0.5, w=0.55, h0=4.05, h1=6.0)
    # ---- recessed second-floor porch, front south half ----
    B.box("accent", 6.05, 6.42, -4.55, -0.15, 3.62, 6.15)       # recessed shadow wall
    rec = ([6.42, -4.55], [6.42, -0.15])
    win(B, rec[0], rec[1], 0.28, w=0.9, h0=4.0, h1=5.85)
    win(B, rec[0], rec[1], 0.72, w=0.9, h0=4.0, h1=5.85)
    for t in (0.08, 0.5, 0.92):                                 # curved-arch posts
        B.column(6.62, -4.55 + t*4.4, 3.62, 6.15, r=0.11, mat="trim", square=True)
    for t in (0.29, 0.71):                                      # arch heads
        B.arch(rec[0], rec[1], t, 1.65, 5.55, 6.28, mat="trim")
    # ---- full front porch: deck, fluted square columns, railing, pediment ----
    B.box("trim", 6.3, 8.12, -4.95, 4.95, 0.55, 0.82)
    B.box("roof", 7.92, 8.12, -4.95, 4.95, 0.0, 0.55)         # lattice skirt
    B.roof_quad("roof", ([8.28, -5.12], 3.42), ([8.28, 5.12], 3.42),
                ([6.15, 5.12], 3.78), ([6.15, -5.12], 3.78))
    B.strip([8.28, -5.12], [8.28, 5.12], 3.12, 3.42, "trim", 0.02)  # entablature
    for y in (-4.72, -1.55, 1.65, 4.72):
        B.column(7.92, y, 0.82, 3.14, r=0.16, mat="trim", square=True)
        B.box("trim", 7.72, 8.12, y-0.24, y+0.24, 2.88, 3.14)   # capital
    # railing between columns (north portion; entry bay open south)
    B.box("trim", 7.86, 7.98, -1.35, 4.55, 1.62, 1.74)
    for i in range(26):
        y = -1.25 + i*0.225
        B.box("trim", 7.89, 7.95, y, y+0.05, 0.82, 1.62)
    # entry pediment over south-half door
    B.poly([8.30, -4.35], [8.30, -0.75], 0.5, 3.6,
           [(-.5, 3.42), (.5, 3.42), (0, 4.28)], "trim", 0.05)
    B.roof_quad("roof", ([8.42, -4.45], 3.48), ([8.42, -2.55], 4.34),
                ([6.4, -2.55], 4.34), ([6.4, -4.45], 3.48))
    B.roof_quad("roof", ([8.42, -0.65], 3.48), ([8.42, -2.55], 4.34),
                ([6.4, -2.55], 4.34), ([6.4, -0.65], 3.48))
    # front door with sidelights + transom, steps
    front = ([6.3, -4.7], [6.3, 4.7])
    B.door(front[0], front[1], 0.245, w=1.05, h0=0.82, h1=2.95, transom=True)
    for s in (-1, 1):
        B.poly(front[0], front[1], 0.245 + s*0.85/9.4, 0.34,
               [(-.5, 1.15), (.5, 1.15), (.5, 2.95), (-.5, 2.95)], "accent", 0.09)
    B.steps(front[0], front[1], 0.245, w=1.9, top=0.82, n=4)
    # ---- south two-story bay + cross gable ----
    B.box("wall", 0.1, 3.6, -5.18, -4.55, 0.62, 6.3)
    B.wall([0.1, -4.55], [0.55, -5.18], 6.3, "wall", 0.62)
    B.wall([3.15, -5.18], [3.6, -4.55], 6.3, "wall", 0.62)
    B.gable(0.1, 3.6, -5.3, -1.2, 6.3, 8.35, axis="y", mat="roof", over=0.4)
    south_bay = ([0.55, -5.18], [3.15, -5.18])
    win(B, south_bay[0], south_bay[1], 0.5, w=1.45, h0=1.05, h1=2.95)
    win(B, south_bay[0], south_bay[1], 0.22, w=0.62, h0=4.1, h1=5.95)
    win(B, south_bay[0], south_bay[1], 0.78, w=0.62, h0=4.1, h1=5.95)
    win(B, south_bay[0], south_bay[1], 0.5, w=0.85, h0=5.3, h1=5.8)     # horizontal stained
    B.poly(south_bay[0], south_bay[1], 0.5, 0.55, [(-.5, 6.7), (.5, 6.7), (.5, 7.4), (-.5, 7.4)], "accent", 0.42)    # gable attic
    south = ([-2.2, -4.7], [6.3, -4.7])
    win(B, south[0], south[1], 0.16, w=0.95, h0=1.15, h1=2.75)
    win(B, south[0], south[1], 0.88, w=1.25, h0=1.35, h1=2.35)          # paired small (photo)
    win(B, south[0], south[1], 0.88, w=0.95, h0=4.15, h1=5.9)
    # ---- north elevation windows (NE photo) ----
    north = ([6.3, 4.7], [-2.2, 4.7])
    for t, h0, h1 in [(0.22, 1.15, 2.85), (0.55, 1.15, 2.85), (0.30, 4.15, 5.9), (0.68, 4.15, 5.9)]:
        win(B, north[0], north[1], t, w=0.95, h0=h0, h1=h1)
    # ---- lower rear (west) wing + enclosed SW porch ----
    B.box("wall", -8.05, -2.2, -3.6, 3.1, 0.62, 4.85)
    B.gable(-8.05, -2.2, -3.6, 3.1, 4.85, 7.05, axis="x", mat="roof", over=0.4)
    B.box("wall", -7.9, -5.4, -4.85, -3.6, 0.62, 3.15)          # enclosed SW porch
    B.roof_quad("roof", ([-8.05, -5.0], 3.22), ([-5.25, -5.0], 3.22),
                ([-5.25, -3.45], 3.62), ([-8.05, -3.45], 3.62))
    B.door([-7.9, -4.85], [-5.4, -4.85], 0.5, w=0.95, h0=0.62, h1=2.75, transom=False)
    win(B, [-8.05, -3.6], [-2.2, -3.6], 0.78, w=0.9, h0=1.2, h1=2.7)
    win(B, [-8.05, 3.1], [-8.05, -3.6], 0.5, w=0.85, h0=5.15, h1=6.25)  # west gable
    win(B, [-8.05, 3.1], [-8.05, -3.6], 0.32, w=0.9, h0=1.2, h1=2.7)
    win(B, [-8.05, 3.1], [-8.05, -3.6], 0.68, w=0.9, h0=1.2, h1=2.7)
    win(B, [-2.2, 3.1], [-8.05, 3.1], 0.45, w=0.9, h0=1.2, h1=2.7)
    # brick chimney (south photo / NE photo)
    B.chimney(-0.9, 0.4, 7.4, 9.3, w=0.72, mat="accent")
    rotate(B)
    return B

def main():
    B = build()
    write_model(REF, "Bader--Jaquette and Westwang Houses and Rental Property", GERS, B,
                wall=[0.87, 0.84, 0.77, 1], roof=[0.34, 0.33, 0.32, 1],
                accent=[0.22, 0.26, 0.25, 1], eave=EAVE, total=9.0,
                note="Manual model of main Bader/Jaquette House (46 5th Ave W) from "
                     "Section 7 + Photos pp.3,5,7; Queen Anne hip+cross-gable, front "
                     "gable pent roof, recessed upper porch, cutaway bays front+south, "
                     "full front porch fluted square columns + entry pediment, lower "
                     "rear wing, argillite foundation. Listing's other two houses "
                     "(36 5th, 521 1st) are separate footprints, not in this GERS polygon. "
                     "Eave 6.2m ML, ridge 8.7/gable 9.0m photo proportion.",
                texture="clapboard")

if __name__ == "__main__":
    main()

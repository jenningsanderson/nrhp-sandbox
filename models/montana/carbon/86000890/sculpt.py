#!/usr/bin/env python3
"""MANUAL bespoke: Rock Creek State Bank (86000890), Joliet, 1906-07.
Read nomination text + Photos pp.1,3 viewed full (caption p.2,4).
Evidence: "canted wall entrance onto Main Street"; "high rock faced
sandstone ashlar foundation"; "semi-eliptical arched windows with sandstone
keystones and sills"; "stone water molding... at the window levels"; "window
sills also form a continuous band"; "metal cornice is detailed with dentils";
"brick parapet capped with a soldier course"; "roof is flat and brick
chimneys extend from the rear and towards the front"; "embossed panel with
BANK" over entrance; rear "segmental arch door and window" + "small wood
frame lean to which encloses the stairs to the basement".
Photo p.1 (historic): 3 arched windows on short facade, 6 on long facade,
canted corner double door under semi-elliptical transom, entry steps, raised
stone basement. Photo p.3: same, windows boarded, Rebekah Lodge sign.
FOOTPRINT FLAG (MAJOR): Overture polygon is a 28.9x23.6m rectangle (whole
block incl. neighbours, no cant) vs bank ~17x10.5m by window spacing in
photos (lot 60ft in nomination map). Model is the bank only, long axis
aligned to footprint long axis (NE-SW), canted corner at NE end; exact
position/orientation within block inferred. Height ~6.7m by photo
proportion (Overture 5.0m area-default low for tall banking hall+basement).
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
 {'gersId':'0c4ae664-4ccf-4a6b-9c3b-c38a4ab064b0','version':1,
  'outline':[[-108.9710119,45.4844904],[-108.9711278,45.4844463],[-108.9709828,45.4842587],[-108.9706568,45.4843828],[-108.9708018,45.4845704],[-108.9710119,45.4844904]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86000890", "0c4ae664-4ccf-4a6b-9c3b-c38a4ab064b0"
# local frame: u along footprint long axis (NE), v NW
EU = (0.881, 0.473); EV = (-0.473, 0.881)
def T(u, v): return [u * EU[0] + v * EV[0], u * EU[1] + v * EV[1]]
U0, U1, V0, V1, CANT = -8.5, 8.5, -5.25, 5.25, 2.3
BASE, EAVE, TOP = 1.15, 5.7, 6.35   # stone basement top, cornice, parapet top

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g

    def qf(a, bb, t, w, h0, h1, mat, off=0.08):
        """Single quad on a face (2 tris) for repeated small geometry."""
        n, L = B.outward(a, bb); d = [(bb[0]-a[0])/L, (bb[1]-a[1])/L]
        cx = a[0]+(bb[0]-a[0])*t+n[0]*off; cy = a[1]+(bb[1]-a[1])*t+n[1]*off
        c1 = [cx-d[0]*w/2, cy-d[1]*w/2]; c2 = [cx+d[0]*w/2, cy+d[1]*w/2]
        g.quad(mat, P(c1,h0), P(c2,h0), P(c2,h1), P(c1,h1), normal=[n[0],0,-n[1]])
    # plan polygon with canted NE corner (u=U1, v=V1 cut)
    plan = [T(U0, V0), T(U1, V0), T(U1, V1 - CANT), T(U1 - CANT, V1), T(U0, V1)]
    names = ["south", "east", "cant", "north", "west"]
    faces = {}
    for i, name in enumerate(names):
        a, bb = plan[i], plan[(i + 1) % 5]; faces[name] = (a, bb)
        B.wall(a, bb, TOP, "wall", 0, 0)
        B.strip(a, bb, 0, BASE, "trim", 0.10)                # rock-faced stone base
        B.strip(a, bb, BASE, BASE + 0.18, "trim", 0.16)      # smooth ashlar row
        B.strip(a, bb, 1.78, 1.96, "trim", 0.12)             # continuous sill band
        B.strip(a, bb, 4.78, 4.94, "trim", 0.10)             # water molding
        B.strip(a, bb, EAVE, EAVE + 0.34, "trim", 0.30)      # metal cornice
        B.strip(a, bb, TOP - 0.16, TOP, "trim", 0.08)        # soldier-course cap
        # dentils under cornice
        L = math.hypot(bb[0] - a[0], bb[1] - a[1]); n = max(2, int(L / 0.55))
        for k in range(n):
            qf(a, bb, (k + 0.5) / n, 0.20, EAVE-0.26, EAVE, "trim", 0.26)
    # flat roof behind parapet
    cx = sum(p[0] for p in plan) / 5; cy = sum(p[1] for p in plan) / 5
    for i in range(5):
        g.triangle("roof", P([cx, cy], 6.05), P(plan[i], 6.05),
                   P(plan[(i + 1) % 5], 6.05), normal=[0, 1, 0])
    # arched windows: 6 north (long), 3 east (short), keystones (photo p.1)
    a, bb = faces["north"]
    for i in range(6):
        B.arch(a, bb, (i + 0.5) / 6, 1.25, 1.96, 4.72, keystone=True)
    a, bb = faces["east"]
    for i in range(3):
        B.arch(a, bb, (i + 0.5) / 3, 1.25, 1.96, 4.72, keystone=True)
    # south (rear long side, inferred from rear description): 4 arched + door
    a, bb = faces["south"]
    for i, t in enumerate((0.14, 0.32, 0.68, 0.86)):
        B.arch(a, bb, t, 1.15, 1.96, 4.55, keystone=True)
    B.door(a, bb, 0.5, w=1.15, h0=BASE, h1=3.6, transom=True)   # segmental rear door
    # west end: 2 arched windows (inferred)
    a, bb = faces["west"]
    for t in (0.3, 0.7):
        B.arch(a, bb, t, 1.15, 1.96, 4.55, keystone=True)
    # canted entrance: double door, semi-elliptical transom arch, BANK panel
    a, bb = faces["cant"]
    B.arch(a, bb, 0.5, 1.95, 3.55, 5.05)                     # arched transom
    qf(a, bb, 0.5, 1.9, BASE, 3.62, "trim", 0.06)
    qf(a, bb, 0.5, 1.7, BASE, 3.55, "accent", 0.09)
    qf(a, bb, 0.5, 0.08, BASE, 3.55, "trim", 0.11)
    qf(a, bb, 0.5, 1.5, 5.18, 5.52, "trim", 0.12)  # BANK panel
    for k in range(4):
        qf(a, bb, 0.5 + (k - 1.5) * 0.09, 0.20, 5.26, 5.44, "accent", 0.16)
    B.steps(a, bb, 0.5, w=2.6, top=BASE, n=4)
    # basement windows in stone base, north + east
    for name, ts in (("north", (0.18, 0.5, 0.82)), ("east", (0.3, 0.7))):
        a, bb = faces[name]
        for t in ts:
            B.rect(a, bb, t, 0.85, 0.32, 0.92, mullions=1)
    # brick chimneys front + rear (text)
    for u, v in ((5.5, 2.5), (-6.0, -2.0)):
        c = T(u, v); yaw = math.atan2(-EU[1], EU[0])
        g.box("wall", [c[0], 6.6, -c[1]], [0.85, 1.5, 0.85], yaw=yaw)
        g.box("trim", [c[0], 7.3, -c[1]], [1.0, 0.14, 1.0], yaw=yaw)
    # rear lean-to enclosing basement stairs (text): wood shed on south wall
    c = T(-3.4, V0 - 0.85); yaw = math.atan2(-EU[1], EU[0])
    g.box("trim", [c[0], 1.05, -c[1]], [3.2, 2.1, 1.7], yaw=yaw)
    a, bb = T(-5.0, V0 - 1.75), T(-1.8, V0 - 1.75)
    B.rect(a, bb, 0.5, 0.95, 0.1, 1.85, mat="accent", trim=True, mullions=0)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Rock Creek State Bank", GERS, B,
        [0.56, 0.34, 0.26, 1], [0.36, 0.34, 0.32, 1], [0.17, 0.21, 0.25, 1],
        TOP, 7.37,
        "Manual bespoke from nomination text + Photos pp.1,3. One-story brick "
        "bank ~17x10.5m: canted NE corner entrance with semi-elliptical "
        "transom + BANK panel + steps, 6 arched windows long facade / 3 short, "
        "sandstone keystones, sill band + water molding, dentilled metal "
        "cornice, brick parapet soldier cap, stone basement, 2 chimneys, rear "
        "lean-to. Parapet 6.35m by photo proportion. FOOTPRINT MAJOR MISMATCH: "
        "Overture 28.9x23.6m rectangle is whole block; model is bank only "
        "aligned to its long axis. No generator, no photo textures.",
        texture="brick")

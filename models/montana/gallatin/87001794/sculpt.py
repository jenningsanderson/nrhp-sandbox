#!/usr/bin/env python3
"""MANUAL bespoke: Gallatin County Courthouse (87001794), Bozeman, 1935.
Read nomination text + Photos PDF p.1 (caption p.2: 301 W. Main, looking NE,
April 1987) -- front faces south to Main St.
Evidence: three-story Art Deco civic building, square plan, symmetrical
three-part facade, central front entrance with vertical windows patterned
after entrance on main level, bronze panel spandrels at floor lines in the
window friezes, vertical aluminum retrofit 4-paned windows in original
openings, limestone veneer with granite base on concrete foundation, Art
Deco stone light bases flanking entrance steps, flat built-up roof, ramp
cut into granite steps 1976. Photo p.1: raised central block (5 tall bays,
inscription panel + dentil cornice at top), lower 1-bay side wings, two
flagpoles on central roof.
Heights by photo proportion (3 tall civic floors + parapet, front ~29 m
wide): wing parapet 11.6 m, central block 14.4 m. Overture ML 8.33 m
rejected as too low for three stories + raised centre (flagged).
FOOTPRINT FLAG: OSM polygon 28.8 m (E-W) x 42.2 m (N-S) with north-side
protrusions (central rear bay x -6.6..4.7, west wing x -17.5..-13.6) --
much deeper than the text's 'square plan' / photo front; model roots massing
in the polygon (front south y=-21.8, rear masses lower) and flags depth.
Plan x=east, y=north."""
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
 {'gersId':'861079b4-dad1-47a5-bb89-25c832a54cf0','version':2,
  'outline':[[-111.0419847,45.6794728],[-111.041614,45.6794761],[-111.0416208,45.6798541],[-111.0417466,45.679853],[-111.0417469,45.6798722],[-111.0418921,45.6798709],[-111.0418919,45.6798582],[-111.0419828,45.6798574],[-111.0419821,45.6798155],[-111.0420326,45.6798151],[-111.0420315,45.6797521],[-111.0419895,45.6797435],[-111.0419847,45.6794728]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87001794", "861079b4-dad1-47a5-bb89-25c832a54cf0"
WING, CENTRE = 11.6, 14.4

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def block(x0, x1, y0, y1, h):
        faces = [([x0, y0], [x1, y0]), ([x1, y0], [x1, y1]),
                 ([x1, y1], [x0, y1]), ([x0, y1], [x0, y0])]
        for a, bb in faces:
            B.wall(a, bb, h, "wall", 0, 0)
            B.strip(a, bb, 0, 1.15, "accent", 0.07)        # granite base
            B.strip(a, bb, h-0.55, h-0.3, "trim", 0.10)    # cornice band
            B.strip(a, bb, h-0.22, h, "trim", 0.15)        # parapet cap
        g.quad("roof", P([x0, y0], h-0.5), P([x1, y0], h-0.5),
               P([x1, y1], h-0.5), P([x0, y1], h-0.5), u=6, v=6, normal=[0, 1, 0])
        return faces  # S,E,N,W
    # rear/main mass (lower), front wings, raised central block, rear bay, west wing
    main = block(-13.8, 15.0, -21.8, 20.4, WING)
    centre = block(-8.2, 8.2, -22.15, -8.0, CENTRE)
    rear_bay = block(-6.6, 4.7, 20.4, 22.35, 10.4)
    west_wing = block(-17.5, -13.8, 9.1, 16.0, 10.4)
    cf = centre[0]  # south front of central block
    def atc(x): return (x + 8.2) / 16.4
    # inscription panel + dentil row under central cornice (photo p.1)
    B.rect(cf[0], cf[1], 0.5, 13.5, 12.95, 13.75, mat="trim", trim=False, mullions=0)
    B.rect(cf[0], cf[1], 0.5, 11.0, 13.15, 13.55, mat="accent", trim=False, mullions=0)  # inscription lettering band
    for i in range(36):
        B.rect(cf[0], cf[1], (i+0.5)/36, 0.24, 13.82, 14.12, mat="wall", trim=False, mullions=0)
    # 5 tall central bays: vertical windows 3 floors + bronze spandrels
    for x in (-6.4, -3.2, 0.0, 3.2, 6.4):
        for h0, h1 in ((1.5, 4.3), (5.0, 7.9), (8.6, 12.55)):
            if x == 0.0 and h0 < 2: continue  # entrance bay
            B.rect(cf[0], cf[1], atc(x), 1.75, h0, h1, mullions=0)
        for h in (4.35, 7.95):  # bronze spandrel panels at floor lines
            B.rect(cf[0], cf[1], atc(x), 1.75, h, h+0.6, mat="accent", trim=False, mullions=0)
    for x in (-7.9, -4.8, -1.6, 1.6, 4.8, 7.9):  # limestone piers between bays
        B.rect(cf[0], cf[1], atc(x), 0.65, 1.15, 12.9, mat="wall", trim=False, mullions=0)
    # central entrance, granite steps + ramp, stone light bases
    B.door(cf[0], cf[1], 0.5, w=2.1, h0=1.35, h1=4.3, double=True, transom=True)
    B.steps(cf[0], cf[1], 0.5, w=4.6, top=1.35, n=6)
    for i in range(5):  # 1976 ramp descending eastward along front
        g.box("trim", [3.4+i*0.85, 0.62-i*0.11, 23.6], [0.9, 1.24-i*0.22, 1.5])
    for x in (-3.4, 3.4):  # Art Deco stone light bases + globes
        g.box("trim", [x, 1.15, 23.9], [0.85, 2.3, 0.85])
        g.box("trim", [x, 2.45, 23.9], [0.6, 0.35, 0.6])
        g.cylinder("accent", [x, 2.62, 23.9], 0.30, 0.55, segments=10, radius_top=0.10)
    # front side wings (1 tall bay each visible, photo) on main south face
    mf = main[0]
    def atm(x): return (x + 13.8) / 28.8
    for x in (-11.2, 11.8):
        for h0, h1 in ((1.5, 4.3), (5.0, 7.9), (8.6, 10.9)):
            B.rect(mf[0], mf[1], atm(x), 1.8, h0, h1, mullions=0)
        for h in (4.35, 7.95):
            B.rect(mf[0], mf[1], atm(x), 1.8, h, h+0.6, mat="accent", trim=False, mullions=0)
    # side elevations: regular 3-floor bays with spandrels
    for face, yrange in ((main[1], (-21.8, 20.4)), (main[3], (20.4, -21.8))):
        for i in range(9):
            t = (i+0.5)/9
            if face is main[3] and 0.68 < t < 0.82: continue  # west wing junction
            for h0, h1 in ((1.5, 4.3), (5.0, 7.9), (8.6, 10.9)):
                B.rect(face[0], face[1], t, 1.7, h0, h1, mullions=0)
            for h in (4.35, 7.95):
                B.rect(face[0], face[1], t, 1.7, h, h+0.6, mat="accent", trim=False, mullions=0)
    # central block side returns (visible above wings in photo)
    for face in (centre[1], centre[3]):
        for t in (0.3, 0.7):
            B.rect(face[0], face[1], t, 1.6, 8.6, 12.55, mullions=0)
    # rear face + rear bay + west wing windows, rear door
    rf = main[2]
    for x in (-11.0, -8.5, 7.5, 11.5):
        t = 1 - atm(x)
        for h0, h1 in ((1.5, 4.3), (5.0, 7.9), (8.6, 10.9)):
            B.rect(rf[0], rf[1], t, 1.7, h0, h1, mullions=0)
    rb = rear_bay[2]
    B.door(rb[0], rb[1], 0.5, w=1.6, h0=0.4, h1=3.2, double=True, transom=False)
    for t in (0.22, 0.78):
        B.rect(rb[0], rb[1], t, 1.5, 5.0, 7.9, mullions=0)
        B.rect(rb[0], rb[1], t, 1.5, 8.6, 9.9, mullions=0)
    ww = west_wing[3]
    for t in (0.3, 0.7):
        for h0, h1 in ((1.5, 4.3), (5.0, 7.9), (8.6, 9.9)):
            B.rect(ww[0], ww[1], t, 1.5, h0, h1, mullions=0)
    # two flagpoles on central roof (photo p.1)
    for x in (-5.5, 5.5):
        g.cylinder("accent", [x, CENTRE-0.5, 11.0], 0.06, 5.2, segments=8)
        g.cylinder("trim", [x, CENTRE+4.7, 11.0], 0.14, 0.3, segments=8, radius_top=0.02)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Gallatin County Courthouse", GERS, B,
        [0.80, 0.76, 0.68, 1], [0.34, 0.33, 0.31, 1], [0.30, 0.24, 0.16, 1],
        WING, CENTRE,
        "Manual bespoke from nomination text + Photo p.1. Limestone Art Deco courthouse: raised "
        "central block with 5 tall bays, bronze spandrels, inscription/dentil cornice, granite "
        "base/steps/ramp, stone light bases, lower side wings, flat roofs, roof flagpoles. Wing "
        "parapet 11.6m/centre 14.4m by photo proportion; Overture ML 8.33m rejected. Footprint "
        "28.8x42.2m deeper than square-plan text (flagged). No generator, no photo textures.",
        texture="ashlar")

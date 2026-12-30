#!/usr/bin/env python3
"""MANUAL bespoke: Brandenburg House (87001804), c.1883, 122 W Lamme, Bozeman.
Read S7 + Photos p.1 (looking SE, evergreens obscure facade) caption p.2.
Evidence: detached 2-story I-House, T-plan, one-story cross section at rear
parallel to N Grand, central entry 4-panel door+transom, small square porch
chamfered posts + knee braces, balcony above porch (paneled door 1 light,
chamfered posts, scroll-cut balustrade), 1-story half-hexagonal bay west
elevation flat roof paired brackets, 1/1 double-hung windows 8-pane storms,
small wooden pedimented lintels all windows, south wing 2/2 windows, porch
in ell recess, rear 4-panel door, shiplap siding, concrete foundation,
gabled asphalt-shingle roof, Italianate detailing. Principal facade north
to W Lamme (gable end, photo looking SE shows N+W). FOOTPRINT FLAG MAJOR:
OSM polygon 13.5x41.7m N-S commercial merged parcel/buildings south of the
house; model is house only at north end, rest of polygon left empty.
Heights by 2-story I-House proportion: eave 6.5m ridge 9.4m (manifest
class-default 9.0/12.2m rejected). Color: light shiplap in B/W photo,
pale cream inferred, flagged.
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
 {'gersId':'9fe72d79-3cfd-4f2c-98b3-06abdb541c43','version':1,
  'outline':[[-111.0397149,45.6804149],[-111.0395459,45.6804161],[-111.0395519,45.6807922],[-111.0397199,45.6807911],[-111.0397149,45.6804149]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87001804", "9fe72d79-3cfd-4f2c-98b3-06abdb541c43"
EAVE, TOTAL = 6.5, 9.4
# main block: x -3.5..3.5, y 11.0..19.5 (north front); rear cross wing wider
MX0, MX1, MY0, MY1 = -3.5, 3.5, 11.0, 19.5
WX0, WX1, WY0, WY1 = -5.2, 5.6, 6.6, 11.2
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def block(x0, x1, y0, y1, h):
        faces = {"S": ([x0, y0], [x1, y0]), "E": ([x1, y0], [x1, y1]),
                 "N": ([x1, y1], [x0, y1]), "W": ([x0, y1], [x0, y0])}
        for a, bb in faces.values():
            B.wall(a, bb, h, "wall", 0, 0)
            B.strip(a, bb, 0, 0.5, "trim", 0.07)       # concrete foundation
            B.strip(a, bb, h-0.28, h, "trim", 0.09)    # eaves frieze
        return faces
    main = block(MX0, MX1, MY0, MY1, EAVE)
    wing = block(WX0, WX1, WY0, WY1, 3.4)
    B.gable(MX0, MX1, MY0, MY1, EAVE, TOTAL, axis="y", mat="roof", over=0.35)
    B.gable(WX0, WX1, WY0, WY1, 3.4, 5.1, axis="x", mat="roof", over=0.3)
    def win(face, t, h0, h1, w=0.85):
        a, bb = face
        B.rect(a, bb, t, w, h0, h1, mullions=0)
        # pedimented lintel: small triangle + cap strip
        B.poly(a, bb, t, w+0.34, [(-.5, h1+0.10), (.5, h1+0.10), (0, h1+0.34)], "trim", 0.10)
        B.poly(a, bb, t, w+0.3, [(-.5, h1+0.02), (.5, h1+0.02), (.5, h1+0.12), (-.5, h1+0.12)], "trim", 0.10)
    # north principal facade: central entry, flanking windows both floors, gable win
    n = main["N"]
    for t in (0.18, 0.82):
        win(n, t, 1.15, 2.85); win(n, t, 3.85, 5.55)
    B.door(n[0], n[1], 0.5, w=1.05, h0=0.5, h1=2.8, transom=True)
    B.door(n[0], n[1], 0.5, w=0.95, h0=3.55, h1=5.65, transom=False)   # balcony door
    win(n, 0.5, 6.9, 8.0, w=0.7)
    # small square porch + balcony above, chamfered posts, knee braces, balustrade
    for px in (-1.15, 1.15):
        B.column(px, MY1+1.55, 0.45, 3.35, r=0.09, square=True)
        B.column(px, MY1+1.55, 3.5, 5.75, r=0.08, square=True)
        # knee braces (diagonal thin boxes approximated by stepped boxes)
        for i in range(3):
            B.box("trim", px-0.07, px+0.07, MY1+1.05+i*0.18, MY1+1.25+i*0.18,
                  2.85+i*0.17, 3.0+i*0.17)
    B.box("trim", -1.45, 1.45, MY1, MY1+1.85, 0.28, 0.48)     # porch floor
    B.box("roof", -1.55, 1.55, MY1-0.05, MY1+1.95, 3.35, 3.52)  # porch roof/balcony floor
    B.box("trim", -1.45, 1.45, MY1+1.68, MY1+1.8, 4.42, 4.54)  # balcony rail
    for i in range(11):                                        # scroll balusters (plain)
        x = -1.3 + i*0.26
        B.box("trim", x-0.035, x+0.035, MY1+1.70, MY1+1.78, 3.52, 4.42)
    B.steps(n[0], n[1], 0.5, w=1.7, top=0.45, n=3)
    # west elevation: half-hexagonal 1-story bay, flat roof, paired brackets
    bay_cy, bay_r = 15.6, 1.55
    bay_pts = [[MX0, bay_cy-bay_r], [MX0-1.15, bay_cy-bay_r*0.55],
               [MX0-1.45, bay_cy], [MX0-1.15, bay_cy+bay_r*0.55], [MX0, bay_cy+bay_r]]
    for i in range(len(bay_pts)-1):
        a, bb = bay_pts[i], bay_pts[i+1]
        # outward normal from bay centre for Builder (centroid is footprint centre, ok)
        B.wall(a, bb, 3.15, "wall", 0, 0)
        if i in (0, 2):
            win((a, bb), 0.5, 1.05, 2.65, w=0.75)
        elif i == 1:
            win((a, bb), 0.5, 1.05, 2.65, w=0.9)
    # bay flat roof slab (fan)
    cx, cy = MX0-0.5, bay_cy
    roof_pts = [[p[0]-0.18, p[1]] for p in bay_pts]
    for i in range(len(roof_pts)-1):
        g.triangle("roof", P([cx, cy], 3.32), P(roof_pts[i], 3.32), P(roof_pts[i+1], 3.32))
    for p in bay_pts[1:-1]:  # paired brackets under bay eave
        B.box("trim", p[0]-0.22, p[0]+0.02, p[1]-0.09, p[1]+0.09, 2.82, 3.16)
    # west + east main windows (bay occupies west centre)
    w = main["W"]; e = main["E"]
    for t in (0.14, 0.86):
        win(w, t, 1.15, 2.85); win(w, t, 3.85, 5.55)
    for t in (0.2, 0.5, 0.8):
        win(e, t, 1.15, 2.85); win(e, t, 3.85, 5.55)
    # rear cross wing: 2/2 windows, rear door, ell porch posts
    s = wing["S"]
    for t in (0.16, 0.36, 0.68, 0.88):
        win(s, t, 1.1, 2.7)
    B.door(s[0], s[1], 0.52, w=1.0, h0=0.45, h1=2.65, transom=False)
    for face in (wing["E"], wing["W"]):
        win(face, 0.5, 1.1, 2.7)
    for px in (WX0+0.4, WX1-0.4):  # ell recess porch posts at wing north corners
        B.column(px, WY1+0.9, 0.4, 3.1, r=0.09, square=True)
    B.box("roof", WX0, WX0+2.2, WY1, WY1+1.15, 3.1, 3.26)
    B.box("roof", WX1-2.2, WX1, WY1, WY1+1.15, 3.1, 3.26)
    # chimney on main ridge
    B.chimney(0, 13.2, TOTAL-0.7, TOTAL+0.65, w=0.65, mat="accent")
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Brandenburg House", GERS, B,
        [0.90, 0.87, 0.79, 1], [0.30, 0.29, 0.28, 1], [0.27, 0.24, 0.22, 1],
        EAVE, TOTAL,
        "Manual bespoke from S7 + Photos p.1 viewed (looking SE, trees obscure). 2-story I-House T-plan, north gable facade to W Lamme, central porch+balcony, half-hex west bay flat roof, pedimented lintels, rear 1-story cross wing, shiplap. Eave 6.5m ridge 9.4m by proportion. OSM footprint 13.5x41.7m merged south - house only at north end, major mismatch flagged. No generator, no photo textures.",
        texture="clapboard")

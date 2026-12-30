#!/usr/bin/env python3
"""MANUAL bespoke model: First National Bank of Geraldine (07001363).

Read nomination Section 7 (.cache-nrhp-text/07001363.txt) + viewed Photos
PDF pp.1,3,5,7,9. NOT the generic generator; no photo textures.
Evidence: 1915 two-story rectangular brick-veneered Neoclassical, faces
west, north secondary facade, 1987 rear (east) addition nearly doubling
footprint, smaller height/width, set back from north plane, two stories
west half / one story east. West: 4 large openings (2/story) in centered
recessed panel = pilaster/entablature illusion; entry south with triangular
pediment, sidelights, transoms; large fixed window north, 3-light transom;
sign band between stories; upper tripartite windows (fixed center, narrow
1/1 sides). North original: 6 evenly spaced openings/story (narrow west,
tripartite, tripartite, transom-only x2 over recessed panels, east door);
upper narrow ends + 4 tripartite. Belt courses rowlock/soldier delineate
watertable/stories/cornice/parapet; ornate dentilled wood cornice, shallow
boxed overhang; parapet above. Hipped skylight original. South original
unfenestrated (neighbor shields); addition south unfenestrated concrete
block; addition east centered metal door, upper louvered vents; addition
north evenly spaced windows, recessed panels.
Footprint Overture GERS 9552c19d...: 31.6 x 6.8 m, split at midpoint =
1915 west half + 1987 east half. Height: Overture ML 3.19 m is impossible
for 2 stories; photo p.1 front width 6.8 m vs parapet height ratio ~1.05
=> parapet 7.2 m, cornice 6.35 m (labeled estimate).
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_common import Builder, footprint, write_model, ROOT
import footprints
FOOTPRINTS=[
 {'gersId':'9552c19d-e709-4b1a-a8df-be730a77cef1','version':3,
  'outline':[[-110.2657094,47.6024673],[-110.265709,47.6024054],[-110.265499,47.602406],[-110.2652885,47.6024066],[-110.2652889,47.6024685],[-110.2657094,47.6024673]]},
]
footprints.use(FOOTPRINTS)

REF = "07001363"
GERS = "9552c19d-e709-4b1a-a8df-be730a77cef1"
H, CORNICE = 7.2, 6.35          # parapet / dentilled cornice (photo ratio)
ADD2, ADD1 = 6.0, 4.3           # addition west 2-story / east 1-story
WATER = 0.85                    # watertable rowlock course

def build():
    pts, _ = footprint(GERS)
    # pts: (-15.8,4.0) NW, (-15.8,-2.8) SW, (0,-2.7), (15.8,-2.7) SE,
    #      (15.8,4.2) NE. Original west half x<0, addition x>0.
    B = Builder(pts)
    xw, xm, xe = pts[0][0], 0.0, pts[4][0]
    ys, yn = pts[1][1], pts[0][1]           # south / north planes (orig)
    yn_add = yn - 0.95                      # addition set back from north
    orig = [[xw, ys], [xm, ys], [xm, yn], [xw, yn]]
    add_w = [[xm, ys], [7.9, ys], [7.9, yn_add], [xm, yn_add]]
    add_e = [[7.9, ys], [xe, ys], [xe, yn_add], [7.9, yn_add]]
    # --- massing walls ---
    for poly, h in ((orig, H), (add_w, ADD2), (add_e, ADD1)):
        for i in range(4):
            a, b = poly[i], poly[(i + 1) % 4]
            B.wall(a, b, WATER, "roof", 0.0, 0.03)       # concrete foundation
            B.wall(a, b, h, "wall", WATER, 0.0)
        B.roof_slab(poly, h - 0.25)
    # parapet caps
    for poly, h in ((orig, H), (add_w, ADD2), (add_e, ADD1)):
        for i in range(4):
            B.strip(poly[i], poly[(i + 1) % 4], h - 0.22, h, "wall", 0.10)
            B.strip(poly[i], poly[(i + 1) % 4], h - 0.06, h, "trim", 0.13)

    west = ([xw, ys], [xw, yn])             # t: 0 south -> 1 north
    north = ([xw, yn], [xm, yn])            # t: 0 west -> 1 east
    # belt courses west+north: watertable, story, raised triple, rowlock
    for a, b in (west, north):
        for h0, h1 in ((WATER - 0.09, WATER + 0.09), (3.55, 3.75),
                       (5.55, 5.85), (5.95, 6.08)):
            B.strip(a, b, h0, h1, "wall", 0.09)
        # dentilled wood cornice + boxed overhang (trim/white in photos)
        B.strip(a, b, CORNICE - 0.05, CORNICE + 0.28, "trim", 0.30)
        B.dentils(a, b, CORNICE - 0.32)
        B.strip(a, b, CORNICE - 0.42, CORNICE - 0.32, "trim", 0.18)
    # south original: cornice return only, unfenestrated
    B.strip([xw, ys], [xm, ys], CORNICE - 0.05, CORNICE + 0.28, "trim", 0.30)
    B.dentils([xw, ys], [xm, ys], CORNICE - 0.32)

    # --- west front: recessed panel, pilaster illusion ---
    for t in (0.10, 0.90):
        B.pilaster(*west, t, 0.85, WATER, 5.85, off=0.16)
    B.rect(*west, 0.5, 4.6, 5.55, 5.85, "wall", 0.10)   # entablature band
    # entry south (t~0.32): door, sidelights, pediment, transoms
    B.door(*west, 0.32, w=1.05, h0=0.12, h1=2.45)
    for dt in (-0.14, 0.14):
        B.window(*west, 0.32 + dt, 0.42, 0.35, 2.45, mullions=0)
    # triangular pediment over entry, piercing frieze
    B.poly_on_face(*west, 0.32, 2.1,
                   [(-0.5, 2.62), (0.5, 2.62), (0.0, 3.22)], "trim", 0.20)
    B.rect(*west, 0.32, 2.3, 2.52, 2.62, "trim", 0.16)
    for dt in (-0.15, 0.15):                              # capital blocks
        B.rect(*west, 0.32 + dt, 0.34, 2.45, 2.85, "trim", 0.18)
    B.window(*west, 0.32, 1.15, 3.28, 3.52)               # wide transom
    for dt in (-0.16, 0.16):
        B.window(*west, 0.32 + dt, 0.45, 3.28, 3.52)
    # large fixed window north (t~0.68) + 3-light transom
    B.window(*west, 0.68, 1.85, WATER + 0.05, 2.95, mullions=0)
    B.window(*west, 0.68, 1.85, 3.05, 3.52, mullions=2)
    # sign band between stories (photo: backlit sign; modeled as panel)
    B.rect(*west, 0.5, 3.9, 3.82, 4.28, "trim", 0.12)
    B.rect(*west, 0.5, 3.7, 3.88, 4.22, "accent", 0.14)
    # upper tripartite windows over both openings
    for t in (0.32, 0.68):
        B.window(*west, t, 1.95, 4.45, 5.50, mullions=2)

    # --- north original: 6 openings/story ---
    ts = [0.09, 0.26, 0.43, 0.60, 0.77, 0.93]
    # first story: narrow, tripartite x2, transom-only x2, door
    B.window(*north, ts[0], 0.62, WATER + 0.05, 3.05)
    B.window(*north, ts[0], 0.62, 3.12, 3.50)
    for t in ts[1:3]:
        B.window(*north, t, 1.85, 1.45, 3.05, mullions=2)
        B.window(*north, t, 1.85, 3.12, 3.50, mullions=2)
        B.rect(*north, t, 1.7, WATER, 1.38, "wall", 0.05)  # recessed panel
    for t in ts[3:5]:
        B.window(*north, t, 1.85, 3.12, 3.50, mullions=2)
        B.rect(*north, t, 1.7, WATER, 3.05, "wall", 0.05)
    B.door(*north, ts[5], w=0.95, h0=0.12, h1=2.4, transom_h=0.42)
    # second story: narrow ends + 4 tripartite
    B.window(*north, ts[0], 0.62, 4.45, 5.50)
    for t in ts[1:5]:
        B.window(*north, t, 1.85, 4.45, 5.50, mullions=2)
    B.window(*north, ts[5], 0.62, 4.45, 5.50)

    # --- 1987 addition north: evenly spaced, recessed panels ---
    add_n = ([xm, yn_add], [xe, yn_add])
    for i, t in enumerate((0.10, 0.27, 0.44, 0.62, 0.82)):
        if i < 3:
            B.window(*add_n, t, 1.7, 1.5, 3.0, mullions=2)
            B.window(*add_n, t, 1.7, 3.08, 3.48, mullions=2)
        else:
            B.window(*add_n, t, 1.5, 3.08, 3.48, mullions=1)
            B.rect(*add_n, t, 1.55, WATER, 3.0, "wall", 0.05)
    for t in (0.16, 0.38):      # addition second story (west half)
        B.window(*add_n, t, 1.9, 4.35, 5.55, mullions=2, transom=True)
    # addition east: centered door + upper louvered vents
    east = ([xe, ys], [xe, yn_add])
    B.door(*east, 0.5, w=0.95, h0=0.12, h1=2.3)
    for t in (0.22, 0.78):
        B.rect(*east, t, 0.9, 3.35, 4.05, "accent", 0.07)
        for k in range(3):
            B.rect(*east, t, 0.9, 3.48 + k * 0.2, 3.55 + k * 0.2, "trim", 0.09)
    # hipped skylight on original roof (text: original to 1915)
    cx, cy = (xw + xm) / 2, (ys + yn) / 2
    B.box_at([cx, cy], [3.2, 0.55, 2.2], H - 0.25 + 0.27, mat="trim")
    B.g.cone("trim", [cx, H + 0.28, -cy], 1.45, 0.7, segments=4)
    return B

def main():
    model = {"slug": REF, "name": "First National Bank of Geraldine",
             "nrhpRef": REF, "buildingId": GERS, "photoTitle": "",
             "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1,
             "wallColor": [0.42, 0.24, 0.19, 1],    # dark red brick (photos)
             "roofColor": [0.45, 0.43, 0.40, 1],    # concrete foundation/asphalt
             "accentColor": [0.18, 0.22, 0.26, 1],  # glass/sign
             "eaveHeightM": CORNICE, "totalHeightM": H,
             "heightNote": "Manual model from nomination text+photos; Overture ML height 3.19m rejected (2 stories), parapet 7.2m by photo width ratio, cornice 6.35m, 1987 addition 6.0/4.3m estimated."}
    return write_model(model, build())

if __name__ == "__main__":
    main()

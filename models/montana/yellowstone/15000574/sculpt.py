#!/usr/bin/env python3
"""MANUAL bespoke: McMullen Hall (15000574), Billings, 1935 Collegiate Gothic.
Read S7 + Text-PDF Photos pp.59-68 (Photos PDF not-digitized placeholder).
Evidence: south-facing rectangle 194x64ft, primary massing 48ft above ground,
4 stories, central tower +44ft (total ~100ft incl basement), tower 34x26ft
three-stage stepped, cast-stone relief tablets (open book, lamps, coat of arms,
lotiform rows), maroon standing-seam cap w/ intersecting 45deg gabled dormers,
S/N clock dormers (1999), 7'5" framed glass illuminated sphere at peak, tapestry
brick brown-to-orange straight American bond, horizontal cast-stone banding/
coping, pilasters w/ vertical accents, windows groups of three between pilasters
(six-over-six, replaced fixed retaining appearance, maroon trim), arched entry
w/ four-part transom, double doors, concrete stair flanked by brick planters,
exposed concrete daylight basement, low parapet all round, flat/sloping built-up
roof w/ skylight bays, north paired/tripled windows + 1971 cast-concrete/glass
stair-elevator entry (24x24ft L, footprint protrusion N), E/W mirror: central
bottom doorway, single 2/4 + paired 3/6 windows, projecting porch (1965-71).
Footprint fits: Overture 58.6m long vs 194ft=59.1m; main depth ~19m vs 64ft.
Heights from text override ML 11.79m: parapet/eave 14.6m (48ft), sphere top
~30.2m (48+44ft + sphere, approx). Local x east, y north, south facade y=-9.7.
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
 {'gersId':'90ab9762-7ef9-4277-8eb1-b12373ac1b61','version':2,
  'outline':[[-108.5219209,45.7966943],[-108.5222071,45.7966881],[-108.5221996,45.7965193],[-108.5218978,45.7965258],[-108.5218968,45.7965027],[-108.5218721,45.7965033],[-108.5218712,45.7964814],[-108.5218024,45.7964829],[-108.5217932,45.796501],[-108.521757,45.7965013],[-108.5217572,45.7965175],[-108.5214522,45.7965199],[-108.521455,45.7966943],[-108.5218086,45.7966915],[-108.5218094,45.796741],[-108.5218604,45.7967406],[-108.5218693,45.796732],[-108.5219225,45.7967309],[-108.5219209,45.7966943]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "15000574", "90ab9762-7ef9-4277-8eb1-b12373ac1b61"
EAVE, TOTAL = 14.6, 30.2
X0, X1, Y0, Y1 = -29.3, 29.3, -9.7, 9.7
FLOORS = [(1.6, 3.7), (5.0, 7.8), (8.6, 11.2), (12.2, 13.9)]  # window bands (basement+3 upper approx 4 stories)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    faces = {"south": ([X0, Y0], [X1, Y0]), "north": ([X1, Y1], [X0, Y1]),
             "east": ([X1, Y0], [X1, Y1]), "west": ([X0, Y1], [X0, Y0])}
    for name, (a, bb) in faces.items():
        B.wall(a, bb, EAVE, "wall", 0, 0)
        B.strip(a, bb, 0, 1.35, "trim", 0.10)            # exposed concrete basement
        for h in (4.75, 8.25, 11.65):                    # cast-stone banding
            B.strip(a, bb, h, h+0.32, "trim", 0.09)
        B.strip(a, bb, EAVE-0.55, EAVE-0.12, "trim", 0.14)  # coping
        B.strip(a, bb, EAVE-0.12, EAVE+0.28, "wall", 0.05)  # low parapet
    # flat roof slab + skylight bays
    g.quad("accent", P([X0, Y0], EAVE-0.15), P([X1, Y0], EAVE-0.15), P([X1, Y1], EAVE-0.15), P([X0, Y1], EAVE-0.15), u=8, v=3, normal=[0, 1, 0])
    for x in (-19, -10, 10, 19):
        B.box("accent", x-2.2, x+2.2, -2.5, 2.5, EAVE-0.15, EAVE+0.30)
    # pilasters south/north between window groups
    def pilasters(face, us, length):
        a, bb = face
        for u in us:
            t = (u - (-length/2)) / length if face is faces["south"] else (length/2 - u) / length
            B.rect(a, bb, t, 0.85, 1.35, EAVE-0.55, mat="wall", trim=False, mullions=0)
            B.poly(a, bb, t, 0.5, [(-.5, EAVE-1.15), (.5, EAVE-1.15), (.5, EAVE-0.55), (-.5, EAVE-0.55)], "trim", 0.10)
    groups = [-24.5, -18.5, -12.5, 12.5, 18.5, 24.5]   # triple groups each side of tower (photo)
    pilasters(faces["south"], [-27.8, -21.5, -15.5, -8.8, 8.8, 15.5, 21.5, 27.8], 58.6)
    pilasters(faces["north"], [-27.8, -21.5, -15.5, -8.8, 8.8, 15.5, 21.5, 27.8], 58.6)
    def win(face, t, w, h0, h1):
        B.rect(face[0], face[1], t, w, h0, h1, mat="accent", trim=True, mullions=1)
    # south: triple windows per group per floor (skip centre = tower)
    s = faces["south"]
    for u in groups:
        for (h0, h1) in FLOORS:
            for du in (-1.55, 0, 1.55):
                win(s, (u+du+29.3)/58.6, 1.15, h0, h1)
    # north: paired/tripled, centre obscured by glass stair tower
    n = faces["north"]
    for u in groups:
        for (h0, h1) in FLOORS:
            for du in (-1.0, 1.0):
                win(n, (29.3-(u+du))/58.6, 1.15, h0, h1)
    # east/west ends: single + paired, central bottom door + porch (photo pp.61,63)
    for name in ("east", "west"):
        f = faces[name]
        # t along face: east y0->y1, west y1->y0; use symmetric positions
        for (h0, h1) in FLOORS[1:]:
            for t in (0.22, 0.38, 0.62, 0.78):
                win(f, t, 1.1, h0, h1)
        for t in (0.22, 0.78):                            # basement windows
            win(f, t, 1.1, 1.7, 3.4)
        B.arch(f[0], f[1], 0.5, 1.7, 1.35, 4.1, mat="accent")
        B.steps(f[0], f[1], 0.5, w=2.6, top=1.35, n=5)
        # projecting porch: slab on side cheeks
        nn, L = B.outward(f[0], f[1]); cx = (f[0][0]+f[1][0])/2; cy = (f[0][1]+f[1][1])/2
        yaw = math.atan2(-(f[1][1]-f[0][1])/L, (f[1][0]-f[0][0])/L)
        g.box("trim", [cx+nn[0]*1.0, 4.35, -(cy+nn[1]*1.0)], [3.4, 0.25, 2.2], yaw=yaw)
        for sgn in (-1, 1):
            px, py = cx+nn[0]*1.0 - nn[1]*sgn*1.55, cy+nn[1]*1.0 + nn[0]*sgn*1.55
            g.box("trim", [px, 2.8, -py], [0.35, 3.1, 2.0], yaw=yaw)
    # --- central tower: 34x26ft, projecting south, three stepped stages
    # stage1: entry block x -5.2..5.2, y -13.2..-4 (front face continuation)
    stages = [(-5.2, 5.2, -13.2, -3.5, 0, 17.5),
              (-4.4, 4.4, -12.4, -4.2, 17.5, 21.5),
              (-3.6, 3.6, -11.6, -4.8, 21.5, 24.6)]
    for (x0, x1, y0, y1, h0, h1) in stages:
        for a, bb in [([x0, y0], [x0, y1]), ([x0, y1], [x1, y1]), ([x1, y1], [x1, y0]), ([x1, y0], [x0, y0])]:
            B.wall(a, bb, h1, "wall", h0, 0)
            B.strip(a, bb, h1-0.45, h1, "trim", 0.16)     # cast-stone stage cap
        B.box("accent", x0, x1, y0, y1, h1-0.12, h1)
    tf = ([-5.2, -13.2], [5.2, -13.2])
    # cast-stone front panel (photo: pale central panel full height of stage 1)
    B.rect(tf[0], tf[1], 0.5, 5.6, 1.2, 17.1, mat="trim", trim=False, mullions=0)
    # arched entry + double doors + transom, stair w/ brick planters
    B.arch(tf[0], tf[1], 0.5, 3.4, 1.35, 5.2, mat="accent")
    B.door(tf[0], tf[1], 0.5, w=2.2, h0=1.35, h1=4.1, double=True, transom=False)
    B.steps(tf[0], tf[1], 0.5, w=4.6, top=1.35, n=5)
    for x in (-3.6, 3.6):
        B.box("wall", x-1.1, x+1.1, -15.6, -13.4, 0, 1.15)   # brick planters flanking stair
        B.box("trim", x-1.2, x+1.2, -15.7, -13.3, 1.15, 1.32)
    # tall tower windows: two levels of triple, then small gothic trio
    for (h0, h1) in [(6.2, 9.6), (10.4, 13.8)]:
        for du in (-1.7, 0, 1.7):
            win(tf, 0.5+du/10.4, 1.25, h0, h1)
    # relief tablets between window levels (open book etc. as stone plaques)
    for du in (-2.2, 0, 2.2):
        B.poly(tf[0], tf[1], 0.5+du/10.4, 1.3, [(-.5, 9.75), (.5, 9.75), (.5, 10.25), (-.5, 10.25)], "wall", 0.10)
    tf2 = ([-4.4, -12.4], [4.4, -12.4])
    B.rect(tf2[0], tf2[1], 0.5, 5.2, 17.5, 21.1, mat="trim", trim=False, mullions=0)
    for du in (-1.5, 0, 1.5):
        B.gothic(tf2[0], tf2[1], 0.5+du/8.8, 0.95, 18.3, 20.3)
    for du in (-2.6, 2.6):                                # lotiform pendant rows (stone strips)
        B.poly(tf2[0], tf2[1], 0.5+du/8.8, 0.55, [(-.5, 17.7), (.5, 17.7), (.5, 21.0), (-.5, 21.0)], "trim", 0.09)
    # tower side windows
    for seg in [([-5.2, -13.2], [-5.2, -3.5]), ([5.2, -3.5], [5.2, -13.2])]:
        for (h0, h1) in [(6.2, 9.6), (10.4, 13.8)]:
            win(seg, 0.5, 1.3, h0, h1)
    # maroon cap: intersecting gables (cross gable) + clock dormers S/N
    B.gable(-3.6, 3.6, -11.6, -4.8, 24.6, 27.6, axis="y", mat="roof", over=0.35, gable_mat="roof")
    B.gable(-3.6, 3.6, -11.6, -4.8, 24.6, 27.6, axis="x", mat="roof", over=0.35, gable_mat="roof")
    # clock faces S and N on gable ends
    B.disc([-3.6, -11.95], [3.6, -11.95], 0.5, 1.7, 26.2, mat="trim", off=0.10, ring=True)
    B.disc([3.6, -4.45], [-3.6, -4.45], 0.5, 1.7, 26.2, mat="trim", off=0.10, ring=True)
    # illuminated sphere on frame at peak
    B.column(0, -8.2, 27.4, 28.5, r=0.09, mat="accent")
    g.cylinder("trim", [0, 28.4, 8.2], 0.58, 0.85, segments=14, radius_top=0.22)
    g.cylinder("trim", [0, 29.25, 8.2], 0.22, 0.85, segments=14, radius_top=0.58)
    g.cylinder("accent", [0, TOTAL-0.25, 8.2], 0.05, 0.25, segments=8)
    # --- north 1971 glass stair/elevator entry (footprint protrusion)
    nx0, nx1, ny0, ny1 = -4.6, 1.2, Y1, 14.7
    for a, bb in [([nx0, ny0], [nx0, ny1]), ([nx0, ny1], [nx1, ny1]), ([nx1, ny1], [nx1, ny0])]:
        B.wall(a, bb, EAVE-0.4, "accent", 0, 0)           # glass curtain
        L = math.hypot(bb[0]-a[0], bb[1]-a[1]); nseg = max(2, int(L/1.6))
        for i in range(nseg+1):
            B.poly(a, bb, i/nseg, 0.12, [(-.5, 0), (.5, 0), (.5, EAVE-0.4), (-.5, EAVE-0.4)], "trim", 0.06)
        for h in (4.75, 8.25, 11.65):
            B.strip(a, bb, h, h+0.3, "trim", 0.07)
    B.box("trim", nx0-0.2, nx1+0.2, ny0, ny1+0.2, EAVE-0.4, EAVE-0.05)
    B.door([nx1, ny1], [nx0, ny1], 0.5, w=1.8, h0=0.1, h1=2.9, double=True, transom=False)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "McMullen Hall", GERS, B,
        [0.66, 0.40, 0.27, 1], [0.36, 0.13, 0.15, 1], [0.24, 0.15, 0.14, 1], EAVE, TOTAL,
        "Manual bespoke from S7 + Text-PDF Photos pp.59-68 viewed (Photos PDF not digitized). "
        "194x64ft Collegiate Gothic, tapestry brick, cast-stone banding, triple windows between pilasters, "
        "three-stage stepped central tower w/ relief tablets, maroon cross-gabled cap, clock dormers, illuminated "
        "sphere; parapet 14.6m (48ft) and total 30.2m from nomination text, overriding ML 11.79m. "
        "1971 north glass stair tower included. Footprint fits. No generator, no photo textures.",
        texture="brick")

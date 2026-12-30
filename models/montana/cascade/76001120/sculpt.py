#!/usr/bin/env python3
"""MANUAL bespoke model: Great Falls Central High School (76001120).

Sculpted from nomination Section 7 (.cache-nrhp-text/76001120.txt) and
Photos PDF pp.1,3 viewed from cache (p.1 front/north facade facing
1st Ave N looking east-southeast in snow; p.3 1913 'New Building'
addition looking north), NOT the generic generator. No photo textures.
Evidence: 1896, massive 2-1/2-story on elevated basement, modified
Norman, native gray sandstone, square-headed + semi-circular Norman
window heads, north entry doorways recessed behind semi-circular
arches, finished-stone string courses above basement and second-floor
windows, rough-faced dressed walls, large semi-circular turret-like
projection central on front facade (original square clock tower above
removed 1916; steep cone-like turret roof abuts gable roof), steep
roof with corbelled cornice and gable ends extending above roof with
small attic windows, single dormers east and west with similar gable
ends, 1/1 and 2/1 double-hung windows. Photo p.1: 'PARIS GIBSON'
lettering on central/east and west gable pavilions, arched upper
windows, tall square main-floor windows, basement windows, steps to
entries flanking turret, turret flat parapet in front of cone.
1913 addition (photo p.3): dark brick, flat parapet with shallow
pediment caps over wings, sign band, west wing five paired doors
under canopy, 1-story central projection with two doors + boarded
windows, east wing five bays x three floors with central entry.
Footprint: Overture/OSM w405791643, 43.6 x 29.2 m, north turret arc
in polygon; original/addition seam at y~-0.5 is inferred (no internal
seam in footprint, flagged). No Overture height; eave 10.6 m, ridge
14.8 m, turret cone 14.6 m by photo proportion (2.5 stories +
elevated basement). Plan x=east, y=north.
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
 {'gersId':'77668623-8208-4273-83c6-d146e8204a91','version':1,
  'outline':[[-111.282383,47.5060475],[-111.2824553,47.5060481],[-111.2824605,47.5060629],[-111.2824725,47.5060758],[-111.2824901,47.5060854],[-111.2825114,47.5060905],[-111.2825339,47.5060907],[-111.2825553,47.5060859],[-111.2825733,47.5060766],[-111.2825857,47.5060639],[-111.2825914,47.5060492],[-111.2826687,47.5060498],[-111.2826685,47.5060593],[-111.28281,47.5060604],[-111.2828113,47.5059851],[-111.282814,47.5058313],[-111.2822386,47.5058267],[-111.2822347,47.5060558],[-111.2823829,47.506057],[-111.282383,47.5060475]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "76001120", "77668623-8208-4273-83c6-d146e8204a91"
EAVE, RIDGE = 10.6, 14.8
ARC = [(5.19, 11.36), (4.79, 12.99), (3.89, 14.42), (2.57, 15.48),
       (0.97, 16.04), (-0.73, 16.07), (-2.33, 15.54), (-3.69, 14.51),
       (-4.62, 13.10), (-5.05, 11.48)]

def build():
    pts, _ = footprint(GERS)
    outline = [[-21.6, -0.5], [21.7, -0.5], [21.77, 12.21], [10.63, 12.34],
               [10.62, 11.29]] + [list(p) for p in ARC] + \
              [[-10.86, 11.55], [-10.85, 12.6], [-21.49, 12.72], [-21.59, 4.39]]
    B = Builder(outline); g = B.g
    # original sandstone walls (all outline edges incl. turret arc)
    for i in range(len(outline)):
        a, b = outline[i], outline[(i + 1) % len(outline)]
        if abs(a[1] + 0.5) < 0.01 and abs(b[1] + 0.5) < 0.01:
            continue  # seam to addition
        B.wall(a, b, EAVE, "wall", 0.0)
        B.strip(a, b, 0.0, 1.95, "wall", 0.10)          # elevated basement
        B.strip(a, b, 1.95, 2.22, "trim", 0.17)         # string course
        B.strip(a, b, 6.35, 6.58, "trim", 0.15)         # string course 2nd fl
        B.strip(a, b, EAVE - 0.62, EAVE - 0.18, "wall", 0.20)  # corbelled cornice
        B.strip(a, b, EAVE - 0.18, EAVE, "trim", 0.26)
        n, L = B.outward(a, b)
        if L > 3:
            for k in range(int(L / 1.6)):               # corbels
                B.rect(a, b, (k + 0.5) / int(L / 1.6), 0.22, EAVE - 0.95, EAVE - 0.62, "trim")
    # steep roof: ridge E-W, hip ends, set behind cornice
    def quad(mat, a, b, c, d):
        g.quad(mat, P(list(a[:2]), a[2]), P(list(b[:2]), b[2]),
               P(list(c[:2]), c[2]), P(list(d[:2]), d[2]), u=6, v=3)
    quad("roof", (-21.9, -0.7, EAVE), (21.9, -0.7, EAVE), (15.5, 6.0, RIDGE), (-15.5, 6.0, RIDGE))
    quad("roof", (21.9, 12.9, EAVE), (-21.9, 12.9, EAVE), (-15.5, 6.0, RIDGE), (15.5, 6.0, RIDGE))
    g.triangle("roof", P([21.9, -0.7], EAVE), P([21.9, 12.9], EAVE), P([15.5, 6.0], RIDGE))
    g.triangle("roof", P([-21.9, 12.9], EAVE), P([-21.9, -0.7], EAVE), P([-15.5, 6.0], RIDGE))
    # turret cone behind parapet (text; clock tower removed 1916)
    g.cone("roof", [0.0, EAVE - 0.1, -11.7], 4.0, 3.35, segments=18)
    # front gable pavilions W / centre / E extending above roof (photo)
    for cx in (-17.8, 0.0, 17.8):
        y = 12.55 if cx else 11.15
        g.triangle("wall", P([cx - 3.9, y], EAVE - 0.1), P([cx + 3.9, y], EAVE - 0.1),
                   P([cx, y], 14.7))
        quad("roof", (cx - 4.15, y + 0.15, EAVE), (cx, y + 0.15, 14.55),
             (cx, y - 3.4, 14.55), (cx - 4.15, y - 3.4, EAVE))
        quad("roof", (cx, y + 0.15, 14.55), (cx + 4.15, y + 0.15, EAVE),
             (cx + 4.15, y - 3.4, EAVE), (cx, y - 3.4, 14.55))
        a, b = [cx - 3.9, y + 0.05], [cx + 3.9, y + 0.05]
        B.rect(a, b, 0.5, 0.62, 11.55, 12.75, "accent")          # attic window
        B.rect(a, b, 0.5, 3.4, 10.78, 11.18, "trim")             # PARIS GIBSON band
    # single dormers east + west sides (text)
    for x, sgn in ((21.82, 1), (-21.82, -1)):
        a, b = [x, 3.2], [x, 8.8]
        if sgn < 0: a, b = b, a
        g.triangle("wall", P([x, 3.4], EAVE), P([x, 8.6], EAVE), P([x, 6.0], 13.5))
        B.rect(a, b, 0.5, 0.7, 11.3, 12.5, "accent")

    def fenestrate(a, b, ts, entry_t=None):
        for t in ts:
            B.rect(a, b, t, 1.15, 2.75, 5.95, "accent", mullions=1)   # tall main
            B.arch(a, b, t, 1.05, 6.95, 9.55)                          # Norman arch upper
            B.rect(a, b, t, 1.0, 0.55, 1.65, "accent")                 # basement
        if entry_t is not None:
            B.arch(a, b, entry_t, 1.9, 1.95, 5.6)
            B.door(a, b, entry_t, w=1.55, h0=1.95, h1=4.35, double=True, transom=False)
            B.steps(a, b, entry_t, w=2.7, top=1.95, n=6)
    fenestrate([-21.49, 12.72], [-10.85, 12.6], (0.30, 0.55, 0.80), entry_t=0.10)
    fenestrate([10.63, 12.34], [21.77, 12.21], (0.18, 0.42, 0.66, 0.88))
    fenestrate([-10.86, 11.55], [-5.05, 11.48], (0.72,), entry_t=0.32)
    fenestrate([5.19, 11.36], [10.62, 11.29], (0.28,), entry_t=0.68)
    # turret arc windows (segments of footprint arc)
    for i in (1, 4, 7):
        a, b = list(ARC[i]), list(ARC[i + 1])
        B.arch(a, b, 0.5, 1.0, 6.95, 9.55)
        B.rect(a, b, 0.5, 1.1, 2.75, 5.95, "accent", mullions=1)
        B.rect(a, b, 0.5, 0.95, 0.55, 1.65, "accent")
    # east / west elevations of original
    fenestrate([21.7, -0.5], [21.77, 12.21], (0.22, 0.5, 0.78))
    fenestrate([-21.59, 4.39], [-21.6, -0.5], (0.3, 0.72))
    fenestrate([-21.49, 12.72], [-21.59, 4.39], (0.35, 0.75))

    # ---- 1913 addition: dark brick, flat parapet (photo p.3) ----
    ax0, ax1, ay0, ay1, ah = -21.65, 21.6, -13.1, -0.5, 9.85
    B.box("roof", ax0, ax1, ay0, ay1, 0.0, ah)           # dark brick walls
    B.box("roof", ax0 + 0.3, ax1 - 0.3, ay0 + 0.3, ay1 - 0.3, ah, ah + 0.12)
    S = ([ax0, ay0], [ax1, ay0]); E2 = ([ax1, ay0], [ax1, ay1]); W2 = ([ax0, ay1], [ax0, ay0])
    for a, b in (S, E2, W2):
        B.strip(a, b, ah - 0.45, ah, "trim", 0.16)       # parapet cap/cornice
        B.strip(a, b, 0.0, 0.55, "trim", 0.08)
    for cx in (-14.5, 14.5):                             # shallow pediment caps
        g.triangle("roof", P([cx - 6.5, ay0 - 0.05], ah), P([cx + 6.5, ay0 - 0.05], ah),
                   P([cx, ay0 - 0.05], ah + 0.95))
        a, b = [cx - 6.5, ay0 - 0.12], [cx + 6.5, ay0 - 0.12]
        B.disc(a, b, 0.5, 0.85, ah + 0.42, "trim", seg=12)  # pediment medallion
    a, b = S  # south facade west -> east
    # west wing: five paired doors under canopy + small windows above
    for i in range(5):
        t = 0.075 + i * 0.062
        B.door(a, b, t, w=1.55, h0=0.35, h1=2.95, double=True, transom=True)
        B.rect(a, b, t, 1.1, 4.6, 6.1, "accent")
        B.rect(a, b, t, 1.1, 7.15, 8.65, "accent")
    B.strip([ax0 + 1.2, ay0], [-7.2, ay0], 3.45, 3.68, "trim", 0.85)  # west canopy
    # east wing: five bays x three floors + central entry + sign band
    for i in range(5):
        t = 0.655 + i * 0.068
        if i != 2:
            B.rect(a, b, t, 1.2, 0.85, 2.9, "accent", mullions=1)
        B.rect(a, b, t, 1.2, 4.15, 6.35, "accent", mullions=1)
        B.rect(a, b, t, 1.2, 7.0, 9.05, "accent", mullions=1)
    B.door(a, b, 0.791, w=1.9, h0=0.35, h1=3.0, double=True, transom=True)
    B.steps(a, b, 0.791, w=2.8, top=0.35, n=2)
    B.rect(a, b, 0.791, 5.2, 9.18, 9.52, "trim")       # PARIS GIBSON JR HIGH sign band
    # 1-story central projection: two doors + boarded windows
    B.box("roof", -6.2, 6.2, -14.25, ay0, 0.0, 4.25)
    ca, cb = [-6.2, -14.25], [6.2, -14.25]
    B.strip(ca, cb, 3.85, 4.25, "trim", 0.14)
    for t in (0.14, 0.38, 0.62, 0.86):
        B.rect(ca, cb, t, 1.25, 0.95, 3.15, "trim")      # boarded windows
    for t in (0.26, 0.74):
        B.door(ca, cb, t, w=1.45, h0=0.25, h1=2.85, double=True, transom=False)
    # addition side windows + chimney (photo p.3)
    for a, b in (E2, W2):
        for t in (0.3, 0.62):
            B.rect(a, b, t, 1.15, 4.2, 6.3, "accent")
            B.rect(a, b, t, 1.15, 7.0, 9.0, "accent")
    B.chimney(8.5, -3.2, ah, ah + 2.6, w=1.15, mat="roof")
    return B

def main():
    B = build()
    write_model(REF, "Great Falls Central High School", GERS, B,
                [0.64, 0.59, 0.52, 1],   # native gray sandstone
                [0.40, 0.32, 0.27, 1],   # dark brick addition / roof
                [0.17, 0.21, 0.25, 1],   # dark glass / doors
                EAVE, RIDGE,
                "Manual model from nomination Section 7 + Photos PDF pp.1,3; "
                "2.5-story Norman sandstone + turret cone + 1913 brick addition, "
                "eave 10.6m, ridge 14.8m by photo proportion, no Overture height; "
                "original/addition seam inferred. No generic generator, "
                "no photo textures.",
                texture="ashlar")

if __name__ == "__main__":
    main()

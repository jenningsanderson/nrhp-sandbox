#!/usr/bin/env python3
"""MANUAL bespoke: Upper Nyack Snowshoe Cabin (86000377), 1926.
Read nomination text (S7 + interior addendum) and Photos PDF pp.1,3,5
(captions 2,4,6). Evidence: one-story log cabin measuring 14x18 ft with a
6 ft porch extension; log alignment and stone pad foundation; logs saddle
notched, square-cut crowns, some concrete chinking; extended roof purlins
supported by vertical posts and a tie beam; roof covered with corrugated
metal; solid vertical wood door; wood-shuttered windows with metal bars
and hinges; gable roof extension creates front porch. Interior addendum:
five log purlins, door of five 6-inch vertical boards with two exterior
horizontal braces, wood stove in the northeast corner. Photo p.1 (1982,
straight-on front): door left of centre, NO front window, hanging sign
board centre under tie beam, five exposed purlin ends with king posts,
massive corner porch posts, ~9 log courses, raised sill/step.
FOOTPRINT FLAG (MAJOR): Overture/OSM polygon is 55x33 m -- about 13x the
cabin in each dimension, unusable as a footprint. Model sculpted at the
NRHP-stated size (4.27 x 5.49 m cabin + 1.83 m porch) on the footprint
centroid. Orientation: cabin is on the north side of Nyack Creek along
the trail, so the porch front is placed facing south toward creek/trail;
this is inferred, not recorded, and flagged. The rejected polygon's long
axis is E-W, which would imply an E/W front -- not followed.
Heights by photo proportion: eave 2.6 m, ridge 3.9 m, stovepipe 4.35 m.
Local: u east, v from porch front (south) to rear (north)."""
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
 {'gersId':'1d609a8b-ba5e-4674-a102-990d4bc58628','version':1,
  'outline':[[-113.567488,48.5475021],[-113.5675032,48.5478012],[-113.5682501,48.5477845],[-113.568235,48.5474854],[-113.567488,48.5475021]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86000377", "1d609a8b-ba5e-4674-a102-990d4bc58628"
FT = 0.3048
W2 = 14 * FT / 2            # 2.134 half width
PV, RV = 6 * FT, 24 * FT    # porch depth 1.83, total depth 7.32
EAVE, RIDGE = 2.6, 3.9
def T(u, v): return [u, v - RV / 2]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def ubox(mat, u, v, w, d, h0, h1):
        c = T(u, v); g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [w, h1 - h0, d])
    faces = {"front": S(-W2, PV, W2, PV), "rear": S(W2, RV, -W2, RV),
             "west": S(-W2, RV, -W2, PV), "east": S(W2, PV, W2, RV)}
    # log alignment sill + stone pads
    for seg in faces.values():
        B.strip(seg[0], seg[1], 0.18, 0.42, "wall", 0.06)
    for cu, cv in [(-W2, PV), (W2, PV), (W2, RV), (-W2, RV), (0, PV), (0, RV)]:
        ubox("roof", cu, cv, 0.6, 0.6, 0, 0.22)
    ubox("wall", 0, (PV + RV) / 2, 2 * W2, RV - PV, 0.2, 0.4)
    # log walls: 9 courses, concrete chinking; segmented around openings
    excl = {"front": [(0.15, 0.37)], "rear": [(0.39, 0.61)],
            "east": [(0.42, 0.58)], "west": [(0.42, 0.58)]}
    for name, seg in faces.items():
        B.wall(seg[0], seg[1], EAVE, "wall", 0.4, 0)
        cuts = [0.0] + [x for r in excl[name] for x in r] + [1.0]
        subs = [(cuts[i], cuts[i + 1]) for i in range(0, len(cuts), 2)]
        for i in range(9):
            h = 0.44 + i * 0.24
            if h > 2.1:
                B.strip(seg[0], seg[1], h, h + 0.175, "wall", 0.055)
                B.strip(seg[0], seg[1], h + 0.175, h + 0.24, "trim", 0.028)
                continue
            for t0, t1 in subs:
                a = [seg[0][0] + (seg[1][0] - seg[0][0]) * t0,
                     seg[0][1] + (seg[1][1] - seg[0][1]) * t0]
                bb = [seg[0][0] + (seg[1][0] - seg[0][0]) * t1,
                      seg[0][1] + (seg[1][1] - seg[0][1]) * t1]
                B.strip(a, bb, h, h + 0.175, "wall", 0.055)
                B.strip(a, bb, h + 0.175, h + 0.24, "trim", 0.028)
    for cu, cv in [(-W2, PV), (W2, PV), (W2, RV), (-W2, RV)]:  # square crowns
        for i in range(9):
            h = 0.44 + i * 0.24
            ubox("wall", cu, cv, 0.6 if i % 2 == 0 else 0.29,
                 0.29 if i % 2 == 0 else 0.6, h, h + 0.175)
    for v in (PV, RV):  # gable triangles with shrinking log courses
        g.triangle("wall", P(T(-W2, v), EAVE), P(T(W2, v), EAVE), P(T(0, v), RIDGE))
        for i in range(4):
            h = EAVE + 0.16 + i * 0.28; half = W2 * (RIDGE - h) / (RIDGE - EAVE)
            a, bb = S(-half, v, half, v); B.strip(a, bb, h, h + 0.15, "wall", 0.05)
    # corrugated metal roof over porch; corrugation ribs running down-slope
    for sgn in (-1, 1):
        eu = sgn * (W2 + 0.34)
        if sgn > 0:
            B.roof_quad("roof", (T(eu, -0.28), EAVE - 0.1), (T(eu, RV + 0.32), EAVE - 0.1),
                        (T(0, RV + 0.32), RIDGE + 0.05), (T(0, -0.28), RIDGE + 0.05))
        else:
            B.roof_quad("roof", (T(eu, RV + 0.32), EAVE - 0.1), (T(eu, -0.28), EAVE - 0.1),
                        (T(0, -0.28), RIDGE + 0.05), (T(0, RV + 0.32), RIDGE + 0.05))
        for i in range(4):  # corrugated sheet seams hugging the slope
            t = (i + 1) / 5; u = eu * (1 - t)
            h = (EAVE - 0.1) + (RIDGE + 0.05 - EAVE + 0.1) * t + 0.018
            B.roof_quad("accent", (T(u, -0.26), h), (T(u, RV + 0.3), h),
                        (T(u - sgn * 0.045, RV + 0.3), h + 0.026), (T(u - sgn * 0.045, -0.26), h + 0.026))
    ubox("roof", 0, RV / 2, 0.3, RV + 0.62, RIDGE + 0.0, RIDGE + 0.1)  # ridge cap
    # porch: massive corner posts, tie beam, five purlins + king posts
    for u in (-2.02, 2.02):
        c = T(u, 0.1); B.column(c[0], c[1], 0.05, 2.32, r=0.18, mat="wall", square=True)
        ubox("roof", u, 0.1, 0.58, 0.58, 0, 0.16)
    ubox("wall", 0, 0.1, 4.5, 0.36, 2.32, 2.62)  # tie beam
    front_seg = S(-2.25, -0.06, 2.25, -0.06)
    for i in range(5):
        u = -1.6 + i * 0.8
        h = RIDGE - abs(u) / W2 * (RIDGE - EAVE) - 0.16
        ubox("wall", u, PV / 2, 0.21, PV + 0.25, h - 0.20, h - 0.02)
        B.disc(front_seg[0], front_seg[1], (u + 2.25) / 4.5, 0.25, h, "trim", 0.02, seg=10)
        ubox("wall", u, 0.1, 0.18, 0.18, 2.62, h - 0.08)  # king post
    # hanging sign board centre under tie beam (blank; photo p.1)
    ubox("trim", 0.15, 0.32, 0.95, 0.05, 1.98, 2.3)
    for u in (-0.22, 0.52):
        ubox("accent", u, 0.32, 0.04, 0.04, 2.3, 2.45)
    # porch floor + step log
    ubox("wall", 0, PV / 2, 4.2, PV, 0.3, 0.44)
    ubox("wall", -1.05, -0.18, 1.5, 0.36, 0.06, 0.26)
    # five-board door left of centre, two exterior braces; NO front window
    f = faces["front"]
    B.rect(f[0], f[1], 0.255, 0.82, 0.44, 2.3, mat="wall", mullions=0)  # five-board door
    for h in (0.8, 1.95):
        a, bb = S(-1.44, PV, -0.66, PV); B.strip(a, bb, h, h + 0.16, "wall", 0.11)
    for i in range(4):  # board grooves
        ubox("accent", -1.32 + i * 0.18, PV - 0.12, 0.03, 0.03, 0.5, 2.24)
    ubox("trim", -1.62, PV - 0.1, 0.28, 0.04, 1.62, 1.92)  # notice left of door
    # wood-shuttered windows with bars, sides + rear (shutters closed)
    for name, t in [("east", 0.5), ("west", 0.5), ("rear", 0.5)]:
        seg = faces[name]
        B.rect(seg[0], seg[1], t, 0.74, 1.05, 2.05, mat="wall", mullions=0)
        n, L = B.outward(seg[0], seg[1])
        for k in (-0.24, 0.0, 0.24):
            B.rect(seg[0], seg[1], t + k / L, 0.05, 1.05, 2.05,
                   mat="accent", trim=False, mullions=0)
        B.rect(seg[0], seg[1], t, 0.74, 1.5, 1.57, mat="accent", trim=False, mullions=0)
    # stovepipe, NE corner stove (interior addendum)
    c = T(1.45, RV - 0.85); g.cylinder("accent", [c[0], 3.35, -c[1]], 0.09, 0.95, segments=10)
    g.cone("accent", [c[0], 4.26, -c[1]], 0.17, 0.15, segments=10)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Upper Nyack Snowshoe Cabin", GERS, B,
        [0.40, 0.29, 0.19, 1], [0.45, 0.44, 0.42, 1], [0.15, 0.12, 0.10, 1],
        EAVE, 4.41,
        "Manual bespoke from nomination text + Photos pp.1,3,5 viewed. NRHP dimensions 14x18ft + 6ft porch (4.27x7.32m): saddle-notched logs, square crowns, concrete chinking, log/stone-pad foundation, corrugated metal gable roof over porch, tie beam, five purlins with king posts, five-board braced door left, no front window, hanging sign, shuttered barred side/rear windows, NE stovepipe. Eave 2.6m ridge 3.9m by photo proportion (manifest area-default 6.5/9.7m rejected). FOOTPRINT MAJOR MISMATCH: Overture/OSM polygon 55x33m is ~13x too large; model at NRHP size on centroid, front south toward Nyack Creek/trail inferred and flagged. No generator, no photo textures.",
        texture="clapboard")

#!/usr/bin/env python3
"""MANUAL bespoke: Square Butte Jail (98000888), 1916.
Read Section 7 + Photos pp.1,3,5,7,9 (captions 2,4,6,8,10).
Evidence: 17'5" x 15'9" (5.31 x 4.80 m), 10'3" (3.12 m) high, locally
quarried ashlar granite/shonkonite in randomly coursed rows, 12in walls on
concrete slab, flat concrete roof (ceiling slopes 3in S->N), windows E/W/S
2'4" x 4'3" barred outside, single exterior door south 2'10" x 6'9" barred,
brick chimney from concrete pilaster between cell doors (interior).
Photos: p.1 south front - barred window west, barred door east, small brick
chimney just west of centre behind flat parapet; p.3 side window right of
centre; p.5 opposite side window left; p.7 north wall blank; p.9 interior
cell bars + brick pilaster/chimney base. No parapet ornament, no cornice.
Footprint (OSM w1245032031) 5.4 x 5.26 m vs text 5.31 x 4.80: width fits,
depth ~0.45 m over - model uses text depth centred in footprint, flagged.
Local: u east, v north, origin footprint centroid. South face v=-2.40.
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
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'1d9b595b-14aa-4aee-9adf-07f16705437a','version':1,
  'outline':[[-110.1993654,47.5182251],[-110.1994365,47.5182246],[-110.1994358,47.5181775],[-110.1993647,47.518178],[-110.1993654,47.5182251]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "98000888", "1d9b595b-14aa-4aee-9adf-07f16705437a"
W, D, H = 5.31, 4.80, 3.12          # text dimensions, metres
U0, U1, V0, V1 = -W/2, W/2, -D/2, D/2

def T(u, v): return [u, v]
def seg(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def barred(B, a, b, t, w, h0, h1):
    """Dark opening with vertical+horizontal iron bars as geometry."""
    B.poly(a, b, t, w + 0.16, [(-.5, h0-0.05), (.5, h0-0.05), (.5, h1+0.05), (-.5, h1+0.05)], "trim", 0.05)
    B.poly(a, b, t, w, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], "accent", 0.09)
    n, L = B.outward(a, b)
    for k in range(-2, 3):  # 5 vertical bars
        tt = t + k * (w / 5.5) / L
        B.poly(a, b, tt, 0.045, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], "accent", 0.11)
    for fh in (0.33, 0.66):  # 2 horizontal bars
        hh = h0 + (h1 - h0) * fh
        B.poly(a, b, t, w, [(-.5, hh - .025), (.5, hh - .025), (.5, hh + .025), (-.5, hh + .025)], "accent", 0.11)

def build():
    pts, b = footprint(GERS)
    B = Builder(pts); B.c = (0.0, 0.0); g = B.g
    faces = {"south": seg(U0, V0, U1, V0), "east": seg(U1, V0, U1, V1),
             "north": seg(U1, V1, U0, V1), "west": seg(U0, V1, U0, V0)}
    for name, (a, bb) in faces.items():
        B.wall(a, bb, H, "wall", 0, 0)
        B.strip(a, bb, 0, 0.18, "trim", 0.05)            # concrete slab edge
        B.strip(a, bb, H - 0.14, H, "wall", 0.07)        # slight parapet cap course
    # flat concrete roof slab, 3in fall to north, just below parapet top
    g.quad("roof", P(T(U0, V0), H - 0.06), P(T(U1, V0), H - 0.06),
           P(T(U1, V1), H - 0.14), P(T(U0, V1), H - 0.14), u=3, v=3, normal=[0, 1, 0])
    # south front (photo p.1): barred window west, barred door east
    s = faces["south"]
    barred(B, s[0], s[1], 0.30, 0.71, 1.05, 2.35)       # 2'4" x 4'3" window
    barred(B, s[0], s[1], 0.70, 0.86, 0.06, 2.12)       # 2'10" x 6'9" door
    # east + west windows (photos pp.3,5), offset toward south half
    e = faces["east"]; barred(B, e[0], e[1], 0.38, 0.71, 1.05, 2.35)
    w = faces["west"]; barred(B, w[0], w[1], 0.62, 0.71, 1.05, 2.35)
    # north wall blank (photo p.7)
    # brick chimney near centre, slightly west (photos pp.1,7), rebuilt 1997
    B.chimney(-0.35, 0.15, H - 0.3, H + 0.72, w=0.52, mat="accent")
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Square Butte Jail", GERS, B,
        [0.59, 0.55, 0.50, 1], [0.48, 0.47, 0.45, 1], [0.20, 0.14, 0.11, 1],
        H, H + 0.72,
        "Manual bespoke from S7+Photos pp.1,3,5,7,9 viewed. Text dims 5.31x4.80m, "
        "3.12m high ashlar granite, flat concrete roof, barred E/W/S windows, barred "
        "south door, brick chimney. OSM footprint 5.4x5.26m: depth 0.45m over text, "
        "model centred at text depth (flagged). No generator, no photo textures.",
        texture="stone")

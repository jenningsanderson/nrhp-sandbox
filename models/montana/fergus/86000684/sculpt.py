#!/usr/bin/env python3
"""MANUAL bespoke: US Post Office and Federal Building--Lewistown (86000684).
Read S7 + Photos pp.1,3,5 (captions 2,4,6). Evidence: one story, strongly
horizontal, low metal-clad hipped roof behind solid brick parapet; red brick
+ white terra cotta; symmetrical NE front, slightly projecting single-bayed
end wings + centered entry, terra-cotta quoins, Greek Ionic entry (fluted
pilasters, triangular pediment, dentils, frieze), end bays single window,
two window bays flank entry each side, narrow windows beside portico,
granite stairs w/ buttresses, rectangular gabled dormer over entry, brick
wall 26 ft first-floor to parapet top, end facades 3 bays, rear loading
platform + flat marquee on pipe columns, 3 windows each side + 3 above.
Photo p.5: terra-cotta entry panel, paired casements w/ transom, light
standing-seam hip roof above parapet. Photo p.1/3: quoins, cornice band.
FOOTPRINT FLAG: Overture polygon 27.4 x 7.9 m (rotated 45deg); length fits
7-bay front but 7.9 m depth cannot hold 3-bay end facades/workroom - ML
footprint appears truncated to front portion. Model depth 12.0 m extending
SW beyond footprint (flagged footprintMismatch), front plane on footprint
NE edge. Parapet 8.9 m = raised platform ~1.0 + 26 ft (7.92 m) per text;
hip top 10.05 m by photo. Overture height absent/class-default 9.0 close.
Local: u NW->SE along front, v SW inward; origin front centre.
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
 {'gersId':'635f621d-60fa-46b7-ab20-748b8957793d','version':1,
  'outline':[[-109.4267554,47.0653002],[-109.4268774,47.0653839],[-109.4269508,47.0653343],[-109.4268275,47.0652498],[-109.4266955,47.0651592],[-109.4266222,47.0652088],[-109.4267554,47.0653002]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86000684", "635f621d-60fa-46b7-ab20-748b8957793d"
EU = (0.7071, -0.7071); EV = (-0.7071, -0.7071); ORIGIN = (2.8, 2.8)
def T(u, v): return [ORIGIN[0] + u * EU[0] + v * EV[0], ORIGIN[1] + u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
PARAPET = 8.9; U0, U1, V1 = -13.7, 13.7, 12.0
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = tuple(T(0, 6))
    # main mass: recessed front plane v=0, ends, rear v=12
    faces = {"front": S(U0, 0, U1, 0), "se": S(U1, 0, U1, V1),
             "rear": S(U1, V1, U0, V1), "nw": S(U0, V1, U0, 0)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], PARAPET, "wall")
        B.strip(seg[0], seg[1], 0, 1.0, "trim", 0.08)          # raised platform / water table
        B.strip(seg[0], seg[1], 7.45, 7.75, "trim", 0.14)      # frieze
        B.strip(seg[0], seg[1], 7.75, 8.05, "trim", 0.24)      # cornice
        B.strip(seg[0], seg[1], 8.72, PARAPET, "trim", 0.10)    # terra-cotta coping
    # projecting end wings + entry section (v=-0.4), terra-cotta quoins
    for u0, u1 in [(-13.7, -10.1), (10.1, 13.7)]:
        seg = S(u0, -0.4, u1, -0.4); B.wall(seg[0], seg[1], PARAPET, "wall")
        for s in [S(u0, 0, u0, -0.4), S(u1, -0.4, u1, 0)]:
            B.wall(s[0], s[1], PARAPET, "wall")
        B.strip(seg[0], seg[1], 0, 1.0, "trim", 0.08)
        B.strip(seg[0], seg[1], 7.45, 8.05, "trim", 0.18)
        B.strip(seg[0], seg[1], 8.72, PARAPET, "trim", 0.10)
        B.rect(seg[0], seg[1], 0.5, 1.55, 2.3, 5.7, mullions=1)  # end bay window
        B.rect(seg[0], seg[1], 0.5, 1.55, 5.8, 6.45, mat="trim", trim=False, mullions=1)
        for uu in (u0 + 0.28, u1 - 0.28):                        # quoin blocks
            for i in range(9):
                B.rect(seg[0], seg[1], (uu - u0) / (u1 - u0), 0.55,
                       1.15 + i * 0.82, 1.55 + i * 0.82, mat="trim", trim=False, mullions=0)
    # two window bays flanking entry each side (recessed front)
    f = faces["front"]
    for u in (-8.5, -5.3, 5.3, 8.5):
        B.rect(f[0], f[1], (u - U0) / (U1 - U0), 1.55, 2.3, 5.7, mullions=1)
        B.rect(f[0], f[1], (u - U0) / (U1 - U0), 1.55, 5.8, 6.45, mat="trim", trim=False, mullions=1)
    # terra-cotta entry ensemble
    e = S(-3.7, -0.45, 3.7, -0.45)
    B.wall(e[0], e[1], 7.45, "trim")
    for s in [S(-3.7, 0, -3.7, -0.45), S(3.7, -0.45, 3.7, 0)]:
        B.wall(s[0], s[1], 7.45, "trim")
    for u in (-2.75, 2.75):                                      # narrow slit windows
        B.rect(e[0], e[1], (u + 3.7) / 7.4, 0.5, 2.6, 5.4, mullions=0)
    for u in (-1.55, 1.55):                                      # Ionic columns
        c = T(u, -0.75); B.column(c[0], c[1], 1.0, 6.55, r=0.34, mat="trim")
        c2 = T(u, -0.75); g.box("trim", [c2[0], 6.72, -c2[1]], [0.95, 0.34, 0.95],
                                 yaw=math.atan2(-EU[1], EU[0]))
    B.door(e[0], e[1], 0.5, w=1.9, h0=1.0, h1=3.9, double=True, transom=True)
    B.strip(e[0], e[1], 6.85, 7.45, "trim", 0.22)                # entablature/frieze
    for i in range(18):                                          # dentils
        B.rect(e[0], e[1], (i + 0.5) / 18, 0.18, 6.55, 6.82, mat="trim", trim=False, mullions=0)
    # triangular pediment prism
    pf, pb = -0.85, -0.2
    for v in (pf, pb):
        a, bb, c = T(-3.9, v), T(3.9, v), T(0, v)
        g.triangle("trim", P(a, 7.45), P(bb, 7.45), P(c, 8.75))
    for u0, u1 in [(-3.9, 0), (0, 3.9)]:
        B.roof_quad("trim", (T(u0, pf), 7.45 if u0 else 8.75), (T(u1, pf), 8.75 if u0 else 7.45),
                    (T(u1, pb), 8.75 if u0 else 7.45), (T(u0, pb), 7.45 if u0 else 8.75))
    # granite stairs + square buttresses
    B.steps(f[0], f[1], 0.5, w=4.6, top=1.0, n=5)
    for u in (-2.9, 2.9):
        c = T(u, -1.7); g.box("trim", [c[0], 0.55, -c[1]], [1.1, 1.1, 1.6],
                               yaw=math.atan2(-EU[1], EU[0]))
    # end facades: 3 bays each
    for name in ("nw", "se"):
        seg = faces[name]
        for v in (2.6, 6.0, 9.4):
            t = v / V1 if name == "se" else 1 - v / V1
            B.rect(seg[0], seg[1], t, 1.5, 2.3, 5.7, mullions=1)
            B.rect(seg[0], seg[1], t, 1.5, 5.8, 6.45, mat="trim", trim=False, mullions=1)
    # rear: 6 tall windows, loading platform + marquee on pipe columns
    r = faces["rear"]
    for u in (-11.5, -8.3, -5.1, 5.1, 8.3, 11.5):
        B.rect(r[0], r[1], (U1 - u) / (U1 - U0), 1.5, 2.3, 5.7, mullions=1)
    for u in (-2.2, 0, 2.2):                                     # above marquee
        B.rect(r[0], r[1], (U1 - u) / (U1 - U0), 1.3, 5.0, 6.6, mullions=1)
    B.door(r[0], r[1], 0.5, w=2.2, h0=1.0, h1=3.6, double=True, transom=False)
    c = T(0, V1 + 1.1); g.box("trim", [c[0], 0.5, -c[1]], [7.0, 1.0, 2.2],
                               yaw=math.atan2(-EU[1], EU[0]))    # loading platform
    c = T(0, V1 + 1.15); g.box("roof", [c[0], 4.35, -c[1]], [7.4, 0.16, 2.5],
                                yaw=math.atan2(-EU[1], EU[0]))   # marquee
    for u in (-3.4, -1.15, 1.15, 3.4):
        cc = T(u, V1 + 2.2); B.column(cc[0], cc[1], 0, 4.3, r=0.07, mat="accent")
    # low hip roof behind parapet + centre dormer
    eave, top, inset = 8.55, 10.05, 4.2
    a, bb, cc, d = T(-12.9, 1.7), T(12.9, 1.7), T(12.9, 10.3), T(-12.9, 10.3)
    r0, r1 = T(-12.9 + inset, 6.0), T(12.9 - inset, 6.0)
    B.roof_quad("roof", (a, eave), (bb, eave), (r1, top), (r0, top))
    B.roof_quad("roof", (cc, eave), (d, eave), (r0, top), (r1, top))
    g.triangle("roof", P(bb, eave), P(cc, eave), P(r1, top))
    g.triangle("roof", P(d, eave), P(a, eave), P(r0, top))
    c = T(0, 1.5); g.box("trim", [c[0], 8.95, -c[1]], [1.5, 1.15, 1.4],
                          yaw=math.atan2(-EU[1], EU[0]))         # dormer
    seg = S(-0.75, 0.75, 0.75, 0.75)
    g.triangle("trim", P(T(-0.85, 0.7), 9.5), P(T(0.85, 0.7), 9.5), P(T(0, 0.7), 10.05))
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "US Post Office and Federal Building--Lewistown", GERS, B,
      [0.48, 0.24, 0.19, 1], [0.62, 0.64, 0.62, 1], [0.15, 0.19, 0.23, 1], PARAPET, 10.05,
      "Manual bespoke from S7+Photos pp.1,3,5 viewed. Red brick, terra-cotta Greek Ionic entry/pediment/quoins, parapet 8.9m (platform+26ft text), low metal hip 10.05m, centre dormer, rear loading marquee. Footprint 27.4x7.9m truncated in depth; model depth 12m flagged. No generator, no photo textures.",
      texture="brick")

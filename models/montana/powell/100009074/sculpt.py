#!/usr/bin/env python3
"""MANUAL bespoke: Robworth Apartments (100009074), 625 Main St, Deer Lodge, 1919, listed 2023-06-20.
NPS Text/Photos PDFs return 'Unknown Asset' PNG placeholder (checked
2026-12-17 sequentially). Montana SHPO ArcGIS layer links a final nomination
PDF, but its download approval timed out 2026-12-17 and was NOT retried;
sculpted from Historic Montana item 3660 sign text + 3 nomination photos
viewed (facade, recessed segmental-arch entry detail, east first-floor back
porch looking north). Evidence: restrained Neoclassical, 15 units, 2 floors
+ daylight basement, tan/buff brick facade, red brick rear wall, flat roof
behind plain parapet/cornice, recessed brick panels between window bays,
10 upper + 8 lower facade windows (photo count), concrete basement with
small windows, raised central entrance with wide stair, segmental brick
arch over recessed triple door/sidelights with transoms (brown), modern
black metal entrance canopy in photo (original full-height columns + curved
entablature described in text are gone/replaced - canopy modeled as seen,
flagged), open two-story back porch on east connecting wings/foyers: white
square posts, wood deck, balustrade, porch doors to kitchens.
Footprint OSM rectangle ~23.4(E-W) x 25.1(N-S)m; facade WEST on Main St
(photo + address), porch strip inset along east edge inside footprint.
Heights by photo proportion: basement exposed 1.7m, parapet 8.5m; Overture
ML height 6.06m rejected as below 2 floors + basement + parapet (flagged).
Local: u along facade S->N, v W->E. Facade v=-11.7, rear wall v=8.2,
porch outer edge v=11.4, u[-12.5,12.5]."""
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
 {'gersId':'19f9440c-6dcd-473b-a9cf-eb05076f33ff','version':2,
  'outline':[[-112.7349697,46.3959034],[-112.7349568,46.3961299],[-112.7352485,46.3961378],[-112.7352613,46.3959113],[-112.7349697,46.3959034]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100009074", "19f9440c-6dcd-473b-a9cf-eb05076f33ff"
EU = (0.04, 1.0); EV = (1.0, -0.04)   # u ~ north, v ~ east
def T(u, v): return [u*EU[0] + v*EV[0], u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
PARAPET = 8.5
U0, U1, VF, VR, VP = -12.5, 12.5, -11.7, 8.2, 11.4
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    faces = {"west": S(U0, VF, U1, VF), "north": S(U1, VF, U1, VR),
             "east": S(U1, VR, U0, VR), "south": S(U0, VR, U0, VF)}
    for name, seg in faces.items():
        B.wall(seg[0], seg[1], PARAPET, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 1.7, "trim", 0.06)          # concrete basement
        B.strip(seg[0], seg[1], 1.7, 1.95, "trim", 0.12)       # water table
        B.strip(seg[0], seg[1], PARAPET-0.35, PARAPET, "trim", 0.16)  # cornice
        B.strip(seg[0], seg[1], PARAPET-0.62, PARAPET-0.35, "wall", 0.09)
    # flat roof slab behind parapet (incl. over porch strip at lower level)
    for (a, bb, c, d, h) in [(T(U0, VF), T(U1, VF), T(U1, VR), T(U0, VR), PARAPET-0.25)]:
        g.quad("roof", P(a, h), P(bb, h), P(c, h), P(d, h), u=6, v=6, normal=[0, 1, 0])
    f = faces["west"]
    def at(u): return (u-U0)/(U1-U0)
    # recessed panels between bays (photo): shallow wall-colour rectangles
    for i in range(5):
        uc = -10 + i*5
        B.rect(f[0], f[1], at(uc), 4.3, 2.15, 7.75, mat="wall", trim=False, mullions=0)
        for du in (-2.15, 2.15):
            B.rect(f[0], f[1], at(uc+du), 0.14, 2.15, 7.75, mat="trim", trim=False, mullions=0)
    # facade windows: 10 upper, 8 lower (centre pair replaced by entrance)
    upper = [-10.6, -8.3, -6.9, -4.2, -1.6, -0.2, 2.6, 5.6, 7.1, 10.4]
    # photo spacing is paired toward centre; use symmetric 10-bay rhythm
    upper = [-10.8, -8.6, -7.2, -4.6, -2.0, -0.6, 2.2, 5.4, 6.9, 10.6]
    lower = [-10.8, -8.6, -7.2, -4.6, 2.2, 5.4, 6.9, 10.6]
    for u in upper:
        B.rect(f[0], f[1], at(u), 1.05, 5.35, 7.15, mullions=1)
    for u in lower:
        B.rect(f[0], f[1], at(u), 1.05, 2.55, 4.35, mullions=1)
    for u in (-10.8, -7.2, -4.6, 2.2, 5.4, 6.9, 10.6):   # basement windows
        B.rect(f[0], f[1], at(u), 1.0, 0.45, 1.35, mullions=1)
    # central raised entrance: segmental arch, recessed triple door, stair, canopy
    B.arch(f[0], f[1], at(-1.3), 3.6, 1.7, 5.15, mat="wall")
    for du in (-1.15, 0, 1.15):
        B.door(f[0], f[1], at(-1.3+du), w=0.95, h0=1.78, h1=4.15,
               double=False, transom=True)
    # wide entrance stair west of facade + cheek walls
    B.steps(f[0], f[1], at(-1.3), w=3.8, top=1.7, n=6)
    for du in (-2.05, 0.45):
        c = T(-1.3+du, VF-1.15)
        g.box("trim", [c[0], 0.85, -c[1]], [2.3, 1.7, 0.3])
    # modern black metal canopy on slim posts (photo; original columns gone)
    c = T(-1.3, VF-1.5)
    g.box("accent", [c[0], 5.05, -c[1]], [3.1, 0.14, 4.6])
    for du in (-2.6, 0.0):
        for dv in (VF-2.9,):
            cc = T(-1.3+du+1.3, dv)
            g.box("accent", [cc[0], 3.35, -cc[1]], [0.14, 3.4, 0.14])
    # side elevations: regular windows inferred (unseen), basement windows
    for name in ("north", "south"):
        seg = faces[name]
        for i, v in enumerate((-8.5, -4.5, -0.5, 3.5, 6.5)):
            t = (v-VF)/(VR-VF) if name == "north" else (VR-v)/(VR-VF)
            B.rect(seg[0], seg[1], t, 1.0, 5.35, 7.15, mullions=1)
            B.rect(seg[0], seg[1], t, 1.0, 2.55, 4.35, mullions=1)
            B.rect(seg[0], seg[1], t, 0.95, 0.45, 1.35, mullions=1)
    # east rear wall (red brick in porch photo; single wall material, flagged):
    # porch doors + windows both floors
    e = faces["east"]
    for u in (-9.5, -4.8, 0.0, 4.8, 9.5):
        B.door(e[0], e[1], (U1-u)/(U1-U0), w=1.0, h0=1.95, h1=4.15, transom=False)
        B.door(e[0], e[1], (U1-u)/(U1-U0), w=1.0, h0=4.95, h1=7.15, transom=False)
    for u in (-7.1, -2.4, 2.4, 7.1):
        B.rect(e[0], e[1], (U1-u)/(U1-U0), 0.95, 2.7, 4.1, mullions=0)
        B.rect(e[0], e[1], (U1-u)/(U1-U0), 0.95, 5.7, 7.1, mullions=0)
    # two-story open back porch: decks, white square posts, balustrades, shed roof
    for deck_h in (1.85, 4.85):
        a, bb = T(U0+0.3, VR), T(U1-0.3, VP)
        g.box("roof", [(a[0]+bb[0])/2, deck_h, -(a[1]+bb[1])/2],
              [VP-VR, 0.18, U1-U0-0.6])
        # balustrade: top rail + balusters along outer edge
        rail = S(U0+0.3, VP, U1-0.3, VP)
        B.strip(rail[0], rail[1], deck_h+0.85, deck_h+0.98, "trim", 0.0)
        for i in range(61):
            u = U0+0.5 + i*(U1-U0-1.0)/60
            c = T(u, VP)
            g.box("trim", [c[0], deck_h+0.45, -c[1]], [0.06, 0.8, 0.06])
    for i in range(9):   # posts both levels
        u = U0+0.6 + i*(U1-U0-1.2)/8
        c = T(u, VP-0.15)
        g.box("trim", [c[0], 1.85+1.5, -c[1]], [0.24, 3.0, 0.24])
        g.box("trim", [c[0], 4.85+1.45, -c[1]], [0.24, 2.9, 0.24])
    # porch shed roof sloping down east from parapet
    B.roof_quad("roof", (T(U0+0.2, VP+0.25), 7.55), (T(U1-0.2, VP+0.25), 7.55),
                (T(U1-0.2, VR-0.2), 8.25), (T(U0+0.2, VR-0.2), 8.25))
    # chimney stacks (inferred, flat roof)
    for u, v in [(-8, 2), (7, -4)]:
        c = T(u, v); g.box("wall", [c[0], PARAPET+0.35, -c[1]], [0.9, 1.3, 0.9])
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Robworth Apartments", GERS, B,
      [0.72, 0.55, 0.36, 1], [0.30, 0.29, 0.28, 1], [0.16, 0.18, 0.22, 1],
      PARAPET, PARAPET+1.0,
      "Manual bespoke from Historic Montana item 3660 sign text + 3 nomination photos viewed; NPS Text/Photos PDFs are Unknown-Asset placeholders and SHPO nomination PDF download approval timed out (not retried) - no nomination text read, flagged. 1919 Neoclassical buff-brick apartments, 2 floors + daylight basement, flat roof/parapet 8.5m by photo proportion (Overture ML 6.06m rejected), recessed facade panels, 10 upper/8 lower windows, segmental-arch recessed triple-door entry with modern canopy as photographed (original columns/entablature gone), two-story open east back porch with white posts/balustrade inside OSM footprint. No generator, no photo textures.",
      texture="brick")

#!/usr/bin/env python3
"""MANUAL bespoke: Charles Lundwall Building (00001611), Bozeman, 1905+.
Read S7 (detailed front/rear elevations) + Photos pp.1,3,5,15
(captions 2,4,6,16; interiors pp.7-13 viewed, not modeled).
Evidence: attached two-part masonry commercial block, Early 20th C.
Commercial, 123-25 W. Main St, abutted east and west; original
24x50 ft two-storey brick (1905), ~45 ft rear addition by 1912, 16 ft
rear addition by 1927, concrete garage addition to alley. Front
(south): four-bay refurbished storefront, masonry piers, wooden
storefront cornice + masonry bulkhead, matching wood/glass recessed
doors west (main floor) and east (upper stair) flanking two central
plate-glass windows, restored clerestory above storefront, roll-up
striped canvas awning, projecting sign centre. Three-bay second story
over full-width sandstone sill course: large central transomed fixed
window flanked by smaller 1/2 double-hung, masonry flat-arch lintels.
Corbelled cornice/parapet: terra-cotta chain, spiral + egg-and-dart
bands, two white brick diamonds in bands, twelve courses orange brick
with larger central white diamond, more terra-cotta rows, brick coping
+ parapet cap. Creamy gold brick, three white diamond patterns total.
Rear (north): concrete-framed garage addition, two garage openings
(now overhead door + access door/stoop), poured concrete framing,
metal railing on flat roof, upper rear apartment expanded over garage
roof with divided-light French doors + casements (rooftop garden).
FOOTPRINT: 6.66 x 42.64 m rectangle; width vs original 24 ft (7.32 m)
slightly narrow (party walls), depth exceeds 50+45+16 ft (33.8 m) --
garage-to-alley segment absorbs the difference. Two-storey front
block modeled 29 m deep (50+45 ft), one-storey garage rear 13.6 m.
Height: Overture area-default 5.0 m impossible; parapet 8.0 m by
front-photo proportion (facade ~as tall as wide), flagged.
Tall building in pp.1,15 is Baxter Hotel, NOT modeled.
Plan x=east y=north, footprint centroid origin; front = south edge.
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
from manual_lib import footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'c9a5dfed-a776-420a-9abe-88acf0a486dd','version':1,
  'outline':[[-111.0395444,45.6794188],[-111.0394588,45.6794186],[-111.0394575,45.6798043],[-111.0395431,45.6798045],[-111.0395444,45.6794188]]},
]
footprints.use(FOOTPRINTS)
from manual_common import Builder

REF, GERS = "00001611", "c9a5dfed-a776-420a-9abe-88acf0a486dd"
PARAPET = 8.0
GARAGE_H = 4.3

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    SW, SE, NE, NW = pts[0], pts[1], pts[2], pts[3]
    C = [0.0, 0.0]
    # split depth: front 2-storey block y[-21.3, 7.7], garage y[7.7, 21.3]
    f = 29.0 / 42.64
    MW = [SW[0] + (NW[0] - SW[0]) * f, SW[1] + (NW[1] - SW[1]) * f]
    ME = [SE[0] + (NE[0] - SE[0]) * f, SE[1] + (NE[1] - SE[1]) * f]
    south, north = (SW, SE), (NE, NW)
    # front block walls (sides party walls, plain)
    B.wall(SW, SE, PARAPET, "wall", 0, 0, C)
    B.wall(SE, ME, PARAPET, "wall", 0, 0, C)
    B.wall(MW, SW, PARAPET, "wall", 0, 0, C)
    B.wall(ME, MW, PARAPET, "wall", 0, 0, C)      # upper rear wall over garage
    B.roof_slab([SW, SE, ME, MW], 7.72, "roof")
    # garage walls
    B.wall(ME, NE, GARAGE_H, "wall", 0, 0, C)
    B.wall(NW, MW, GARAGE_H, "wall", 0, 0, C)
    B.wall(NE, NW, GARAGE_H, "wall", 0, 0, C)
    B.roof_slab([MW, ME, NE, NW], GARAGE_H - 0.12, "roof")
    B.strip(NE, NW, GARAGE_H - 0.35, GARAGE_H, "trim", 0.10, C)  # concrete parapet frame
    # sparse side windows, upper rear of front block (inferred, party walls)
    for a, b in [(SE, ME), (MW, SW)]:
        for t in (0.78, 0.92):
            B.window(a, b, t, 0.9, 4.7, 6.3, ref=C)
    # ---- front facade (south) ----
    # masonry piers at edges
    for t in (0.045, 0.955):
        B.rect(SW, SE, t, 0.62, 0.1, 4.15, "wall", 0.10, C)
    # recessed doors flanking two central plate windows
    B.door(SW, SE, 0.17, w=0.98, h0=0.10, h1=2.92, ref=C)
    B.door(SW, SE, 0.83, w=0.98, h0=0.10, h1=2.92, ref=C)
    for t in (0.385, 0.615):
        B.window(SW, SE, t, 1.42, 0.62, 3.02, mullions=0, ref=C)
        B.rect(SW, SE, t, 1.42, 0.12, 0.68, "roof", 0.07, C)   # wood bulkhead panels
    # clerestory band above storefront
    B.strip(SW, SE, 3.12, 3.78, "accent", 0.07, C)
    for i in range(7):
        B.rect(SW, SE, 0.08 + i * 0.14, 0.12, 3.12, 3.78, "roof", 0.10, C)
    # wooden storefront cornice shelf + canvas awning
    B.strip(SW, SE, 3.86, 4.08, "roof", 0.26, C)
    n_s, L_s = B.outward(SW, SE, C)
    g.quad("accent", P([SW[0] + n_s[0] * 0.1, SW[1] + n_s[1] * 0.1], 3.55),
           P([SE[0] + n_s[0] * 0.1, SE[1] + n_s[1] * 0.1], 3.55),
           P([SE[0] + n_s[0] * 0.95, SE[1] + n_s[1] * 0.95], 3.12),
           P([SW[0] + n_s[0] * 0.95, SW[1] + n_s[1] * 0.95], 3.12), u=6, v=1)
    # projecting sign, centre above storefront (photo p.3)
    sc = [(SW[0] + SE[0]) / 2 + n_s[0] * 0.75, (SW[1] + SE[1]) / 2 + n_s[1] * 0.75]
    g.box("accent", [sc[0], 4.55, -sc[1]], [0.12, 1.15, 1.1])
    # sandstone sill course, full width
    B.strip(SW, SE, 4.18, 4.40, "trim", 0.14, C)
    # three-bay second story
    B.window(SW, SE, 0.50, 1.55, 4.48, 6.32, mullions=1, transom=True, ref=C)
    for t in (0.17, 0.83):
        B.window(SW, SE, t, 1.02, 4.48, 6.32, mullions=0, transom=True, ref=C)
    for t, w in [(0.17, 1.3), (0.50, 1.85), (0.83, 1.3)]:      # flat-arch lintels
        B.rect(SW, SE, t, w, 6.36, 6.52, "trim", 0.08, C)
    # corbelled cornice: terra-cotta bands (trim) + orange brick (wall)
    for h0, h1, mat, off in [(6.48, 6.66, "trim", 0.10), (6.66, 6.92, "trim", 0.16),
                             (6.92, 7.62, "wall", 0.12), (7.62, 7.82, "trim", 0.18),
                             (7.82, PARAPET, "trim", 0.10)]:
        B.strip(SW, SE, h0, h1, mat, off, C)
    # three white diamonds: large centre, two small flanking in bands
    B.disc(SW, SE, 0.50, 1.30, 7.27, "trim", 0.16, seg=4, ref=C)
    for t in (0.24, 0.76):
        B.disc(SW, SE, t, 0.80, 6.95, "trim", 0.19, seg=4, ref=C)
    # ---- upper rear wall over garage roof: French doors + casements ----
    B.door(ME, MW, 0.50, w=1.7, h0=GARAGE_H, h1=6.45, ref=C, transom_h=0.35)
    for t in (0.16, 0.84):
        B.window(ME, MW, t, 1.15, 4.65, 6.45, mullions=1, ref=C)
    B.strip(ME, MW, 6.55, 6.80, "trim", 0.12, C)
    # terrace railing on garage roof (photo p.5)
    for a, b in [(ME, NE), (NE, NW), (NW, MW)]:
        n_f, L_f = B.outward(a, b, C)
        ia = [a[0] - n_f[0] * 0.35, a[1] - n_f[1] * 0.35]
        ib = [b[0] - n_f[0] * 0.35, b[1] - n_f[1] * 0.35]
        B.strip(ia, ib, GARAGE_H + 0.82, GARAGE_H + 0.92, "accent", 0.0, C)
        n_posts = max(2, int(L_f / 1.4))
        for i in range(n_posts + 1):
            t = i / n_posts
            px = ia[0] + (ib[0] - ia[0]) * t; py = ia[1] + (ib[1] - ia[1]) * t
            g.box("accent", [px, GARAGE_H + 0.42, -py], [0.06, 0.85, 0.06])
    # ---- rear garage elevation (north, photo p.5) ----
    B.rect(NE, NW, 0.42, 3.3, 0.10, 3.25, "accent", 0.07, C)    # overhead door
    for i in range(5):
        B.rect(NE, NW, 0.42, 3.3, 0.65 + i * 0.58, 0.72 + i * 0.58, "trim", 0.10, C)
    B.door(NE, NW, 0.82, w=1.0, h0=0.35, h1=2.75, ref=C)        # access door
    B.steps(NE, NW, 0.82, w=1.5, top=0.35, nsteps=2, ref=C)
    B.rect(NE, NW, 0.50, 2.6, 3.55, 4.05, "trim", 0.08, C)      # sign panel
    for t in (0.06, 0.94):                                      # concrete frame piers
        B.rect(NE, NW, t, 0.55, 0.1, GARAGE_H, "trim", 0.09, C)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Lundwall, Charles, Building", GERS, B,
                [0.76, 0.62, 0.42, 1], [0.40, 0.38, 0.36, 1], [0.20, 0.22, 0.24, 1],
                7.82, PARAPET,
                "Manual bespoke from S7+Photos pp.1,3,5,15 viewed. Creamy gold brick, "
                "4-bay wood storefront + clerestory + awning, 3-bay upper over sandstone sill "
                "course, corbelled terra-cotta cornice with 3 white diamonds, parapet 8.0m by "
                "photo (Overture default 5.0m rejected), 29m 2-storey block + 13.6m concrete "
                "garage rear with terrace railing + French doors. No generator, no photo textures.",
                texture="brick")

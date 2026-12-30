#!/usr/bin/env python3
"""MANUAL bespoke: St. Wenceslaus Catholic Church (14000221), Danvers, 1916.
Photos PDF is NPS not-digitized placeholder; nomination Text PDF embeds
photos pp.24,31-40 (south p.36, east p.39, west p.37, north p.38,
east door/cellar p.35/40) - viewed. Section 7: single-story white
clapboard vernacular Gothic/Craftsman church, concrete foundation, south
facade 3-bay with c.1952 centred gable-roofed entry/vestibule flanked by
pointed-arch-transom 1/1 windows (west boarded), 5-light circular window
high in gable, stickwork vergeboard, paired panel doors south, vestibule
west 1/1 window, east 9-light/1-panel door, concrete steps; steeple on
ridgeline behind entrance: square louvered belfry on flared base, tall
pyramidal spire with flared eaves, silver cross; east/west 4 Gothic-head
1/1 windows each, gold-tinted glass; east small white-painted brick
chimney between 3rd/4th windows, north-end east door with bracketed shed
overhang + clapboard cellar-stair extension; north 2 rectangular 1/1
windows near corners. Wood shingle roof (photos: weathered tan shingles).
Contributing outhouse NE not modeled (separate building).
FOOTPRINT: ML rectangle 7.62 x 16.56m long N-S; model nave y -5.6..8.28
+ narrower vestibule y -8.28..-5.6 (footprint overstates vestibule
corners - flagged); east cellar extension protrudes ~1.2m beyond
footprint east edge (photo) - flagged. Heights by photo proportion:
eave 4.3m, ridge 7.5m, spire 11.8m, cross 12.7m; Overture ML height
3.54m rejected as too low for nave walls (flagged).
Plan: x east, y north (south facade at y=-8.28), centroid origin.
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
 {'gersId':'51b4388a-3eee-4d19-80c1-fbefb4ee7719','version':4,
  'outline':[[-109.7169375,47.2244658],[-109.717034,47.2244645],[-109.7170297,47.224316],[-109.7169332,47.2243173],[-109.7169375,47.2244658]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "14000221", "51b4388a-3eee-4d19-80c1-fbefb4ee7719"
EAVE, RIDGE, SPIRE, CROSS = 4.3, 7.5, 12.4, 13.3
HX = 3.81            # half width (footprint)
NY0, NY1 = -5.6, 8.28   # nave south/north walls
VY0 = -8.28          # vestibule south wall
VX = 1.95            # vestibule half width

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    south = ([-HX, NY0], [HX, NY0]); north = ([HX, NY1], [-HX, NY1])
    east = ([HX, NY0], [HX, NY1]); west = ([-HX, NY1], [-HX, NY0])
    for seg in (south, north, east, west):
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.45, "trim", 0.05)       # concrete foundation
        B.strip(seg[0], seg[1], EAVE-0.18, EAVE, "trim", 0.08)  # eave trim
    # nave gable roof, ridge N-S, shingle; gable triangles white clapboard
    B.gable(-HX, HX, NY0, NY1, EAVE, RIDGE, axis="y", mat="roof", over=0.38, gable_mat="wall")
    # stickwork vergeboard suggestion: trim strips up south rake + apex motif
    for sgn in (-1, 1):
        a = [sgn*HX, NY0-0.05]; bb = [0, NY0-0.05]
        # sloped strip as thin quad in vertical plane
        g.quad("trim", P(a, EAVE), P(bb, RIDGE-0.05), P(bb, RIDGE-0.38), P(a, EAVE-0.33),
               u=2, v=0.3, normal=[0, 0, 1])
    B.disc(south[0], south[1], 0.5, 0.95, 6.15, mat="accent", ring=True)  # 5-light circular window
    # south flanking lancet windows (west boarded white in photo)
    B.gothic(south[0], south[1], 0.16, 0.85, 1.35, 3.85, mat="trim")
    B.gothic(south[0], south[1], 0.84, 0.85, 1.35, 3.85, mat="accent")
    # --- vestibule (c.1952) ---
    v_s = ([-VX, VY0], [VX, VY0]); v_e = ([VX, VY0], [VX, NY0]); v_w = ([-VX, NY0], [-VX, VY0])
    for seg in (v_s, v_e, v_w):
        B.wall(seg[0], seg[1], 3.05, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.45, "trim", 0.05)
    B.gable(-VX, VX, VY0, NY0+0.1, 3.05, 4.85, axis="y", mat="roof", over=0.3, gable_mat="wall")
    B.door(v_s[0], v_s[1], 0.5, w=1.7, h0=0.55, h1=2.75, double=True, transom=False)
    B.poly(v_s[0], v_s[1], 0.5, 1.62, [(-.5,0.6),(.5,0.6),(.5,2.7),(-.5,2.7)], "trim", 0.095)  # white panel doors (photo)
    B.poly(v_s[0], v_s[1], 0.5, 0.06, [(-.5,0.6),(.5,0.6),(.5,2.7),(-.5,2.7)], "accent", 0.105)
    B.steps(v_s[0], v_s[1], 0.5, w=2.6, top=0.55, n=3)
    B.rect(v_w[0], v_w[1], 0.5, 0.8, 1.35, 2.75, mullions=0)          # west 1/1
    B.door(v_e[0], v_e[1], 0.5, w=0.95, h0=0.55, h1=2.65, transom=False)  # east 9-light door
    B.steps(v_e[0], v_e[1], 0.5, w=1.4, top=0.55, n=3)
    # --- east & west: 4 Gothic-head windows grouped centrally ---
    for seg in (east, west):
        for t in (0.30, 0.47, 0.64, 0.81):
            B.gothic(seg[0], seg[1], t, 0.8, 1.55, 3.75)
    # north: 2 rectangular 1/1 near corners (west boarded)
    B.rect(north[0], north[1], 0.14, 0.85, 1.7, 3.4, mullions=0)
    B.rect(north[0], north[1], 0.86, 0.85, 1.7, 3.4, mat="trim", mullions=0)
    # east white brick chimney between 3rd/4th windows, through roof slope
    B.chimney(HX-0.15, 4.35, EAVE-0.4, 6.15, w=0.55, mat="wall")
    g.cylinder("accent", [HX-0.15, 6.15, -4.35], 0.09, 0.55, segments=8)
    # east north-end door + bracketed shed overhang + cellar stair extension
    B.door(east[0], east[1], 0.955, w=0.9, h0=0.55, h1=2.6, transom=False)
    B.steps(east[0], east[1], 0.955, w=1.3, top=0.55, n=3)
    g.quad("roof", P([HX, 6.9], 3.35), P([HX, 8.28], 3.35), P([HX+1.05, 8.28], 2.95),
           P([HX+1.05, 6.9], 2.95), u=1, v=1)
    # cellar extension: sloped-roof box against east wall, south of door
    cx0, cx1, cy0, cy1 = HX, HX+1.15, 4.9, 6.85
    for seg in (([cx1, cy0], [cx1, cy1]), ([cx1, cy1], [cx0, cy1]), ([cx0, cy0], [cx1, cy0])):
        B.wall(seg[0], seg[1], 1.55, "wall", 0, 0)
    g.quad("roof", P([cx0, cy0], 2.85), P([cx0, cy1], 2.85), P([cx1+0.15, cy1], 1.6),
           P([cx1+0.15, cy0], 1.6), u=1, v=1)
    B.door([cx1, cy0], [cx1, cy1], 0.72, w=0.8, h0=0.1, h1=1.5, transom=False)
    # --- steeple on ridge just behind south gable ---
    sy = -4.35   # belfry centre y
    # flared base (mansard-like frustum) from ridge
    B.mansard_rect(-1.05, 1.05, sy-1.05, sy+1.05, RIDGE-1.15, RIDGE+0.55, 0.38, mat="wall")
    # square louvered belfry
    bw = 0.72
    bfaces = [([-bw, sy-bw], [bw, sy-bw]), ([bw, sy-bw], [bw, sy+bw]),
              ([bw, sy+bw], [-bw, sy+bw]), ([-bw, sy+bw], [-bw, sy-bw])]
    for seg in bfaces:
        B.wall(seg[0], seg[1], 10.35, "wall", RIDGE+0.4, 0)
        B.gothic(seg[0], seg[1], 0.5, 0.72, 8.9, 10.2, mat="accent")  # louvered lancet
    # flared eave cap + pyramidal shingle spire (4 triangles)
    B.box("trim", -1.12, 1.12, sy-1.12, sy+1.12, 10.3, 10.52)
    corners = [(-0.95, sy-0.95), (0.95, sy-0.95), (0.95, sy+0.95), (-0.95, sy+0.95)]
    for i in range(4):
        a, bb = corners[i], corners[(i+1) % 4]
        g.triangle("roof", P(list(a), 10.5), P(list(bb), 10.5), P([0, sy], SPIRE))
    # silver cross
    g.box("trim", [0, (SPIRE+CROSS)/2, -sy], [0.09, CROSS-SPIRE, 0.09])
    g.box("trim", [0, CROSS-0.28, -sy], [0.62, 0.09, 0.09])
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "St. Wenceslaus Catholic Church", GERS, B,
        [0.94, 0.93, 0.90, 1], [0.72, 0.60, 0.44, 1], [0.20, 0.22, 0.20, 1],
        EAVE, CROSS,
        "Manual bespoke from Section 7 + Text-PDF photos pp.31-40 viewed (Photos PDF is NPS placeholder). "
        "White clapboard nave, tan wood-shingle gable roof, c.1952 vestibule, circular gable window, "
        "stickwork vergeboard, 4 lancet windows each side, louvered belfry on flared base with pyramidal "
        "spire and cross; eave 4.3m/ridge 7.5m/spire 12.4m/cross 13.3m by photo proportion (Overture ML "
        "3.54m rejected, flagged). ML footprint rectangle overstates vestibule corners; east cellar "
        "extension protrudes beyond footprint - flagged. Outhouse not modeled. No generator, no photo textures.",
        texture="clapboard")

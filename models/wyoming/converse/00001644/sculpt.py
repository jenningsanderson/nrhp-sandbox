#!/usr/bin/env python3
"""1903 3-storey wood-frame Late Victorian house, SW corner E Center/Fifth; cross-gabled steep roof, front (north) gable + west gable, pedimented dormers E/W, partially enclosed wraparound porch N/E with half-hip roof, diamond rail, tapered columns, pediment over north entry; 2-storey canted bay east; triple gable windows, 1/1 sash, stained-glass transom; 2 corbeled red-brick chimneys. Photos viewed. Named footprint accepted.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage 5 fix round (judge stage 3 HELD mean 2.8): half-hip porch, tapered square
columns, diamond rail, dentil entablature, entry pediment, enclosed east porch,
canted bay cap, rear porch, west stair, gable returns/apex braces/rafter tails,
imbricated gable strips, red-brick chimneys, stone foundation."""
FOOTPRINTS=[{'gersId': '4437145c-2cc8-4ee1-80e9-d168111b88a2', 'version': 3, 'outline': [[-105.3815346, 42.7593053], [-105.3817304, 42.7593034], [-105.3817331, 42.7591143], [-105.3815346, 42.7591143], [-105.3815346, 42.7593053]]}]
import math, sys
from pathlib import Path
REF = '00001644'; NAME = 'Morton Mansion'
GERS = '4437145c-2cc8-4ee1-80e9-d168111b88a2'
ANG = 0; EAVE = 7.8; TOTAL = 11.2
WALL = [0.82, 0.78, 0.68, 1]; ROOF = [0.3, 0.27, 0.25, 1]
ACCENT = [0.29, 0.15, 0.12, 1]  # red brick; also darkens openings
TEXTURE = 'wood'
ANCHOR = (-105.3816332, 42.7592093)
WKB = '01030000000100000005000000b75219106b585ac0f99683ea30614540e5f857456e585ac0ed5e93da306145403f13ab506e585ac085364aa82a614540b75219106b585ac085364aa82a614540b75219106b585ac0f99683ea30614540'
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)
def new_sculptor():
    return UVSculptor(PTS, T, _th, gable_panel_step=2.4)
def massing(s):
    s.walls(-7.0,5.5,-9.0,7.5,0,EAVE)
    s.roof_gable(-7.0,5.5,-9.0,7.5,EAVE,TOTAL,axis="v",over=0.45)
    s.walls(-7.0,1.0,-3.0,5.0,0,EAVE)
    s.roof_gable(-7.0,1.0,-3.0,5.0,EAVE,10.6,axis="u",over=0.45)
    s.box(-7.0,8.0,7.5,10.4,0,0.35,"roof")   # porch deck / stone base
    s.box(5.5,8.0,-2.0,10.4,0,0.35,"roof")
    s.walls(5.5,8.0,-2.0,3.2,0,3.15,sides="E")  # enclosed east porch section
    s.walls(5.5,8.0,3.2,3.2,0,3.15,sides="S")

def openings(s):
    north=((-7.0,7.5),(5.5,7.5))
    s.win(north,0.52,1.15,0.35,2.75,"door")
    s.win(north,0.22,1.7,0.9,2.75); s.win(north,0.22,1.7,2.82,3.3,mat="roof")  # stained-glass transom band
    s.win(north,0.82,1.0,0.9,2.9)
    s.win(north,0.30,1.0,3.9,6.1); s.win(north,0.72,1.0,3.9,6.1)
    for t in (0.38,0.52,0.66): s.win(north,t,0.72,8.15,9.75)
    east=((5.5,7.5),(5.5,-9.0))
    for t in (0.18,0.72,0.88):
        s.win(east,t,1.0,0.9,2.9); s.win(east,t,1.0,3.9,6.1)
    s.prism([(5.5,2.6),(7.3,1.8),(7.3,-0.6),(5.5,-1.4)],0,6.4,"wall")
    s.win(((7.3,1.8),(7.3,-0.6)),0.5,1.0,0.9,2.9); s.win(((7.3,1.8),(7.3,-0.6)),0.5,1.0,3.9,6.1)
    s.win(((5.5,2.6),(7.3,1.8)),0.5,0.8,3.9,6.1); s.win(((7.3,-0.6),(5.5,-1.4)),0.5,0.8,3.9,6.1)
    s.win(((5.5,2.6),(7.3,1.8)),0.5,0.8,0.9,2.9); s.win(((7.3,-0.6),(5.5,-1.4)),0.5,0.8,0.9,2.9)
    enc=((8.0,3.2),(8.0,-2.0))
    s.win(enc,0.28,0.95,1.0,2.7); s.win(enc,0.72,0.95,1.0,2.7)  # enclosed-porch windows
    west=((-7.0,-9.0),(-7.0,7.5))
    for t in (0.18,0.42,0.78):
        s.win(west,t,1.0,0.9,2.9); s.win(west,t,1.0,3.9,6.1)
    for t in (0.40,0.52,0.64): s.win(west,t,0.72,8.15,9.55)
    south=((5.5,-9.0),(-7.0,-9.0))
    s.win(south,0.35,1.05,0.35,2.6,"door")
    for t in (0.15,0.62,0.85):
        s.win(south,t,1.0,0.9,2.9); s.win(south,t,1.0,3.9,6.1)
    for t in (0.42,0.56,0.70): s.win(south,t,0.72,8.15,9.75)
    s.dormer(4.9,4.9,"E",6.8,w=2.4,h=2.0,depth=1.8)
    s.dormer(-6.1,-6.0,"W",6.8,w=2.2,h=1.9,depth=1.7)
    s.steps(north,0.52,w=2.2,top=0.35,n=3)

def _quad(s, pts, mat="roof"):
    # pts: [(u, v, h)] x4, plan coords via T
    s.B.roof_quad(mat, *[(s.T(u, v), h) for u, v, h in pts])

def _tri(s, pts, mat="trim"):
    s.B.g.triangle(mat, *[P(s.T(u, v), h) for u, v, h in pts])

def _tapered_column(s, u, v):
    # square pier + tapered square shaft (3 stacked steps) + capital
    s.box(u-0.21, u+0.21, v-0.21, v+0.21, 0.35, 1.0, "trim")
    for h0, h1, w in ((1.0, 1.65, 0.17), (1.65, 2.3, 0.15), (2.3, 2.82, 0.13)):
        s.box(u-w, u+w, v-w, v+w, h0, h1, "trim")
    s.box(u-0.2, u+0.2, v-0.2, v+0.2, 2.82, 2.95, "trim")

def _diamond_rail(s, a, b):
    # top/bottom rails + X cross-bracing (diamond pattern) between columns
    L = math.hypot(b[0]-a[0], b[1]-a[1])
    for h0, h1 in ((0.45, 0.58), (1.18, 1.32)):
        s.B.poly(s.T(*a), s.T(*b), 0.5, L,
                 [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], "trim", 0.03)
    for lo, hi in ((0.58, 1.18), (1.18, 0.58)):
        s.B.poly(s.T(*a), s.T(*b), 0.5, L,
                 [(-.5, lo), (.5, hi), (.5, hi+0.09), (-.5, lo+0.09)], "trim", 0.03)

def details(s):
    # --- half-hip porch roofs (north strip + east strip, hipped ends) ---
    _quad(s, [(-7.15, 10.55, 3.12), (8.15, 10.55, 3.12), (6.7, 7.45, 4.05), (-5.7, 7.45, 4.05)])
    _tri(s, [(-7.15, 10.55, 3.12), (-7.15, 7.45, 3.12), (-5.7, 7.45, 4.05)], "roof")
    _quad(s, [(8.15, -2.15, 3.12), (8.15, 10.55, 3.12), (5.45, 9.1, 4.05), (5.45, -0.7, 4.05)])
    _tri(s, [(8.15, -2.15, 3.12), (5.45, -2.15, 3.12), (5.45, -0.7, 4.05)], "roof")
    # --- dentil entablature along porch edge ---
    s.box(-7.1, 8.1, 10.28, 10.52, 2.82, 3.14, "trim")
    s.box(7.88, 8.12, -2.1, 10.52, 2.82, 3.14, "trim")
    u = -6.9
    while u < 8.0:
        s.box(u, u+0.16, 10.34, 10.56, 2.64, 2.82, "trim"); u += 0.42
    v = -1.9
    while v < 10.3:
        s.box(7.94, 8.16, v, v+0.16, 2.64, 2.82, "trim"); v += 0.42
    # --- tapered square columns + diamond rail ---
    north_cols = (-6.8, -4.2, -1.6, 1.0, 3.6, 6.2, 7.8)
    for u in north_cols: _tapered_column(s, u, 10.15)
    for a, b in zip(north_cols, north_cols[1:]):
        if b - a > 1.8: _diamond_rail(s, (a+0.22, 10.15), (b-0.22, 10.15))
    east_cols = (3.5, 6.7, 10.15)
    for v in east_cols[:2]: _tapered_column(s, 7.8, v)
    for a, b in zip(east_cols, east_cols[1:]):
        _diamond_rail(s, (7.8, a+0.22), (7.8, b-0.22))
    # --- triangular pediment over north entry ---
    _tri(s, [(-2.0, 10.58, 3.14), (1.4, 10.58, 3.14), (-0.3, 10.58, 4.3)], "trim")
    _quad(s, [(-2.0, 10.58, 3.14), (-0.3, 10.58, 4.3), (-0.3, 7.6, 4.3), (-2.0, 7.6, 3.6)])
    _quad(s, [(1.4, 10.58, 3.14), (1.4, 7.6, 3.6), (-0.3, 7.6, 4.3), (-0.3, 10.58, 4.3)])
    s.box(-0.75, 0.15, 10.56, 10.62, 3.42, 3.78, "accent")  # house-number plaque block
    # --- canted bay hip cap ---
    _quad(s, [(7.35, 1.85, 6.4), (7.35, -0.65, 6.4), (5.5, -0.7, 7.15), (5.5, 1.9, 7.15)])
    _tri(s, [(5.5, 2.65, 6.4), (7.35, 1.85, 6.4), (5.5, 1.9, 7.15)], "roof")
    _tri(s, [(7.35, -0.65, 6.4), (5.5, -1.45, 6.4), (5.5, -0.7, 7.15)], "roof")
    s.band(5.5, 7.3, -1.4, 2.6, 3.35, 3.52, "trim", 0.04)
    # --- rear (south) half-hip porch ---
    _quad(s, [(-0.7, -10.5, 3.0), (2.9, -10.5, 3.0), (2.2, -8.95, 3.75), (0.0, -8.95, 3.75)])
    _tri(s, [(-0.7, -10.5, 3.0), (-0.7, -8.95, 3.0), (0.0, -8.95, 3.75)], "roof")
    _tri(s, [(2.9, -8.95, 3.0), (2.9, -10.5, 3.0), (2.2, -8.95, 3.75)], "roof")
    s.box(-0.7, 2.9, -10.5, -8.95, 0, 0.32, "roof")
    for u in (-0.45, 2.65): _tapered_column(s, u, -10.25)
    _diamond_rail(s, (-0.45, -10.25), (0.35, -10.25))
    _diamond_rail(s, (1.9, -10.25), (2.65, -10.25))
    s.steps(((2.9, -9.0), (-0.7, -9.0)), 0.5, w=1.6, top=0.32, n=2)
    # --- west exterior stair to third-storey entry (pipe posts + rail) ---
    for i in range(15):
        v = 6.4 - i * 0.34; h = 0.4 + i * 0.4
        s.box(-8.05, -7.12, v-0.36, v, h-0.14, h, "trim")
    s.box(-8.05, -7.05, 0.9, 1.85, 5.95, 6.12, "trim")  # landing
    s.win(((-7.0, 2.2), (-7.0, -0.2)), 0.42, 0.95, 6.12, 8.05, "door")
    s.B.poly(s.T(-8.02, 6.55), s.T(-8.02, 1.5), 0.5, 5.05,
             [(-.5, 1.25), (.5, 6.95), (.5, 7.05), (-.5, 1.35)], "trim", 0.02)
    for v, h in ((6.3, 0.55), (4.6, 2.5), (2.9, 4.45), (1.6, 5.95)):
        s.column(-7.95, v, 0, h, r=0.045, mat="accent")
    # --- gable cornice returns, apex braces, rafter tails ---
    for u in (-7.0, 5.5):
        s.box(u-0.14, u+0.14, 6.55, 7.68, 7.48, 7.82, "trim")
        s.box(u-0.14, u+0.14, -9.68, -8.55, 7.48, 7.82, "trim")
    for v in (-3.0, 5.0):
        s.box(-7.18, -6.05, v-0.14, v+0.14, 7.48, 7.82, "trim")
    for v_face, sgn in ((7.5, 1), (-9.0, -1)):
        s.box(-0.9, -0.6, min(v_face, v_face+0.85*sgn), max(v_face, v_face+0.85*sgn),
              10.82, 11.04, "trim")  # projecting apex beam
        _quad(s, [(-0.84, v_face+0.8*sgn, 10.85), (-0.66, v_face+0.8*sgn, 10.85),
                  (-0.66, v_face+0.06*sgn, 10.05), (-0.84, v_face+0.06*sgn, 10.05)], "trim")
    s.box(-7.85, -7.0, 0.86, 1.14, 10.32, 10.54, "trim")  # west apex beam
    _quad(s, [(-7.8, 0.92, 10.35), (-7.8, 1.08, 10.35), (-7.06, 1.08, 9.6), (-7.06, 0.92, 9.6)], "trim")
    v = -8.4
    while v < 7.4:
        s.box(-7.38, -6.95, v, v+0.13, 7.42, 7.68, "trim")
        s.box(5.45, 5.88, v, v+0.13, 7.42, 7.68, "trim"); v += 1.2
    # --- imbricated-shingle strips on gable faces ---
    for h in (8.05, 8.5, 8.95, 9.4, 9.85, 10.3):
        hw = 6.25 * (11.2 - h) / 3.4
        s.seg((-0.75-hw, 7.5), (-0.75+hw, 7.5), h, h+0.16, "roof", 0.04)
        hw2 = hw
        s.seg((-0.75+hw2, -9.0), (-0.75-hw2, -9.0), h, h+0.16, "roof", 0.04)
    for h in (8.05, 8.5, 8.95, 9.4, 9.85):
        hw = 4.0 * (10.6 - h) / 2.8
        s.seg((-7.0, 1.0+hw), (-7.0, 1.0-hw), h, h+0.16, "roof", 0.04)
    # dormer pediment caps (trim triangles over dormer windows)
    _tri(s, [(6.12, 3.65, 8.85), (6.12, 6.15, 8.85), (6.12, 4.9, 9.55)], "trim")
    _tri(s, [(-7.32, -7.15, 8.75), (-7.32, -4.85, 8.75), (-7.32, -6.0, 9.4)], "trim")
    # --- bands, stone foundation, red-brick chimneys with corbel caps ---
    s.band(-7.0, 5.5, -9.0, 7.5, 3.45, 3.62, "trim", 0.05)
    s.band(-7.0, 5.5, -9.0, 7.5, 6.75, 6.95, "trim", 0.06)
    s.band(-7.0, 5.5, -9.0, 7.5, 0, 0.48, "roof", 0.07)
    s.chimney(3.4, -2.2, 8.6, 11.6, w=0.85, mat="accent")
    s.box(2.86, 3.94, -2.74, -1.66, 11.28, 11.48, "accent")
    s.chimney(-0.5, 1.0, 9.4, 11.9, w=0.85, mat="accent")
    s.box(-1.04, 0.04, 0.46, 1.54, 11.58, 11.78, "accent")
    for i in range(9):
        h = 0.6 + i * 0.8; s.seg((-7.0, 7.5), (5.5, 7.5), h, h+0.05, "trim", 0.025)

def build():
    s = new_sculptor(); massing(s); openings(s); details(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, '3-storey house; eave 7.8 m, cross-gable ridge 11.2 m from photo proportions (Overture ML height 6.45 m is below eave, not used).')
EXTRAS = {"stage": 5, "status": "held-pending-rejudge", "heldReason": "HELD stage 3 mean 2.8; stage 5 fix pending re-judge; footprintProblem none; anchor unverified"}
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3, extras=EXTRAS))

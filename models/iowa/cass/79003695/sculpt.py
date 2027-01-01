#!/usr/bin/env python3
"""Griswold National Bank (79003695). Evidence: nomination Section 7 + Photos viewed.
1885, 25x43 ft, two-storey soft red brick on stone foundation, cut NE-corner entrance, Main (north) facade 3 bays, side 4 bays, round-arched first-floor and segmental second-floor windows with large square metal hoods, bracketed metal cornice rising to triangular BANK pediment over corner, corbelled chimney panels on east side, basement door east, upper-floor door north. Photos (Jan 1978, NE and north): confirms cut corner, hoods, pediment, adjoining lower blocks west/south.
Match: Top candidate point-in-footprint but 844.7 m2 merged downtown block vs documented 25x43 ft (100 m2); bank modelled at documented size in NE corner of outline (u 8.8..16.4, v 8.9..22.0), rest of outline left empty.
Anchor = footprint ring vertex-mean. No arguments; writes candidate.gltf
beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'ec43fdbc-b4e2-455c-b88d-86af9342f62c', 'version': 4, 'outline': [[-95.1429204, 41.2345904], [-95.1432754, 41.2345912], [-95.1432767, 41.2342638], [-95.1431839, 41.2342636], [-95.1431836, 41.2343444], [-95.143087, 41.2343442], [-95.1430869, 41.2343702], [-95.1429213, 41.2343698], [-95.1429204, 41.2345904]]},
]
import math, sys
from pathlib import Path
REF = "79003695"; NAME = 'Griswold National Bank'
GERS = "ec43fdbc-b4e2-455c-b88d-86af9342f62c"
ANG = 0; EAVE = 7.6; TOTAL = 8.5
WALL = [0.62, 0.32, 0.24, 1]; ROOF = [0.35, 0.3, 0.28, 1]
ACCENT = [0.25, 0.2, 0.18, 1]; TEXTURE = "brick"
ANCHOR = (-95.14311690, 41.23439220)
WKB = "0103000000010000000900000099fb9a9b25c957c050fae70e079e44409054956c2bc957c0f6f69d15079e4440d83109722bc957c07fd12f5bfc9d444014f4cdec29c957c055528259fc9d4440b5d48beb29c957c018004ffffe9d4440e55e605628c957c0ef80a1fdfe9d44401bfff45528c957c01814bcd7ff9d4440b759619f25c957c0c51561d4ff9d444099fb9a9b25c957c050fae70e079e4440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,1.2]  # stage-5: fine panels, see _quad_poly
install_panelization(Builder,PANEL)

# Stage-5 systemic fix (2026-12-31): Builder.poly fan-triangulated regular
# rectangular windows from their centroid; the painter-sorted renderer then
# overdrew fan triangles with wall panels, leaving irregular shards (judge
# regression). Emit 4-point outlines as one regular quad, other outlines as
# offset-boosted fans, proud of 1.2 m wall panels; bands likewise proud.
_orig_poly = Builder.poly
def _quad_poly(self, a, b, t, width, outline, mat, off=0.07):
    n, L = self.outward(a, b); d = [(b[0]-a[0])/L, (b[1]-a[1])/L]
    off = off*5.0 + 0.10
    cx = a[0] + (b[0]-a[0])*t + n[0]*off; cy = a[1] + (b[1]-a[1])*t + n[1]*off
    pts3 = [[cx + d[0]*u*width, h, -(cy + d[1]*u*width)] for u, h in outline]
    if len(pts3) == 4:
        self.g.quad(mat, *pts3, normal=[n[0], 0, -n[1]])
    else:
        cen = [sum(p[i] for p in pts3)/len(pts3) for i in range(3)]
        for i in range(len(pts3)):
            self.g.triangle(mat, cen, pts3[i], pts3[(i+1) % len(pts3)],
                            normal=[n[0], 0, -n[1]])
Builder.poly = _quad_poly
_orig_strip = Builder.strip
def _proud_strip(self, a, b, h0, h1, mat, off):
    return _orig_strip(self, a, b, h0, h1, mat, off*2.4 + 0.14)
Builder.strip = _proud_strip
PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u, v)
def _sculptor():
    s = UVSculptor(PTS, T, _th, gable_panel_step=0.8)
    s.B.c = s.T(12.6, 15.4)  # stage-5: plan centre, outward offsets point out
    return s
def massing(s):
    s.prism([(8.8,8.9),(16.4,8.9),(16.4,20.2),(14.6,22.0),(8.8,22.0)],0,EAVE,mat="wall",cap=None)  # 25x43ft cut-corner block
    # stage-5: flat roof hidden behind cornice (was fan-cap reading as dark hip):
    # segmented flat slabs, cut NE corner left open under the pediment
    for i in range(3):
        for j in range(4):
            s.box(8.8+7.6*i/3,8.8+7.6*(i+1)/3,8.9+11.3*j/4,8.9+11.3*(j+1)/4,7.5,7.72,"roof")
    s.box(8.8,14.6,20.2,22.0,7.5,7.72,"roof")
def openings(s):
    N=((8.8,22.0),(14.6,22.0)); C=((14.6,22.0),(16.4,20.2)); E=((16.4,8.9),(16.4,20.2))
    for t in (0.28,0.72): s.win(N,t,1.05,1.0,3.3,"arch"); s.win(N,t,1.05,4.4,6.6,"rect")
    s.win(C,0.5,1.15,0.15,3.2,"door"); s.win(C,0.5,1.0,4.4,6.6,"rect"); s.steps(C,0.5,w=1.6,top=0.35,n=2)
    for t in (0.18,0.45,0.72): s.win(E,t,1.05,1.0,3.3,"arch")
    for t in (0.18,0.42,0.66,0.88): s.win(E,t,1.0,4.4,6.6,"rect")
    s.win(E,0.94,0.95,0.1,2.4,"door")  # basement/upper access door, east side
def refinement(s):
    N=((8.8,22.0),(14.6,22.0)); E=((16.4,8.9),(16.4,20.2))
    s.band(8.8,16.4,8.9,22.0,0,0.7,mat="trim",off=0.01)       # stone foundation
    s.band(8.8,16.4,8.9,22.0,7.0,7.65,mat="trim",off=0.04)    # continuous bracketed metal cornice
    for u in [9.4+0.95*i for i in range(6)]: s.box(u-0.14,u+0.14,22.0,22.42,6.55,7.05,"trim")  # proud cornice brackets, north
    for v in [9.8+1.15*i for i in range(10)]: s.box(16.4,16.82,v-0.14,v+0.14,6.55,7.05,"trim") # proud cornice brackets, east
    for u in (10.4,13.0): s.box(u-0.85,u+0.85,21.9,22.45,3.3,3.62,"trim"); s.box(u-0.85,u+0.85,21.9,22.45,6.6,6.92,"trim")  # large square metal hoods, north both floors
    for v in (11.0,14.0,17.0): s.box(16.3,16.85,v-0.85,v+0.85,3.3,3.62,"trim")  # hoods, east first floor
    for v in (11.3,14.0,16.7,19.2): s.box(16.3,16.85,v-0.8,v+0.8,6.6,6.92,"trim")  # hoods, east second floor (added stage-5)
    for v in (12.5,16.5):  # corbelled chimney panels, east: proud shaft + stepped corbel cap
        s.box(16.4,16.98,v-0.5,v+0.5,0.7,5.9,"wall"); s.box(16.4,17.12,v-0.62,v+0.62,5.9,6.25,"trim"); s.box(16.4,16.9,v-0.42,v+0.42,6.25,7.0,"wall")
    # explicit cut corner: diagonal entrance surround + triangular BANK pediment
    s.box(14.9,16.1,20.5,21.7,3.25,3.55,"trim")  # hood over cut-corner door
    s.B.g.triangle("trim",P(s.T(13.7,22.45),7.55),P(s.T(16.85,19.3),7.55),P(s.T(15.65,21.25),TOTAL))  # BANK pediment over cut corner
    s.B.g.triangle("accent",P(s.T(14.35,22.3),7.7),P(s.T(16.55,20.1),7.7),P(s.T(15.6,21.2),8.25))  # pediment inner panel (BANK field, lettering not modelled)
def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 7.6 m, total 8.5 m; footprint_problem too-big.')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge", "footprintProblem": "too-big"}))

#!/usr/bin/env python3
"""McWaid, Job A. and Rebecca E., House (94001030). Evidence: nomination Section 7 + Photos viewed.
Queen Anne, 2.5-storey wood balloon-frame on solid brick foundation, horizontal wood siding, wrap-around open porch (south/west later enclosed), guest drive-through portico with Victorian lattice trim, projecting bay windows first+second floor, empire-style (mansard) roof with gables each direction, lattice-trimmed gables with bullseye windows lighting upper storey, formerly widow's walk/cresting removed. Photos Aug 1991: south+west with enclosed porch small windows, south porch/bay/gables, north+east with side canopy/portico.
Match: Top candidate d2be8579 127.6 m2 plain 12.0x10.8 m rectangle = main block only; porch, bays and portico fall outside ML outline, modelled beyond it.
Anchor = footprint ring vertex-mean. No arguments; writes candidate.gltf
beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'd2be8579-de95-4c63-8ded-25c985df6490', 'version': 4, 'outline': [[-95.0016083, 41.4068006], [-95.0017505, 41.4067995], [-95.0017492, 41.4067029], [-95.001607, 41.406704], [-95.0016083, 41.4068006]]},
]
import math, sys
from pathlib import Path
REF = "94001030"; NAME = 'McWaid, Job A. and Rebecca E., House'
GERS = "d2be8579-de95-4c63-8ded-25c985df6490"
ANG = 0; EAVE = 7.0; TOTAL = 10.4
WALL = [0.92, 0.9, 0.85, 1]; ROOF = [0.42, 0.42, 0.45, 1]
ACCENT = [0.5, 0.38, 0.28, 1]; TEXTURE = "clapboard"
ANCHOR = (-95.00167875, 41.40675175)
WKB = "01030000000100000005000000bdf9b2591ac057c0207fc40a12b444401b1021ae1cc057c0bb438a0112b44440d432ada81cc057c01c5833d70eb44440761c3f541ac057c081936de00eb44440bdf9b2591ac057c0207fc40a12b44440"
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
    s.B.c = s.T(0, 0)  # stage-5: plan centre, outward offsets point out
    return s
def massing(s):
    s.walls(-6,6,-5.4,5.4,0,EAVE)                            # 2.5-storey main block
    # stage-5: clean two-tier empire/mansard (was overlapping slabs/flat top)
    s.roof_hip(-6,6,-5.4,5.4,EAVE,8.7,1.15,over=0.5)         # steep lower mansard tier
    s.roof_hip(-4.85,4.85,-4.25,4.25,8.7,10.05,1.9,over=0.12) # upper tier
    s.box(-2.8,2.8,-2.2,2.2,10.0,10.18,"roof")                # small deck (widow's walk removed, not rebuilt)
    s.walls(2.5,5.5,-6.6,-5.4,0,6.4)                         # projecting south bay, 2 floors
    s.roof_hip(2.5,5.5,-6.6,-5.4,6.4,7.5,0.8,over=0.25)
def openings(s):
    S=((-6,-5.4),(2.5,-5.4)); N=((6,5.4),(-6,5.4)); W=((-6,5.4),(-6,-5.4)); E=((6,-5.4),(6,5.4))
    for t in (0.3,0.7): s.win(S,t,1.0,1.1,3.5); s.win(S,t,1.0,4.3,6.4)
    for du in (-0.45,0.45):  # stage-5: bay windows as regular pair, both floors
        s.win(((2.5,-6.6),(5.5,-6.6)),0.5+du/3,0.68,1.0,3.5); s.win(((2.5,-6.6),(5.5,-6.6)),0.5+du/3,0.68,4.3,6.2)
    for t in (0.25,0.55,0.85): s.win(N,t,1.0,1.1,3.5); s.win(N,t,1.0,4.3,6.4)
    for t in (0.35,0.75): s.win(W,t,1.0,1.1,3.5); s.win(W,t,1.0,4.3,6.4); s.win(E,t,1.0,4.3,6.4)
    s.win(S,0.5,1.15,0.15,3.2,"door"); s.steps(S,0.5,w=1.9,top=0.55,n=3)
def refinement(s):
    s.band(-6,6,-5.4,5.4,0,0.7,mat="accent",off=0.08)        # brick foundation
    s.box(-8,2.5,-7.8,-5.4,0,0.5,"trim"); s.box(-8,2.5,-7.9,-5.3,3.5,3.75,"roof")  # south wrap porch
    s.box(-8,-6,-5.4,3,0,0.5,"trim"); s.box(-8.1,-5.9,-5.4,3,3.5,3.75,"roof")      # west porch
    # stage-5: south/west porch enclosed with small regular windows (1991 photos)
    s.walls(-8,2.5,-7.8,-5.4,0.5,3.5); s.walls(-8,-6,-7.8,3,0.5,3.5)
    for u in (-6.5,-4.0,-1.5,1.0): s.win(((-8,-7.8),(2.5,-7.8)),(u+8)/10.5,0.8,1.15,2.95)
    for v in (-4.5,-1.5,1.5): s.win(((-8,3),(-8,-7.8)),(3-v)/10.8,0.8,1.15,2.95)
    s.box(6,9.4,-2.5,2.5,3.6,3.9,"roof")                     # drive-through portico, east
    for v in (-2.3,2.3): s.column(9.2,v,0,3.6); s.column(6.3,v,0,3.6)
    s.dormer(0,-4.6,"S",7.3,w=1.6,h=1.7); s.dormer(-5.2,0,"W",7.3,w=1.6,h=1.7); s.dormer(5.2,0,"E",7.3,w=1.6,h=1.7); s.dormer(0,4.6,"N",7.3,w=1.6,h=1.7)  # gables each direction
    # stage-5: bullseye windows + lattice-trim frames on all four gables
    s.win(((-0.8,-4.65),(0.8,-4.65)),0.5,0.55,8.55,9.1,"disc"); s.box(-0.95,0.95,-4.85,-4.58,8.35,8.55,"trim")
    s.win(((-0.8,4.65),(0.8,4.65)),0.5,0.55,8.55,9.1,"disc"); s.box(-0.95,0.95,4.58,4.85,8.35,8.55,"trim")
    s.win(((-5.25,-0.8),(-5.25,0.8)),0.5,0.55,8.55,9.1,"disc"); s.box(-5.45,-5.18,-0.95,0.95,8.35,8.55,"trim")
    s.win(((5.25,-0.8),(5.25,0.8)),0.5,0.55,8.55,9.1,"disc"); s.box(5.18,5.45,-0.95,0.95,8.35,8.55,"trim")
    s.chimney(-3,3.5,8.5,TOTAL,w=0.8,mat="accent")
def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 7.0 m, total 10.4 m; footprint_problem too-small.')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge", "footprintProblem": "too-small"}))

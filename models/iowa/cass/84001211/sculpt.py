#!/usr/bin/env python3
"""Martin, S. F., House (84001211). Evidence: nomination Section 7 + Photos viewed.
c.1873-74 Second Empire/Gothic/Italianate eclectic, rectangular plan with centred broad south wing/bay, mansard slate roof (four-storey tower removed above eaves by 1938), light trim vs darker clapboard, wrap-around porch south+east (deeper 1915 replacement, later enclosed), paired/single narrow windows with corner blocks, paired eave brackets, steep Gothic dormers with vergeboard/bullseye windows, chimneys with decorative caps. Photos: undated/1915 with tower; March 1983 main (east) facade and SW view show tower gone, hipped/mansard roof, enclosed porch, tall chimneys. Modelled in nomination-era (1983) state, tower NOT rebuilt.
Match: Top candidate a9eafd82 is only a 46.7 m2 ML fragment (10.4x5.0 m strip) of a large house; neighbouring candidates are other fragments/neighbours. House modelled at plausible full size centred near NRHP point (u -6..8, v 0..10 plus south bay/porch), extending well beyond the fragment.
Anchor = footprint ring vertex-mean. No arguments; writes candidate.gltf
beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'a9eafd82-2d3f-4839-8802-5ed47603769c', 'version': 4, 'outline': [[-95.0026763, 41.4064063], [-95.0027981, 41.4064104], [-95.0028005, 41.4063692], [-95.0026788, 41.4063651], [-95.0026763, 41.4064063]]},
]
import math, sys
from pathlib import Path
REF = "84001211"; NAME = 'Martin, S. F., House'
GERS = "a9eafd82-2d3f-4839-8802-5ed47603769c"
ANG = 0; EAVE = 6.2; TOTAL = 9.4
WALL = [0.60, 0.56, 0.48, 1]; ROOF = [0.32, 0.32, 0.35, 1]  # stage-5: darker clapboard vs light trim (judge)
ACCENT = [0.45, 0.3, 0.22, 1]; TEXTURE = "clapboard"
ANCHOR = (-95.00273843, 41.40638775)
WKB = "010300000001000000050000005b3e37d92bc057c0b6b1231f05b444406cff14d82dc057c08c60884105b4444066fa25e22dc057c0040dece703b444401f99b3e32bc057c02e5e87c503b444405b3e37d92bc057c0b6b1231f05b44440"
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
    s.B.c = s.T(1, 5)  # stage-5: plan centre, outward offsets point out
    return s
def massing(s):
    s.walls(-6,8,0,10,0,EAVE)                                # main rectangular block
    # stage-5: steep two-tier Second Empire mansard (was broad flat slab);
    # tower removed by 1938, NOT rebuilt
    s.roof_hip(-6,8,0,10,EAVE,8.3,1.05,over=0.45)             # steep lower mansard tier
    s.roof_hip(-4.95,6.95,1.05,8.95,8.3,9.4,1.7,over=0.12)    # shallower upper tier
    s.box(-3.2,5.2,2.7,7.3,9.35,9.5,"roof")                   # mansard cap
    s.walls(-1,3,-2.2,0,0,6.2)                               # centred broad south bay/wing
    s.roof_hip(-1,3,-2.2,0,6.2,7.6,1.1,over=0.3)
def openings(s):
    E=((8,0),(8,10)); S=((-6,0),(8,0)); W=((-6,10),(-6,0)); N=((8,10),(-6,10))
    for t in (0.25,0.5,0.75): s.win(E,t,0.95,1.1,3.4); s.win(E,t,0.95,4.2,6.0)
    for t in (0.15,0.85): s.win(S,t,0.95,1.1,3.4); s.win(S,t,0.95,4.2,6.0)
    s.win(((-1,-2.2),(3,-2.2)),0.5,1.5,1.0,3.4); s.win(((-1,-2.2),(3,-2.2)),0.5,1.1,4.2,6.0)
    for t in (0.3,0.7): s.win(W,t,0.95,1.1,3.4); s.win(W,t,0.95,4.2,6.0); s.win(N,t,0.95,1.1,3.4)
    s.win(E,0.08,1.15,0.15,3.0,"door"); s.steps(E,0.08,w=1.8,top=0.5,n=3)  # pedimented entrance under former tower
def refinement(s):
    E=((8,0),(8,10)); S=((-6,0),(8,0))
    s.box(-6.2,8.4,-3.4,-2.2,0,0.45,"trim"); s.box(8,9.2,-2.2,8,0,0.45,"trim")       # wrap porch decks S+E
    # stage-5: porch enclosed (1915 deeper replacement, enclosed by 1938/1983),
    # solid walls with regular small windows, not open on posts
    s.walls(-6.2,8.4,-3.4,0,0.45,3.35); s.walls(8,9.2,-3.4,8,0.45,3.35)
    for u in (-4.5,-1.5,1.5,4.5,7.0): s.win(((-6.2,-3.4),(8.4,-3.4)),(u+6.2)/14.6,0.85,1.0,2.9)
    for v in (0.5,3.0,5.5): s.win(((9.2,-3.4),(9.2,8)),(v+3.4)/11.4,0.85,1.0,2.9)
    s.box(-6.2,8.4,-3.5,-2.1,3.35,3.55,"roof"); s.box(8,9.3,-2.2,8,3.35,3.55,"roof") # porch roofs
    s.brackets(E,EAVE,n=12); s.brackets(S,EAVE,n=12)          # paired eave brackets
    s.dormer(-3.5,0.6,"S",6.4,w=1.1,h=1.5); s.dormer(5.5,0.6,"S",6.4,w=1.1,h=1.5)  # steep Gothic dormers
    s.dormer(8.0,5,"E",6.4,w=1.1,h=1.5)
    # stage-5 dormer identity: vergeboard trim frame, bullseye, finial
    for u in (-3.5,5.5):
        s.box(u-0.68,u+0.68,0.35,0.62,7.82,8.02,"trim")
        s.win(((u-0.55,0.55),(u+0.55,0.55)),0.5,0.42,7.95,8.4,"disc")
        s.cone(u,1.25,0.1,8.45,8.95,mat="trim")
    s.box(7.75,8.02,4.32,5.68,7.82,8.02,"trim")
    s.win(((7.95,4.45),(7.95,5.55)),0.5,0.42,7.95,8.4,"disc")
    s.cone(7.35,5,0.1,8.45,8.95,mat="trim")
    s.chimney(-4.5,8.5,7.5,TOTAL,w=0.85,mat="accent"); s.chimney(6.5,8.5,7.5,TOTAL,w=0.85,mat="accent")
    s.band(-6,8,0,10,0,0.6,mat="accent",off=0.07)             # dark brick foundation
def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 6.2 m, total 9.4 m; footprint_problem too-small.')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge", "footprintProblem": "too-small"}))

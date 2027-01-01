#!/usr/bin/env python3
"""Chase, Charles F. and and Ruth, House (99000451). Evidence: nomination Section 7 + Photos viewed.
1915 Prairie Style (Clarence Yule, Wright-inspired), two-storey stucco-on-frame, hipped roof with wide overhanging eaves, enclosed front porch with similar eaves, asbestos shingles, ribbons of casement windows front+back each storey in two groups of six, three pairs of casements west second storey, east chimney + 1930s stairway addition, two-car garage originally attached NE by porch/pergola (second contributing building, not modelled). Photos Aug 1998 south/SW/west: cream stucco, dark trim bands, ribbon windows, west one-storey porch/bay with hipped roof, tall east chimney.
Match: Top candidate point-in-footprint 134.3 m2 L-shape 9.4x16.2 m; main block modelled u -5..4, v -9.6..3.2, north-west arm as one-storey rear/garage link. Garage (2nd contributing building) outside this footprint, not modelled.
Anchor = footprint ring vertex-mean. No arguments; writes candidate.gltf
beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '8a8afa4d-9449-407f-918b-3fb4beee346b', 'version': 4, 'outline': [[-95.0153142, 41.4022912], [-95.0153795, 41.4022925], [-95.0153848, 41.4021478], [-95.0152766, 41.4021456], [-95.0152723, 41.4022622], [-95.0153152, 41.402263], [-95.0153142, 41.4022912]]},
]
import math, sys
from pathlib import Path
REF = "99000451"; NAME = 'Chase, Charles F. and and Ruth, House'
GERS = "8a8afa4d-9449-407f-918b-3fb4beee346b"
ANG = 0; EAVE = 6.6; TOTAL = 9.2
WALL = [0.9, 0.86, 0.76, 1]; ROOF = [0.38, 0.34, 0.3, 1]
ACCENT = [0.3, 0.22, 0.16, 1]; TEXTURE = "stucco"
ANCHOR = (-95.01532377, 41.40223372)
WKB = "01030000000100000007000000860a69e8fac057c0fbbb2d477eb34440d8614cfafbc057c08a7615527eb34440c1368710fcc057c04594409479b344403959b44afac057c07a1dcc8179b344403942ab38fac057c061b5e8537db344406ec89aecfac057c007b29e5a7db34440860a69e8fac057c0fbbb2d477eb34440"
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
    s.B.c = s.T(-0.5, -3.2)  # stage-5: plan centre, outward offsets point out
    return s
def massing(s):
    s.walls(-5,4,-9.6,3.2,0,EAVE)                            # two-storey Prairie main block
    s.roof_hip(-5,4,-9.6,3.2,EAVE,TOTAL,3.0,over=0.9)        # hipped roof, wide overhanging eaves
    s.walls(-4.7,0.8,3.2,6.5,0,3.2)                          # one-storey north arm / rear link
    s.roof_hip(-4.7,0.8,3.2,6.5,3.2,4.6,1.4,over=0.6)
    s.walls(-6.9,-5,-3,2,0,3.1)                              # enclosed west porch/bay
    s.roof_hip(-6.9,-5,-3,2,3.1,4.3,0.9,over=0.55)
    s.walls(4,5.6,-1,4,0,5.6)                                # east stairway addition (1930s)
    s.roof_hip(4,5.6,-1,4,5.6,6.7,0.8,over=0.4)
def openings(s):
    S=((-5,-9.6),(4,-9.6)); N=((4,3.2),(-5,3.2)); W=((-5,3.2),(-5,-9.6))
    # stage-5: ribbons rebuilt as regular grouped lights -- two groups of six
    # narrow casements, front (S) and back (N), each storey (judge identity)
    for gc in (-2.35,1.35):
        for k in range(6):
            u=gc-1.075+0.43*k
            for h0,h1 in ((1.3,2.9),(4.4,5.9)):
                s.win(S,(u+5)/9,0.36,h0,h1); s.win(N,(4-u)/9,0.36,h0,h1)
    for vc in (-7.0,-3.2,0.6):  # three west second-storey casement pairs, regular
        for dv in (-0.3,0.3): s.win(W,(3.2-(vc+dv))/12.8,0.42,4.4,5.9)
    for k in range(6):  # enclosed-porch ribbon: six regular lights, west face
        v=-2.55+0.85*k; s.win(((-6.9,2),(-6.9,-3)),(2-v)/5,0.55,1.0,2.7)
    s.win(((-6.9,-3),(-5,-3)),0.5,0.95,0.15,2.6,"door")       # porch door, south end
    s.win(((-6.9,-3),(-5,-3)),0.5,0.5,2.75,3.05,"disc")       # art-glass transom disc (plain, lettering/glass not modelled)
    s.win(((5.6,-1),(5.6,4)),0.25,1.05,0.15,2.6,"door"); s.win(((5.6,-1),(5.6,4)),0.7,0.9,3.6,5.2)
def refinement(s):
    s.band(-5,4,-9.6,3.2,3.15,3.45,mat="accent",off=0.07)    # dark Prairie trim band between storeys
    s.band(-5,4,-9.6,3.2,6.15,6.45,mat="accent",off=0.07)    # eave trim band
    s.band(-6.9,-5,-3,2,2.85,3.1,mat="accent",off=0.06)
    s.band(-6.9,-5,-3,2,0,0.55,mat="accent",off=0.06)         # stage-5: porch foundation, distinct volume
    s.box(-7.35,-4.75,-3.45,2.45,3.05,3.28,"accent")          # porch eave shadow band under matching hip
    s.chimney(3.9,-4.5,5.5,TOTAL+0.4,w=0.9,mat="wall")        # east chimney
    s.band(-5,4,-9.6,3.2,0,0.55,mat="accent",off=0.06)       # foundation
def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 6.6 m, total 9.2 m; footprint_problem none.')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge", "footprintProblem": "none"}))

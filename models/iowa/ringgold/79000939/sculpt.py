#!/usr/bin/env python3
"""Ringgold County Jail, 201 E. Monroe St. Mount Ayr (79000939).
Evidence: 1895 two-storey side-gable brick jail on random ashlar foundation, approx 38x27 ft; front/rear nearly identical, east half two very tall segmental-arched cell-block windows, west half shorter windows both floors (office/bath/juvenile cells); two first-floor windows east end, one west end, small louvred attic openings both ends; shallow shoulder parapets lost, narrow raised-brick beltcourse at second-floor window heads, corbelling beneath eaves, brick chimney remains toward south end, small wooden entrance porch replaced in brick/corrugated metal. Photos viewed: north (main) and other elevations.
Match: REASSIGNED: top candidate 0ba48fb3 is named Dollar General (788 m2, 200 E South St) and rejected as wrong building. Candidate e965ae87 (170 m2, 23.6 m from NRHP point, south side of Monroe) accepted: its north lobe (13.3x11.1 m) is the jail, merged in one outline with a south-east lobe left unmodelled; 22af55b9/bb6d97d4 lie north of Monroe and 201 E Monroe main (north) facade faces Monroe from the south. Anchor unverified.
u east, v north. Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'e965ae87-cade-41b3-acd2-0bfb112e67fa', 'version': 4, 'outline': [[-94.2364458, 40.7118489], [-94.2365519, 40.7118505], [-94.2365546, 40.71175], [-94.2365009, 40.7117492], [-94.2365028, 40.711679], [-94.2363994, 40.7116774], [-94.2363974, 40.7117537], [-94.2364483, 40.7117545], [-94.2364458, 40.7118489]]},
]
import math, sys
from pathlib import Path
REF = "79000939"; NAME = "Ringgold County Jail"
GERS = "e965ae87-cade-41b3-acd2-0bfb112e67fa"
ANG = 0; EAVE = 6.8; TOTAL = 8.3  # stage-5: shallower side-gable per photo
WALL = [0.48, 0.26, 0.19, 1]; ROOF = [0.28, 0.27, 0.26, 1]
ACCENT = [0.16, 0.2, 0.24, 1]; TEXTURE = "brick"
ANCHOR = (-94.23647514, 40.71175790)
WKB = "01030000000100000009000000b39190ed218f57c0c79860dd1d5b4440a09394aa238f57c01492ccea1d5b4440faade7b5238f57c0c976be9f1a5b44405fbeabd4228f57c0227a08991a5b444065daa3dc228f57c0ff1f274c185b4440d1f2f22a218f57c0b226bb3e185b444001778f22218f57c04c27c8be1a5b444078ec0cf8218f57c0f2237ec51a5b4440b39190ed218f57c0c79860dd1d5b4440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,1.2]  # stage-5: fine panels, see _quad_poly
install_panelization(Builder,PANEL)

# Stage-5 systemic fix (2026-12-31): Builder.poly fan-triangulated regular
# rectangular windows from their centroid; the painter-sorted renderer then
# overdrew fan triangles with wall panels, leaving irregular cream
# fan-triangles. Emit 4-point outlines as one regular quad (2 triangles,
# shared diagonal), other outlines as offset-boosted fans, all proud of the
# 1.2 m wall panels so trim < accent < mullion ordering survives sorting.
# Materials keep explicit baseColorFactor (wall/roof/accent via ModelSpec,
# trim fixed in writer); accent stays dark glazing, trim only a frame border.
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
    # Bands/beltcourses likewise proud of wall panels (no cream triangles).
    return _orig_strip(self, a, b, h0, h1, mat, off*2.4 + 0.14)
Builder.strip = _proud_strip
def flat_roof(s, u0, u1, v0, v1, h0, h1):
    # Segmented flat roof: tiled slabs read flat, not one diagonal-split quad.
    nu = max(1, round((u1-u0)/3.0)); nv = max(1, round((v1-v0)/3.0))
    for i in range(nu):
        for j in range(nv):
            s.box(u0+(u1-u0)*i/nu, u0+(u1-u0)*(i+1)/nu,
                  v0+(v1-v0)*j/nv, v0+(v1-v0)*(j+1)/nv, h0, h1, "roof")
PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u, v)
def _sculptor():
    s = UVSculptor(PTS, T, _th, gable_panel_step=0.8)
    s.B.c = s.T(0, 5.2)  # stage-5: plan centre, so outward offsets point out
    return s
def massing(s):
    s.walls(-6.0,6.0,1.0,9.4,0,EAVE)
    s.roof_gable(-6.0,6.0,1.0,9.4,EAVE,TOTAL,axis="u",over=0.35)
    s.box(-3.9,-1.7,9.4,10.3,0,3.1,"wall")  # replacement entrance porch, north
    s.roof_shed_v(-3.9,-1.7,9.4,10.45,3.55,3.1,over=0.1)
    s.chimney(0.6,5.2,8.2,9.35,w=0.75)

def openings(s):
    N=((-6.0,9.4),(6.0,9.4)); S=((6.0,1.0),(-6.0,1.0))
    for seg in (N,S):
        for u in (1.9,4.3):  # east cell-block very tall windows, regular rectangles
            t=(u+6)/12 if seg is N else (6-u)/12
            s.win(seg,t,1.05,1.0,5.8)
            s.win(seg,t,1.3,5.8,6.08,mat="trim")  # segmental-arch head cap
        for u in (-4.6,-1.9):  # west shorter windows both floors
            t=(u+6)/12 if seg is N else (6-u)/12
            s.win(seg,t,0.95,1.1,3.1); s.win(seg,t,0.95,4.2,6.2)
    s.win(N,0.27,1.05,0.15,2.9,"door")
    E=((6.0,1.0),(6.0,9.4)); W=((-6.0,9.4),(-6.0,1.0))
    for v in (3.4,6.8): s.win(E,(v-1)/8.4,0.95,1.1,3.2)
    s.win(W,(9.4-5.2)/8.4,0.95,1.1,3.2)
    for seg in (E,W): s.win(seg,0.5,0.55,7.3,8.15)  # louvred attic opening, rectangular

def refinement(s):
    s.band(-6.0,6.0,1.0,9.4,0,0.8,mat="trim",off=0.09)  # random ashlar foundation
    s.band(-6.0,6.0,1.0,9.4,5.95,6.15,mat="trim",off=0.07)  # raised-brick beltcourse
    s.band(-6.0,6.0,1.0,9.4,6.45,6.8,mat="trim",off=0.1)  # corbelling under eaves
    s.band(-3.9,-1.7,9.4,10.3,2.85,3.1,mat="trim",off=0.12)  # porch cornice
    s.win(((-3.9,10.3),(-1.7,10.3)),0.5,1.05,0.15,2.75,"door")  # porch entrance
    s.steps(((-3.9,10.3),(-1.7,10.3)),0.5,w=1.8,top=0.35,n=2)

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 6.8 m, total 8.3 m (nomination dimensions / photo proportion).")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge",
                              "heldReason": "pending-judge; footprint is merged outline (jail north lobe + unexplained south-east lobe unmodelled), identity reassigned from Dollar General top candidate on address/name/size evidence; anchor unverified", "footprintProblem": "one-of-several"}))

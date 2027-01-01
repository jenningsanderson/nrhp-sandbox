#!/usr/bin/env python3
"""Middlefork Methodist Episcopal Church, S of US 169 on E side of Middle Fork, Grand R. Redding (90001801).
Evidence: 1886 single-storey white clapboard Italianate rural church, rectangular 26x44 ft on limestone foundation; facade blank save double entrance with gothic transom and rounded hood mold, concrete stoop; each side four evenly spaced tall thin round-hooded 4-over-4 windows (rearmost closer to rear), rear wall absolutely blank, corner boards with capitals, frieze board, eaves moldings, grey asphalt roof, brick chimney centred on plan, no steeple/tower. Photos viewed.
Match: Top candidate 8841e704 accepted on name 'Middle Fork Church' (name-sim 0.62) and isolation, but 141.6 m2 / 9.8x15.0 m vs nomination 26x44 ft (106 m2): outline oversize in both axes; model built to nomination dimensions inside outline. Anchor unverified.
u east, v north. Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '8841e704-52f8-414f-b50a-a074641a8d8f', 'version': 2, 'outline': [[-94.3174815, 40.5965758], [-94.3175942, 40.5965742], [-94.317591, 40.5964405], [-94.3174783, 40.5964421], [-94.3174815, 40.5965758]]},
]
import math, sys
from pathlib import Path
REF = "90001801"; NAME = "Middlefork Methodist Episcopal Church"
GERS = "8841e704-52f8-414f-b50a-a074641a8d8f"
ANG = 0; EAVE = 4.6; TOTAL = 7.4
WALL = [0.9, 0.88, 0.83, 1]; ROOF = [0.42, 0.42, 0.44, 1]
ACCENT = [0.22, 0.26, 0.3, 1]; TEXTURE = "clapboard"
ANCHOR = (-94.31753625, 40.59650815)
WKB = "0103000000010000000500000071e5ec9d519457c0e24a87985c4c44408e999f76539457c095511b8b5c4c444040a03369539457c044c18c29584c444024ec8090519457c091baf836584c444071e5ec9d519457c0e24a87985c4c4440"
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
    s.B.c = s.T(0, 0)  # stage-5: plan centre, so outward offsets point out
    return s
def massing(s):
    s.walls(-4.0,4.0,-6.7,6.7,0,EAVE)
    s.roof_gable(-4.0,4.0,-6.7,6.7,EAVE,TOTAL,axis="v",over=0.4)
    s.box(-1.5,1.5,-7.6,-6.7,0,0.45,"trim")  # concrete stoop
    s.chimney(0,0,6.6,8.0,w=0.7)  # centred brick chimney, no steeple

def openings(s):
    S=((-4.0,-6.7),(4.0,-6.7))
    s.win(S,0.5,1.7,0.45,3.5,"door")  # double entrance, blank facade otherwise
    s.win(S,0.5,1.5,3.62,4.32,"gothic")  # gothic transom over double door
    for seg in (((4.0,-6.7),(4.0,6.7)),((-4.0,6.7),(-4.0,-6.7))):
        for v in (-4.2,-1.2,1.8,5.2):  # four side windows, rearmost closer to rear
            t=(v+6.7)/13.4 if seg[0][0]>0 else (6.7-v)/13.4
            s.win(seg,t,0.95,1.35,4.15)  # tall regular rectangle, hood in refinement

def refinement(s):
    s.band(-4.0,4.0,-6.7,6.7,0,0.55,mat="trim",off=0.09)  # limestone foundation
    s.band(-4.0,4.0,-6.7,6.7,4.25,4.6,mat="trim",off=0.1)  # frieze / eaves molding
    for x in (-4.0,4.0):
        for y in (-6.7,6.7):
            s.box(x-0.13,x+0.13,y-0.13,y+0.13,0,4.6,"trim")  # corner boards
            s.box(x-0.2,x+0.2,y-0.2,y+0.2,4.05,4.32,"trim")  # corner-board capital
    for seg in (((4.0,-6.7),(4.0,6.7)),((-4.0,6.7),(-4.0,-6.7))):
        for v in (-4.2,-1.2,1.8,5.2):
            t=(v+6.7)/13.4 if seg[0][0]>0 else (6.7-v)/13.4
            s.win(seg,t,1.24,4.12,4.34,mat="trim")  # round hood mold cap
            s.win(seg,t,0.62,4.3,4.58,kind="disc",mat="trim")  # hood crown
    s.steps(((-1.5,-7.6),(1.5,-7.6)),0.5,w=2.2,top=0.45,n=2)

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 4.6 m, total 7.4 m (nomination dimensions / photo proportion).")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge",
                              "heldReason": "pending-judge; name-matched footprint is too-big vs 26x44 ft nomination, model sized to nomination; anchor unverified", "footprintProblem": "too-big"}))

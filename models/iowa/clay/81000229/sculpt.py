#!/usr/bin/env python3
"""Clay County Courthouse (81000229). Bespoke sculpt from nomination Section 7 + photos
(cache-first NPS pdfhost; see README for evidence, match decision and gaps).
Footprint 6cca81c9-e2e8-4a80-bf25-839764bffe36 v2 (Overture 2026-12-16.0), anchor = ring
vertex-mean, unverified. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures. Stage-5 fix held pending independent re-judge."""
FOOTPRINTS=[
 {'gersId': '6cca81c9-e2e8-4a80-bf25-839764bffe36', 'version': 2, 'outline': [[-95.1480802, 43.1419041], [-95.1484537, 43.1418938], [-95.1484421, 43.1416686], [-95.1480686, 43.1416788], [-95.1480802, 43.1419041]]},
]
import math, sys
from pathlib import Path
REF = "81000229"; NAME = 'Clay County Courthouse'
GERS = "6cca81c9-e2e8-4a80-bf25-839764bffe36"
ANG = -2; EAVE = 11.0; TOTAL = 24.0
WALL = [0.62, 0.36, 0.28, 1]; ROOF = [0.36, 0.4, 0.37, 1]  # bronze-grey domes/roof
ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "stone"
ANCHOR = (-95.14826115, 43.14178632)
WKB = "01030000000100000005000000d90b60257ac957c08b55dee929924540189ef24380c957c0a9407793299245405f364b1380c957c060ef59322292454021a4b8f479c957c0ad44ea8722924540d90b60257ac957c08b55dee929924540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,1.2]
install_panelization(Builder,PANEL)
PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u, v)
def _sculptor():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    s.B.c = s.T(0, 0)
    return s

def _box_on(s, seg, t, w, h0, h1, mat, off=0.07, depth=0.08):
    """Thin solid panel on a facade segment (stage-5: replaces fan-triangulated
    poly openings, which rendered as irregular shards under painter sorting)."""
    a, b = seg; L = math.hypot(b[0]-a[0], b[1]-a[1]) or 1
    d = ((b[0]-a[0])/L, (b[1]-a[1])/L); n = (d[1], -d[0])
    mid = (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t)
    if mid[0]*n[0]+mid[1]*n[1] < 0: n = (-n[0], -n[1])
    cx, cy = s.T(mid[0]+n[0]*off, mid[1]+n[1]*off)
    p0 = s.T(*mid); p1 = s.T(mid[0]+d[0], mid[1]+d[1])
    yaw = math.atan2(-(p1[1]-p0[1]), p1[0]-p0[0])
    s.B.g.box(mat, [cx, (h0+h1)/2, -cy], [w, h1-h0, depth], yaw=yaw)
def winbox(s, seg, t, w, h0, h1, glass="accent", shutters=False):
    L = math.hypot(seg[1][0]-seg[0][0], seg[1][1]-seg[0][1]) or 1
    if shutters:
        for sgn in (-1, 1):
            _box_on(s, seg, t+sgn*(w/2+0.24)/L, 0.42, h0, h1, "roof", 0.06, 0.06)
    _box_on(s, seg, t, w+0.18, h0-0.07, h1+0.07, "trim", 0.06, 0.07)
    _box_on(s, seg, t, w, h0, h1, glass, 0.11, 0.07)
    _box_on(s, seg, t, 0.07, h0, h1, "trim", 0.15, 0.05)
    _box_on(s, seg, t, w, (h0+h1)/2-0.035, (h0+h1)/2+0.035, "trim", 0.15, 0.05)
def doorbox(s, seg, t, w, h0, h1, mat="accent"):
    _box_on(s, seg, t, w+0.2, h0-0.04, h1+0.08, "trim", 0.06, 0.07)
    _box_on(s, seg, t, w, h0, h1, mat, 0.11, 0.07)
    if w > 1.3: _box_on(s, seg, t, 0.08, h0, h1, "trim", 0.15, 0.05)
    _box_on(s, seg, t, w*0.62, h1-0.85, h1-0.18, "trim", 0.15, 0.05)
def frustum(s, u, v, r0, r1, h0, h1, mat="roof", seg=28):
    x, y = s.T(u, v)
    s.B.g.cylinder(mat, [x, h0, -y], r0, h1-h0, segments=seg, radius_top=r1)
def dome(s, u, v, r, h0, h1, mat="roof", seg=18):
    x, y = s.T(u, v)
    s.B.g.sphere(mat, [x, h0, -y], r, y_scale=(h1-h0)/r, segments=seg, rings=9)

def massing(s):
    s.walls(-15,15,-12.2,12.2,0,EAVE)                        # main sandstone block
    s.roof_hip(-15,15,-12.2,12.2,EAVE,14.3,6.5)              # hip behind parapet
    for u,v in ((-15,-12.2),(15,-12.2),(-15,12.2),(15,12.2)):
        s.walls(u-1.9,u+1.9,v-1.9,v+1.9,0,12.1)              # corner pavilions
        dome(s,u,v,2.55,12.1,14.3,"roof",seg=16)             # bronze-capped corner domes (true domes)
    s.box(-6.2,6.2,-15.6,-12.2,0,1.15,"trim")                # portico podium
    s.box(-6.7,6.7,-16.0,-12.0,10.35,11.05,"trim")           # portico entablature
    s.B.g.triangle("trim",P(s.T(-6.7,-15.9),11.05),P(s.T(6.7,-15.9),11.05),P(s.T(0,-15.9),13.35))
    s.B.g.triangle("trim",P(s.T(6.7,-12.2),11.05),P(s.T(-6.7,-12.2),11.05),P(s.T(0,-12.2),13.35))
    s.B.roof_quad("roof",(s.T(-6.7,-15.9),11.05),(s.T(0,-15.9),13.35),(s.T(0,-12.2),13.35),(s.T(-6.7,-12.2),11.05))
    s.B.roof_quad("roof",(s.T(0,-15.9),13.35),(s.T(6.7,-15.9),11.05),(s.T(6.7,-12.2),11.05),(s.T(0,-12.2),13.35))
    s.walls(-2.7,2.7,-2.7,2.7,11.0,18.6)                     # clock tower shaft
    s.walls(-1.25,1.25,-1.25,1.25,18.6,20.6,mat="accent")    # dark belfry core behind colonnade
    for u,v in ((-2.25,-2.25),(0,-2.25),(2.25,-2.25),(2.25,0),(2.25,2.25),(0,2.25),(-2.25,2.25),(-2.25,0)):
        s.column(u,v,18.6,20.6,r=0.24)                       # colonnaded belfry
    s.box(-2.65,2.65,-2.65,2.65,20.5,20.85,"trim")           # belfry entablature
    dome(s,0,0,3.0,20.85,23.4,"trim",seg=20)                 # light-coloured tower dome
def openings(s):
    for u in (-4.65,-1.55,1.55,4.65): s.column(u,-15.15,1.15,10.35,r=0.46)  # giant portico columns
    Sf=((-15,-12.2),(15,-12.2))
    doorbox(s,Sf,0.5,2.3,1.15,5.2); s.steps(Sf,0.5,w=4.2,top=1.15,n=5)
    for u in (-12.2,-9.2,9.2,12.2):
        t=(u+15)/30
        winbox(s,Sf,t,1.05,0.55,1.85); winbox(s,Sf,t,1.55,2.9,6.2); winbox(s,Sf,t,1.55,7.2,10.2)
    for face,flip in ((((15,-12.2),(15,12.2)),False),(((-15,12.2),(-15,-12.2)),True)):
        for v in (-8.5,-4.25,0,4.25,8.5):
            t=((12.2-v) if flip else (v+12.2))/24.4
            winbox(s,face,t,1.05,0.55,1.85); winbox(s,face,t,1.55,2.9,6.2); winbox(s,face,t,1.55,7.2,10.2)
    Nf=((15,12.2),(-15,12.2))
    for u in (-11,-6.5,-2,2.5,7,11.5):
        t=(15-u)/30; winbox(s,Nf,t,1.5,2.9,6.2); winbox(s,Nf,t,1.5,7.2,10.2)
    for seg in (((-2.7,-2.7),(2.7,-2.7)),((2.7,-2.7),(2.7,2.7)),((2.7,2.7),(-2.7,2.7)),((-2.7,2.7),(-2.7,-2.7))):
        s.win(seg,0.5,1.75,15.6,17.35,"disc")                # clock faces
    # belfry openings are the gaps between colonnade columns (no applied panels)
def refinement(s):
    s.band(-15,15,-12.2,12.2,0,2.3,mat="trim",off=0.09)      # raised basement
    for h in (2.3,6.6,10.55): s.band(-15,15,-12.2,12.2,h,h+0.36,off=0.1)
    s.band(-2.7,2.7,-2.7,2.7,18.25,18.65,off=0.14)           # tower cornice
    s.cyl(0,0,0.13,23.3,TOTAL,"accent",seg=8)                # finial
    s.chimney(9.5,6.5,12.5,15.0,w=0.9,mat="wall")

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Awaiting independent judge; clock-tower/portico detail simplified.')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-independent-re-judge"}))

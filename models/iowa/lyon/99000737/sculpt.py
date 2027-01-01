#!/usr/bin/env python3
"""Reynolds, Charles B., Round Barn (99000737). Bespoke sculpt from nomination Section 7 + photos
(cache-first NPS pdfhost; see README for evidence, match decision and gaps).
Footprint e371871d-dd95-4685-b21f-d5de946def5a v4 (Overture 2026-12-16.0), anchor = ring
vertex-mean, unverified. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures. Stage-5 fix held pending independent re-judge."""
FOOTPRINTS=[
 {'gersId': 'e371871d-dd95-4685-b21f-d5de946def5a', 'version': 4, 'outline': [[-96.156437, 43.303041], [-96.156435, 43.302952], [-96.156023, 43.302957], [-96.156026, 43.303046], [-96.156437, 43.303041]]},
]
import math, sys
from pathlib import Path
REF = "99000737"; NAME = 'Reynolds, Charles B., Round Barn'
GERS = "e371871d-dd95-4685-b21f-d5de946def5a"
ANG = 0; EAVE = 6.1; TOTAL = 13.4
WALL = [0.92, 0.9, 0.84, 1]; ROOF = [0.42, 0.38, 0.34, 1]
ACCENT = [0.2, 0.24, 0.28, 1]; TEXTURE = "clapboard"
ANCHOR = (-96.15623025, 43.302999)
WKB = "0103000000010000000500000099b85510030a58c06f2c280ccaa64540c93cf207030a58c0ff209221c7a64540209be447fc0958c0118c834bc7a64540d8d47954fc0958c081971936caa6454099b85510030a58c06f2c280ccaa64540"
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
    s.cyl(0,0,10.65,0,EAVE,"wall",seg=28)                    # 70 ft true-round drum, 20 ft walls
    frustum(s,0,0,11.05,6.9,5.95,8.9)                        # steep gambrel lower pitch (frustum, not apex cone)
    frustum(s,0,0,6.9,1.55,8.9,11.0)                         # shallower gambrel upper pitch, ~wall-height rise
    s.cyl(0,0,1.25,10.9,12.0,"trim",seg=8)                   # smaller octagonal cupola
    s.cone(0,0,1.55,12.0,13.15,"roof",seg=8)
def openings(s):
    for k in range(12):                                      # small square windows round drum
        a=math.radians(k*30+15); cx,cy=10.68*math.cos(a),10.68*math.sin(a)
        tx,ty=-math.sin(a),math.cos(a)
        seg=((cx-tx,cy-ty),(cx+tx,cy+ty))
        winbox(s,seg,0.5,0.72,2.1,3.0); winbox(s,seg,0.5,0.72,4.55,5.35)
    S=((-2.2,-10.66),(2.2,-10.66))
    doorbox(s,S,0.5,3.5,0.1,4.25)                            # large sliding door
    doorbox(s,S,0.5,1.7,4.65,5.95,mat="roof")                # hay door, distinct from dark sliding door
    for k in range(8):                                       # cupola louvres
        a=math.radians(k*45); cx,cy=1.28*math.cos(a),1.28*math.sin(a)
        tx,ty=-math.sin(a),math.cos(a)
        winbox(s,((cx-tx*0.6,cy-ty*0.6),(cx+tx*0.6,cy+ty*0.6)),0.5,0.55,11.15,11.85)
def refinement(s):
    s.cyl(0,0,10.82,0,0.75,"trim",seg=28)                    # stone foundation
    s.cyl(0,0,10.85,5.82,6.12,"trim",seg=28)                 # eave band
    s.cyl(0,0,1.45,11.92,12.08,"trim",seg=8)                 # cupola cornice
    s.cyl(0,0,0.07,13.1,13.4,"accent",seg=6)                 # finial rod

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Barn razed September 2009 (web check); no round footprint in Overture, assigned rectangle is a neighbouring shed. Historic model only, leave off map.')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-independent-re-judge"}))

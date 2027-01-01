#!/usr/bin/env python3
"""Logan Center School No.5 (00001652). Bespoke sculpt from nomination Section 7 + photos
(cache-first NPS pdfhost; see README for evidence, match decision and gaps).
Footprint f11ad51f-3caa-4746-a643-1399966137b7 v1 (Overture 2026-12-16.0), anchor = ring
vertex-mean, unverified. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures. Stage-5 fix held pending independent re-judge."""
FOOTPRINTS=[
 {'gersId': 'f11ad51f-3caa-4746-a643-1399966137b7', 'version': 1, 'outline': [[-94.9733139, 43.0395794], [-94.9734079, 43.0395854], [-94.9734189, 43.0394931], [-94.9733248, 43.0394871], [-94.9733139, 43.0395794]]},
]
import math, sys
from pathlib import Path
REF = "00001652"; NAME = 'Logan Center School No.5'
GERS = "f11ad51f-3caa-4746-a643-1399966137b7"
ANG = -7; EAVE = 3.6; TOTAL = 6.4
WALL = [0.93, 0.91, 0.86, 1]; ROOF = [0.38, 0.34, 0.3, 1]
ACCENT = [0.42, 0.22, 0.16, 1]; TEXTURE = "clapboard"
ANCHOR = (-94.97336637, 43.03953625)
WKB = "01030000000100000005000000804f62c64abe57c0334c12f010854540c10aa6504cbe57c01533672211854540bb33c97e4cbe57c07675221c0e854540b0181af44abe57c0948ecde90d854540804f62c64abe57c0334c12f010854540"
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
    s.walls(-3.6,3.6,-3.3,5.0,0,EAVE)                        # one-room school block
    s.roof_gable(-3.6,3.6,-3.3,5.0,EAVE,5.65,axis="v")       # gables N/S, ridge N-S
    s.walls(-1.65,1.65,-5.25,-3.3,0,2.9)                     # south entry vestibule
    s.roof_gable(-1.65,1.65,-5.25,-3.3,2.9,4.15,axis="v")
    s.box(-1.15,1.15,-6.05,-5.2,0,0.42,"trim")               # concrete stoop
def openings(s):
    E=((3.6,-3.3),(3.6,5.0)); W=((-3.6,5.0),(-3.6,-3.3))
    for v in (-1.45,0.85,3.15):                              # bank of three shuttered 4/4, east and west
        winbox(s,E,(v+3.3)/8.3,0.95,1.15,2.95,glass="roof",shutters=True)
        winbox(s,W,(5.0-v)/8.3,0.95,1.15,2.95,glass="roof",shutters=True)
    S=((-1.65,-5.25),(1.65,-5.25)); doorbox(s,S,0.5,1.05,0.42,2.55,mat="roof")  # plain entry door
    s.steps(S,0.5,w=1.7,top=0.42,n=2)
    winbox(s,((-3.6,5.0),(3.6,5.0)),0.5,0.8,3.85,4.75,glass="roof")   # north gable window
    winbox(s,((-1.65,-5.25),(1.65,-5.25)),0.5,0.65,3.05,3.75,glass="roof")  # vestibule gable window
def refinement(s):
    s.band(-3.6,3.6,-3.3,5.0,0,0.55,mat="trim",off=0.07)     # concrete foundation
    s.band(-1.65,1.65,-5.25,-3.3,0,0.55,mat="trim",off=0.07)
    s.box(-0.29,0.29,3.86,4.44,4.6,TOTAL,"accent")           # brick chimney, north end
    s.box(-0.36,0.36,3.79,4.51,TOTAL-0.12,TOTAL,"trim")      # smaller chimney cap
    for u,v in ((-3.6,-3.3),(3.6,-3.3),(-3.6,5.0),(3.6,5.0)):
        s.box(u-0.11,u+0.11,v-0.11,v+0.11,0,EAVE,"trim")     # corner boards

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Reassigned footprint (see match); awaiting independent judge. Entry/chimney detail simplified.')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-independent-re-judge"}))

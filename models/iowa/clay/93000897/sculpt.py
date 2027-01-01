#!/usr/bin/env python3
"""Kirchner, Philip and Anna Parrish, Log House (93000897). Bespoke sculpt from nomination Section 7 + photos
(cache-first NPS pdfhost; see README for evidence, match decision and gaps).
Footprint 4f9f493b-4fb3-484d-974c-b4da54053ec1 v4 (Overture 2026-12-16.0), anchor = ring
vertex-mean, unverified. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures. Stage-5 fix held pending independent re-judge."""
FOOTPRINTS=[
 {'gersId': '4f9f493b-4fb3-484d-974c-b4da54053ec1', 'version': 4, 'outline': [[-95.347232, 42.92846], [-95.347289, 42.928456], [-95.347283, 42.928406], [-95.347225, 42.928409], [-95.347232, 42.92846]]},
]
import math, sys
from pathlib import Path
REF = "93000897"; NAME = 'Kirchner, Philip and Anna Parrish, Log House'
GERS = "4f9f493b-4fb3-484d-974c-b4da54053ec1"
ANG = -4; EAVE = 2.7; TOTAL = 4.7
WALL = [0.46, 0.34, 0.23, 1]; ROOF = [0.36, 0.3, 0.24, 1]
ACCENT = [0.2, 0.24, 0.28, 1]; TEXTURE = "wood"
ANCHOR = (-95.34725725, 42.92843275)
WKB = "01030000000100000005000000fb07910c39d657c074d2fbc6d7764540ad50a4fb39d657c032e36da5d77645403cdd79e239d657c081b4ff01d6764540a1d634ef38d657c0f2272a1bd6764540fb07910c39d657c074d2fbc6d7764540"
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
    s.walls(-2.9,2.9,-2.5,2.5,0,EAVE)                        # one-room log walls, gables E/W
    s.roof_gable(-2.9,2.9,-2.5,2.5,EAVE,4.65,axis="u",over=0.3)  # wood-shingle gable, no chimney
def openings(s):
    Ef=((2.9,-2.5),(2.9,2.5)); Wf=((-2.9,2.5),(-2.9,-2.5))
    doorbox(s,Ef,0.36,0.95,0.12,2.05,mat="roof"); winbox(s,Ef,0.72,0.78,1.05,2.05)   # east front door+window
    doorbox(s,Wf,0.5,0.95,0.12,2.05,mat="roof")              # west centre door
    winbox(s,((-2.9,-2.5),(2.9,-2.5)),0.5,0.78,1.05,2.05)    # south centre window; north blind
    winbox(s,Ef,0.5,0.66,3.15,3.95); winbox(s,Wf,0.5,0.66,3.15,3.95)  # loft gable windows
def refinement(s):
    s.band(-2.9,2.9,-2.5,2.5,0,0.28,mat="roof",off=0.08)     # low stone/concrete skirt
    for h in (0.72,1.17,1.62,2.07):                          # log courses / chinking lines
        s.band(-2.9,2.9,-2.5,2.5,h,h+0.07,mat="trim",off=0.045)
    for u,v in ((-2.9,-2.5),(2.9,-2.5),(-2.9,2.5),(2.9,2.5)):
        for h in (0.55,1.25,1.95,2.5):
            s.box(u-0.17,u+0.17,v-0.17,v+0.17,h,h+0.2,"wall")  # protruding log ends

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Reassigned small cabin footprint, identity assumptive/unverified; awaiting independent judge.')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-independent-re-judge"}))

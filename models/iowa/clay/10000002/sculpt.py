#!/usr/bin/env python3
"""Spencer High School and Auditorium (10000002). Bespoke sculpt from nomination Section 7 + photos
(cache-first NPS pdfhost; see README for evidence, match decision and gaps).
Footprint 7f7fa961-6e41-43f8-9760-64638a7f53d8 v2 (Overture 2026-12-16.0), anchor = ring
vertex-mean, unverified. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures. Stage-5 fix held pending independent re-judge."""
FOOTPRINTS=[
 {'gersId': '7f7fa961-6e41-43f8-9760-64638a7f53d8', 'version': 2, 'outline': [[-95.143232, 43.1431013], [-95.1427196, 43.1431238], [-95.1427504, 43.1434974], [-95.1432628, 43.1434749], [-95.143232, 43.1431013]]},
]
import math, sys
from pathlib import Path
REF = "10000002"; NAME = 'Spencer High School and Auditorium'
GERS = "7f7fa961-6e41-43f8-9760-64638a7f53d8"
ANG = 3; EAVE = 12.5; TOTAL = 13.3
WALL = [0.5, 0.3, 0.22, 1]; ROOF = [0.28, 0.27, 0.26, 1]
ACCENT = [0.32, 0.2, 0.28, 1]; TEXTURE = "brick"  # accent = deep-purple first-floor brick
ANCHOR = (-95.1429912, 43.14329935)
WKB = "0103000000010000000500000067ef8cb62ac957c0eec1b52451924540e39f635122c957c0be2374e1519245406bdf92d222c957c0d007701f5e924540f02ebc372bc957c000a6b1625d92454067ef8cb62ac957c0eec1b52451924540"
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
    # Split masses with recessed link; depth capped at auditorium 111 ft (33.8 m).
    s.walls(-21,-1.6,-13.8,20,0,4.35,mat="accent")           # 1914 school, purple first floor
    s.walls(-21,-1.6,-13.8,20,4.35,EAVE)                     # brown brick above
    s.walls(0,21,-13.8,20,0,4.35,mat="accent")               # 1937 auditorium, east
    s.walls(0,21,-13.8,20,4.35,EAVE)
    s.walls(-1.6,0,-12,17,0,11.0)                            # recessed link/reveal between masses
    s.box(-21.2,-1.4,-14,20.2,EAVE-0.15,EAVE,"roof")         # separate flat roofs
    s.box(-0.2,21.2,-14,20.2,EAVE-0.15,EAVE,"roof")
    s.walls(-16,-6.5,20,21.3,0,4.35,mat="accent")            # school centre section jutting north
    s.walls(-16,-6.5,20,21.3,4.35,13.1)                      # raised centre parapet
    s.walls(5.5,15.5,20,21.3,0,13.1,mat="trim")              # auditorium stone centre brought forward
    s.box(-16.2,-6.3,19.9,21.5,13.0,13.3,"trim"); s.box(5.3,15.7,19.9,21.5,13.0,13.3,"trim")
def openings(s):
    N=((-21,20),(-1.6,20)); J=((-16,21.3),(-6.5,21.3))
    for i in range(9):                                       # regular nine-bay north front, school
        u=-19.6+i*2.05
        seg,tt=(J,(u+16)/9.5) if -16<u<-6.5 else (N,(u+21)/19.4)
        for h0,h1 in ((1.3,3.6),(5.0,7.6),(8.9,11.4)): winbox(s,seg,tt,1.15,h0,h1,glass="roof")
    for u in (-14.5,-8.0): doorbox(s,J,(u+16)/9.5,1.7,0.25,3.1,mat="roof")  # two north entrances
    NA=((0,20),(21,20)); SA=((5.5,21.3),(15.5,21.3))
    for u in (7.2,10.5,13.8):
        tt=(u-5.5)/10; doorbox(s,SA,tt,2.0,0.25,3.3,mat="roof")  # three stone-centre door sets
        s.steps(SA,tt,w=2.6,top=0.3,n=3)
        for h0,h1 in ((5.0,7.6),(8.9,11.4)): winbox(s,SA,tt,1.5,h0,h1,glass="roof")
    for u in (2.2,18.8):
        for h0,h1 in ((1.3,3.6),(5.0,7.6),(8.9,11.4)): winbox(s,NA,u/21,1.1,h0,h1,glass="roof")
    E=((21,-13.8),(21,20)); W=((-21,20),(-21,-13.8)); Sf=((21,-13.8),(-21,-13.8))
    for v in (-9,-2.5,4,10.5,16.5):                          # east tall window pairs
        for dv in (-0.85,0.85):
            for h0,h1 in ((1.3,3.9),(5.0,7.9),(8.9,11.5)):
                winbox(s,E,(v+dv+13.8)/33.8,1.1,h0,h1,glass="roof")
        for h0,h1 in ((1.3,3.6),(5.0,7.6),(8.9,11.4)):
            winbox(s,W,(20-v)/33.8,1.15,h0,h1,glass="roof")
    for i in range(12):
        u=-18.5+i*3.35
        for h0,h1 in ((1.3,3.6),(5.0,7.6),(8.9,11.4)): winbox(s,Sf,(21-u)/42,1.15,h0,h1,glass="roof")
def refinement(s):
    for h in (0.95,4.35,8.35,11.95):                         # stone belt courses, per mass
        s.band(-21,-1.6,-13.8,20,h,h+0.34,off=0.09); s.band(0,21,-13.8,20,h,h+0.34,off=0.09)
    for u0,u1 in ((-21,-1.6),(0,21)):                        # parapets, per mass
        s.band(u0,u1,-13.8,20,EAVE,12.95,mat="wall",off=0.1); s.band(u0,u1,-13.8,20,12.95,13.18,off=0.16)
    s.box(-14.5,-8,21.3,21.55,11.7,12.45,"trim")             # HIGH SCHOOL sign band on centre jut
    s.box(6.5,14.5,21.3,21.55,11.7,12.45,"trim")             # auditorium sign band on stone centre
    for u in (3.6,17.4):                                     # stone shields flanking stone centre
        s.win(((u-0.8,20.05),(u+0.8,20.05)),0.5,0.85,4.6,5.45,"disc",mat="trim")
    s.chimney(-17,-9,EAVE,14.6,w=1.1,mat="wall")

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Reassigned merged school+auditorium footprint, depth overstated; Photos PDF not digitized, form from Section 7 text only.')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-independent-re-judge"}))

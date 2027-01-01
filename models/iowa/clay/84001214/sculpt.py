#!/usr/bin/env python3
"""Adams-Higgins House (84001214). Bespoke sculpt from nomination Section 7 + photos
(cache-first NPS pdfhost; see README for evidence, match decision and gaps).
Footprint 4dd4573a-e4f1-48e7-abb7-60644440fce4 v4 (Overture 2026-12-16.0), anchor = ring
vertex-mean, unverified. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures. Stage-5 fix held pending independent re-judge."""
FOOTPRINTS=[
 {'gersId': '4dd4573a-e4f1-48e7-abb7-60644440fce4', 'version': 4, 'outline': [[-95.1460621, 43.1502131], [-95.1460299, 43.1502135], [-95.1460285, 43.1501509], [-95.145755, 43.1501542], [-95.1457582, 43.1502931], [-95.1459217, 43.1502911], [-95.1459222, 43.1503137], [-95.1460644, 43.1503119], [-95.1460621, 43.1502131]]},
]
import math, sys
from pathlib import Path
REF = "84001214"; NAME = 'Adams-Higgins House'
GERS = "4dd4573a-e4f1-48e7-abb7-60644440fce4"
ANG = 0; EAVE = 8.6; TOTAL = 12.4
WALL = [0.9, 0.87, 0.79, 1]; ROOF = [0.44, 0.37, 0.32, 1]  # warm grey-brown; chimneys in this mat read brick
ACCENT = [0.22, 0.26, 0.32, 1]; TEXTURE = "clapboard"
ANCHOR = (-95.14594275, 43.15024269)
WKB = "01030000000100000009000000d8abd91459c957c024f7cf2e3a9345403e2fcb8d58c957c077f52a323a9345402cf2eb8758c957c0847b0a25389345409f8ec70c54c957c0b42db94038934540ed87331a54c957c040a8e6cd3c934540b651f8c756c957c09fb01fbd3c934540aa3011ca56c957c004d2b47a3d93454008477f1e59c957c08d599b6b3d934540d8abd91459c957c024f7cf2e3a934540"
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
    s.walls(-6,7,-8,6,0,EAVE)                                # 56x34 ft core, east front at u=7
    s.roof_hip(-6,7,-8,6,EAVE,12.0,4.2)                      # broad-eaved hip, dormered
    s.walls(-11,-6,-5,3,0,3.6)                               # west rear addition
    s.roof_gable(-11,-6,-5,3,3.6,5.2,axis="u")
    s.box(7,10.6,-5,-1,0,1.25,"trim")                        # high portico deck/piers
    s.box(6.8,10.9,-5.4,-0.6,7.55,8.25,"trim")               # portico entablature
    s.B.g.triangle("trim",P(s.T(10.85,-5.4),8.25),P(s.T(10.85,-0.6),8.25),P(s.T(10.85,-3),9.7))
    s.B.g.triangle("wall",P(s.T(7.0,-0.6),8.25),P(s.T(7.0,-5.4),8.25),P(s.T(7.0,-3),9.7))
    s.B.roof_quad("roof",(s.T(10.85,-5.4),8.25),(s.T(7.0,-5.4),8.25),(s.T(7.0,-3),9.7),(s.T(10.85,-3),9.7))
    s.B.roof_quad("roof",(s.T(7.0,-0.6),8.25),(s.T(10.85,-0.6),8.25),(s.T(10.85,-3),9.7),(s.T(7.0,-3),9.7))
    s.walls(7,7.85,1.2,3.6,0,7.5)                            # square-cut east bay, north of portico
    s.box(6.9,8.0,1.05,3.75,7.5,7.85,"roof")                 # bay cap
    s.walls(-2,6,-10.6,-8,0,3.3)                             # south sun porch
    s.roof_hip(-2,6,-10.6,-8,3.3,4.35,1.1)
    s.box(-2,6,6,8.7,3.15,3.5,"roof")                        # north porte-cochere pergola roof
def openings(s):
    for v in (-4.9,-3.63,-2.37,-1.1):                       # four fluted Ionic columns, full spread
        s.column(10.15,v,1.25,7.55,r=0.42)
        s.box(9.7,10.6,v-0.45,v+0.45,0,1.25,"trim")          # tall square piers under high deck
    Ef=((7,-8),(7,6))
    doorbox(s,Ef,5/14,1.5,1.25,3.9); s.steps(Ef,5/14,w=2.4,top=1.25,n=4)
    for v in (-6.8,-0.2,4.9):
        t=(v+8)/14; winbox(s,Ef,t,1.15,1.5,3.9); winbox(s,Ef,t,1.15,4.9,7.5)
    winbox(s,Ef,5/14,1.7,4.9,7.5)                           # balcony bay window
    winbox(s,((7.85,1.2),(7.85,3.6)),0.5,1.5,1.5,3.9)        # east bay windows
    winbox(s,((7.85,1.2),(7.85,3.6)),0.5,1.5,4.9,7.1)
    Nf=((-6,6),(7,6)); Sf=((7,-8),(-6,-8))
    for u in (-4,-0.5,3,5.8):
        winbox(s,Nf,(u+6)/13,1.1,1.5,3.9); winbox(s,Nf,(u+6)/13,1.1,4.9,7.5)
        winbox(s,Sf,(7-u)/13,1.1,4.9,7.5)
    for u in (-0.5,2,4.5): winbox(s,((-2,-10.6),(6,-10.6)),(u+2)/8,1.5,0.7,2.9)  # sun-porch glazing
    for u in (-1,2.5,5.5): s.column(u,8.35,0,3.15,r=0.16)    # porte-cochere posts
    for u,v,face in ((3.2,-6.2,"S"),(3.2,4.2,"N"),(5.6,-1,"E")):  # dormers, regular sash
        if face in "SN":
            sgn=1 if face=="S" else -1; v1=v+sgn*1.5
            s.walls(u-0.62,u+0.62,min(v,v1),max(v,v1),7.4,8.95,sides="EW"+face)
            s.roof_gable(u-0.62,u+0.62,min(v,v1),max(v,v1),8.95,9.64,axis="v",over=0.12)
            winbox(s,((u-0.62,v),(u+0.62,v)),0.5,0.78,7.65,8.8)
        else:
            s.walls(u-1.5,u,v-0.62,v+0.62,7.4,8.95,sides="NSE")
            s.roof_gable(u-1.5,u,v-0.62,v+0.62,8.95,9.64,axis="u",over=0.12)
            winbox(s,((u,v-0.62),(u,v+0.62)),0.5,0.78,7.65,8.8)
def refinement(s):
    s.band(-6,7,-8,6,0,0.85,mat="trim",off=0.08)             # ashlar foundation
    s.band(-6,7,-8,6,4.35,4.62,off=0.07); s.band(-6,7,-8,6,8.25,8.62,off=0.12)
    s.box(7,10.6,-5,-1,4.5,4.68,"trim")                      # balcony slab
    s.box(10.35,10.6,-5,-1,5.35,5.52,"trim")                 # balcony top rail, front
    s.box(7,10.6,-5.12,-4.88,5.35,5.52,"trim"); s.box(7,10.6,-1.12,-0.88,5.35,5.52,"trim")
    for i in range(9): s.box(10.42,10.53,-4.8+i*0.45,-4.68+i*0.45,4.68,5.35,"trim")  # balusters
    s.chimney(0.5,6.35,0,11.6,w=0.95,mat="roof")             # north exterior brick chimney
    s.chimney(-2.5,-1,9.5,TOTAL,w=0.85,mat="roof")           # brick chimney
    s.brackets(((-6,-8),(7,-8)),8.25,n=10); s.brackets(((-6,6),(7,6)),8.25,n=10)

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Merged/oversize outline vs documented plan; playhouse not modelled; awaiting independent judge.')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-independent-re-judge"}))

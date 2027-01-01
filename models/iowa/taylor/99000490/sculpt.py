#!/usr/bin/env python3
"""Lenox Round Barn (99000490). ca.1905-07 true round barn, moved/reassembled 1998 on Taylor County Historical Museum grounds: 201 ft 7 in circumference, 64 ft diameter, 55 ft high, clear-span conical roof, 20 ft diameter cupola with vertical windows, lightning rod through round wooden ball, centre drive with large rolling doors at each end, red-cedar shingle roof, painted yellow with dark green trim. Photos: low cylindrical board wall with small square windows, steep conical roof, round cupola.
Match: Top candidate kept: Overture name exactly 'Lenox Round Barn', agricultural/barn, 19.4 m diameter vs documented 64 ft (19.5 m). footprint_problem: none. Anchor unverified (vertex-mean).
u east, v north. Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '5e0cdbc3-5bfd-46b2-84aa-9cd6a4913f40', 'version': 2, 'outline': [[-94.7288994, 40.6777714], [-94.7289238, 40.6777943], [-94.7289568, 40.6778098], [-94.7289948, 40.6778162], [-94.7290334, 40.6778127], [-94.7290682, 40.6777997], [-94.7290955, 40.6777786], [-94.729112, 40.677752], [-94.7291159, 40.6777226], [-94.7291068, 40.677694], [-94.7290858, 40.6776692], [-94.7290551, 40.6776511], [-94.7290203, 40.677642], [-94.7289835, 40.6776417], [-94.7289484, 40.6776501], [-94.7289186, 40.6776664], [-94.728897, 40.6776891], [-94.7288859, 40.6777157], [-94.7288864, 40.6777436], [-94.7288994, 40.6777714]]},
]
import math, sys
from pathlib import Path
REF = "99000490"; NAME = 'Lenox Round Barn'
GERS = "5e0cdbc3-5bfd-46b2-84aa-9cd6a4913f40"
ANG = 0; EAVE = 6.0; TOTAL = 16.8
WALL = [0.85, 0.68, 0.28, 1]; ROOF = [0.45, 0.36, 0.28, 1]
ACCENT = [0.12, 0.28, 0.2, 1]; TEXTURE = "wood"
ANCHOR = (-94.72899935, 40.67772738)
WKB = "01030000000100000014000000bd44ab49a6ae57c002959636c1564440ab9102b0a6ae57c026f5aff6c1564440990c6c3aa7ae57c043f4b578c25644400f3dced9a7ae57c079d965aec256444045acb47ba8ae57c01fa80991c25644406ee3aa0da9ae57c08b5efc23c25644404a0a2c80a9ae57c0df76fc72c1564440c1c760c5a9ae57c03866d993c0564440975fbcd5a9ae57c04b61399dbf564440a35291afa9ae57c004594fadbe56444097be7c57a9ae57c0d4c045ddbd564440d9deb8d6a8ae57c0994c7045bd564440b0a7c244a8ae57c0b1321af9bc564440b6f468aaa7ae57c0f3f395f6bc5644402d9e3017a7ae57c0c9d00c3dbd5644408d1c339aa6ae57c08dccc8c5bd564440c3499a3fa6ae57c087ad3484be564440fec00b11a6ae57c02dbe5763bf564440f29f2413a6ae57c06289624dc0564440bd44ab49a6ae57c002959636c1564440"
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
    s = UVSculptor(PTS, T, _th, gable_panel_step=1.2)
    s.B.c = s.T(0, 0)
    return s

def _strips(s,seg,t,w,h0,h1,mat,off,n=4):
    # regular rectangle as vertical strips: no bowtie/X fan overdraw in render
    a,b=s.T(*seg[0]),s.T(*seg[1])
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(n):
        tt=t+((i+0.5)/n-0.5)*w/L
        s.B.poly(a,b,tt,w/n,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
def win(s,seg,t,w,h0,h1,kind="rect",mat="accent"):
    if kind=="arch":
        a,b=s.T(*seg[0]),s.T(*seg[1]); r=w/2; spring=h1-r*0.55
        o=[(-.5,h0-0.05),(.5,h0-0.05),(.5,spring)]+[(0.5*math.cos(math.pi*i/8),spring+(r+0.14)*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-.5,spring)]
        s.B.poly(a,b,t,w+0.3,o,"trim",0.045)
        _strips(s,seg,t,w,h0,spring,mat,0.085)
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
        for i in range(5):
            x=((i+0.5)/5-0.5)*w; top=spring+math.sqrt(max(0.01,r*r-x*x))*0.82
            _strips(s,seg,t+x/L,w/5,spring,top,mat,0.085,n=1)
        _strips(s,seg,t,0.07,h0,h1-0.2,"trim",0.11,n=1)
        _strips(s,seg,t,w+0.24,h0-0.14,h0-0.02,"trim",0.11)
    elif kind=="door":
        _strips(s,seg,t,w+0.22,h0-0.04,h1+0.08,"trim",0.06)
        _strips(s,seg,t,w,h0,h1,"accent",0.085)
        _strips(s,seg,t,w*0.62,h1-0.85,h1-0.18,"trim",0.11)
        if w>1.3: _strips(s,seg,t,0.08,h0,h1,"trim",0.11,n=1)
    elif kind=="disc":  # square clock face, regular strips
        _strips(s,seg,t,w+0.24,h0-0.1,h1+0.1,"trim",0.06)
        _strips(s,seg,t,w,h0,h1,"accent",0.085)
        _strips(s,seg,t,0.09,(h0+h1)/2,h1-0.15,"trim",0.11,n=1)
        _strips(s,seg,t,w*0.55,(h0+h1)/2-0.045,(h0+h1)/2+0.045,"trim",0.11)
    else:
        _strips(s,seg,t,w+0.22,h0-0.07,h1+0.07,"trim",0.06)
        _strips(s,seg,t,w,h0,h1,mat,0.085)
        _strips(s,seg,t,w,(h0+h1)/2-0.04,(h0+h1)/2+0.04,"trim",0.11)
        _strips(s,seg,t,0.07,h0,h1,"trim",0.11,n=1)

def massing(s):
    s.cyl(0,0,9.7,0,EAVE,mat="wall",seg=36)
    s.cone(0,0,10.15,EAVE,13.9,mat="roof",seg=36)
    s.cyl(0,0,3.05,13.1,15.7,mat="wall",seg=24)   # 20 ft cupola
    s.cone(0,0,3.45,15.7,16.8,mat="roof",seg=24)
    s.cyl(0,0,0.28,16.8,17.15,mat="trim",seg=8)   # wooden ball / rod base
    s.cyl(0,0,0.05,17.1,17.9,mat="accent",seg=6)  # lightning rod
def _tangent(deg,r):
    a=math.radians(deg); c=(r*math.cos(a),r*math.sin(a)); t=(-math.sin(a),math.cos(a))
    return ((c[0]-t[0]*2,c[1]-t[1]*2),(c[0]+t[0]*2,c[1]+t[1]*2))
def openings(s):
    for deg in (30,60,90,120,150,210,240,270,300,330):
        win(s,_tangent(deg,9.72),0.5,0.95,2.3,3.5)          # small square wall windows
    for deg in (0,180):                                      # rolling drive doors, each end
        win(s,_tangent(deg,9.74),0.5,4.6,0.15,4.9,mat="accent")
    for deg in range(0,360,30):
        win(s,_tangent(deg,3.07),0.5,0.85,13.9,15.2)         # cupola windows
def refinement(s):
    s.cyl(0,0,9.78,0,0.55,mat="trim",seg=36)                 # concrete foundation ring
    s.cyl(0,0,9.82,5.65,6.05,mat="accent",seg=36)            # dark green eave trim
    s.cyl(0,0,3.18,15.45,15.72,mat="accent",seg=24)

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Lenox Round Barn: eave 6.0 m, total 16.8 m; held pending judge; footprint_problem none.')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=3, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 3, "status": "held-pending-judge"}))

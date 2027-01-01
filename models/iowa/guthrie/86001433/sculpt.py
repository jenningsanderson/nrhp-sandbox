#!/usr/bin/env python3
"""Octagon Barn, Richland Township, off IA 141, Jamaica vicinity (86001433). Evidence: Iowa Site Inventory text + 1979 photo viewed. 1881 Coffin-type octagon barn, approx 70 ft diameter, 28 ft on a side, bank barn with drive to loft floor, modified hip roof, wood shingles, cupola missing, horizontal sawed wood siding, heavy timber interlocking frame, stone foundation, general-purpose use. Photo east view: tall dark walls, white corner boards, tall narrow loft windows with white trim, small square lower windows, broad modified-hip roof to small flat top.
Match/footprint: see README (footprintProblem recorded there, never unchecked).
Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[{'gersId': '655f211a-7ade-4bad-8de8-95584519e0b5', 'version': 1, 'outline': [[-94.336477, 41.823126], [-94.336288, 41.823125], [-94.336287, 41.823253], [-94.336476, 41.823254], [-94.336477, 41.823126]]}]
import math, sys
from pathlib import Path
REF='86001433'; NAME='Octagon Barn, Richland Township'; GERS='655f211a-7ade-4bad-8de8-95584519e0b5'
EAVE=7.0; TOTAL=10.85
WALL=[0.36, 0.22, 0.17, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.85, 0.83, 0.78, 1]; TEXTURE='clapboard'
ANCHOR=(-94.336382, 41.8231895)
WKB='01030000000100000005000000ccb6d3d6889557c0603e59315ce9444062821abe859557c08fc2f5285ce944407ac4e8b9859557c0bdaab35a60e94440e4f8a1d2889557c08d26176360e94440ccb6d3d6889557c0603e59315ce94440'
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,1.2])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(0)
def _sculptor(): return UVSculptor(PTS,T,_th,gable_panel_step=1.2)
def _strips(s,seg,t,w,h0,h1,mat,off,n=4):
    a,b=s.T(*seg[0]),s.T(*seg[1])
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(n):
        tt=t+((i+0.5)/n-0.5)*w/L
        s.B.poly(a,b,tt,w/n,[(-.5,h0),(.5,h0),(.5,h1),(-.5,h1)],mat,off)
def R(s,seg,t,w,h0,h1,mat="accent"):
    _strips(s,seg,t,w+0.22,h0-0.07,h1+0.07,"trim",0.06)
    _strips(s,seg,t,w,h0,h1,mat,0.085)
    _strips(s,seg,t,w,(h0+h1)/2-0.04,(h0+h1)/2+0.04,"trim",0.11)
    _strips(s,seg,t,0.07,h0,h1,"trim",0.11,n=1)
def D(s,seg,t,w,h0,h1):
    _strips(s,seg,t,w+0.22,h0-0.04,h1+0.08,"trim",0.06)
    _strips(s,seg,t,w,h0,h1,"accent",0.085)
    _strips(s,seg,t,w*0.62,h1-0.85,h1-0.18,"trim",0.11)
    if w>1.3: _strips(s,seg,t,0.08,h0,h1,"trim",0.11,n=1)
def A(s,seg,t,w,h0,h1,mat="accent"):
    a,b=s.T(*seg[0]),s.T(*seg[1]); r=w/2; spring=h1-r*0.8
    o=[(-.5,h0-0.05),(.5,h0-0.05),(.5,spring)]+[(0.5*math.cos(math.pi*i/8),spring+(r+0.14)*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-.5,spring)]
    s.B.poly(a,b,t,w+0.3,o,"trim",0.045)
    _strips(s,seg,t,w,h0,spring,mat,0.085)
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]) or 1
    for i in range(5):
        x=((i+0.5)/5-0.5)*w; top=spring+math.sqrt(max(0.01,r*r-x*x))*0.8
        _strips(s,seg,t+x/L,w/5,spring,top,mat,0.085,n=1)
    _strips(s,seg,t,0.07,h0,h1-0.2,"trim",0.11,n=1)
    _strips(s,seg,t,w+0.24,h0-0.14,h0-0.02,"trim",0.11)

OCT=[(7.6*math.cos(math.radians(22.5+45*i)),7.1*math.sin(math.radians(22.5+45*i))) for i in range(8)]
def massing(s):
    s.prism(OCT,0,7.0,mat="wall")                         # octagonal walls
    top=[(2.7*math.cos(math.radians(22.5+45*i)),2.55*math.sin(math.radians(22.5+45*i))) for i in range(8)]
    s.prism([(x*1.035,y*1.035) for x,y in OCT],6.82,7.08,mat="roof")  # eave band (stage 5)
    for i in range(8):  # modified hip flattened: straight planes to larger small flat top (stage 5)
        a,b=OCT[i],OCT[(i+1)%8]
        a2=[a[0]*0.68,a[1]*0.68]; b2=[b[0]*0.68,b[1]*0.68]
        s.B.roof_quad("roof",(list(a),7.0),(list(b),7.0),(b2,9.0),(a2,9.0))
        s.B.roof_quad("roof",(a2,9.0),(b2,9.0),(list(top[(i+1)%8]),10.6),(list(top[i]),10.6))
    s.prism(top,10.6,10.85,mat="roof",cap="roof")         # flat top, cupola missing (do not add)
    s.box(6.8,10.5,-2.2,2.2,0,1.1,"trim")                 # bank drive to loft, east
def openings(s):
    for i in range(8):
        seg=(OCT[i],OCT[(i+1)%8])
        if i==0:                                          # east loft drive door
            _strips(s,seg,0.5,2.6,1.1,4.6,"roof",0.07,n=6)
            _strips(s,seg,0.5,2.6,2.8,2.92,"trim",0.1,n=6)
        else:
            # tall narrow dark sash, white trim only (stage 5; was bright white louvres)
            R(s,seg,0.32,0.7,3.4,6.1,mat="roof"); R(s,seg,0.68,0.7,3.4,6.1,mat="roof")
        R(s,seg,0.5,0.7,0.85,1.65,mat="roof")             # small square lower window, dark sash
def refinement(s):
    s.prism([(x*1.015,y*1.015) for x,y in OCT],0,0.8,mat="trim")  # stone foundation
    for (u,v) in OCT: s.column(u,v,0.8,7.0,r=0.14,mat="trim")     # white corner boards
    for i in range(8):
        seg=(OCT[i],OCT[(i+1)%8])
        for h in (1.8,2.8,3.8,4.8,5.8,6.7): s.seg(seg[0],seg[1],h,h+0.06,"roof",0.03)  # siding lines

def build():
    s=_sculptor(); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Octagon Barn, Richland Township: eave 7.0 m, total 10.85 m; held pending re-judge (stage 5); footprint_problem wrong-shape.')
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"held-pending-re-judge","footprintProblem":'wrong-shape'}))

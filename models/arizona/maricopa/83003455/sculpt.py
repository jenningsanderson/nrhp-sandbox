#!/usr/bin/env python3
"""Concrete Block House (83003455), 614 N. 4th Ave., Phoenix.
Evidence read/viewed: Inventory form in Photos PDF Section 7 + inset photo (Text not digitized). Duplicate of 618 N 4th Ave: bungalow, porch entire street facade, hipped roof over main+porch, classical architrave on four square Tuscan columns, hipped dormer louvered ventilators street slope, solid porch railing, steps stepped cheek blocks, rectangular openings concrete lintels/sills, double-hung, diamond beveled lights porch windows, pressed concrete block simulating stone running bond.
MATCH: REASSIGNED: nearest 864m2 h10.8 merged apartment block (demolished twin 618-620 site) rejected; chosen remaining 179m2 cottage footprint score8.6 dist31.4, twin demolished/delisted cited, size/form convergence. identity_held; duplicate GERS with removed 83003457 flagged, that ref not sculpted.
Frame: u at 0deg, modelled bounds u -7.7..11.3, v -6.3..4.3 m about anchor
(footprint ring vertex-mean, never NRHP point); openings on modelled walls only,
panelized <=1.6m, proud trim backing + dark glass. No procedural generator;
explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83003455"; NAME="Concrete Block House"; GERS="115eb1ea-c798-495e-9b1d-0ebf440c1f42"
ANG=0; EAVE=3.6; TOTAL=6.2
U0=-7.7; U1=11.3; V0=-6.3; V1=4.3; CU=1.8; CV=-1.0
WALL=[0.74, 0.70, 0.62, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.17, 0.19, 0.21, 1]; TEXTURE="stone"  # pressed concrete block, stone simulation, running bond
ANCHOR=(-112.07924980,33.45532860)
FOOTPRINTS=[
 {'gersId': '115eb1ea-c798-495e-9b1d-0ebf440c1f42', 'version': 2, 'outline': [[-112.0793282, 33.4553642], [-112.0793282, 33.4552752], [-112.0791322, 33.4552752], [-112.0791322, 33.4553642], [-112.0793282, 33.4553642]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Frame
FR=Frame(0,0,ANG,panel=[True,1.6])
PTS=footprint_from_wkb("01030000000100000005000000a32996b613055cc07562c55f49ba4040a32996b613055cc006572f7546ba4040e0c3808010055cc006572f7546ba4040e0c3808010055cc07562c55f49ba4040a32996b613055cc07562c55f49ba4040",-112.07924980,33.45532860)
T,_th=uv_transform(ANG)

def _bx(s,cu,cv,w,d,h0,h1,mat,yawdeg):
    x,y=s.T(cu,cv); s.B.g.box(mat,[x,(h0+h1)/2,-y],[w,h1-h0,d],yaw=-math.radians(yawdeg))
def _panel_bx(s,cu,cv,w,d,h0,h1,mat,yawdeg):
    # panelize any box range into <=1.6m panels along its long axis
    if w>=d and w>1.6:
        n=max(1,math.ceil(w/1.6)); a=math.radians(yawdeg-ANG)
        for i in range(n):
            off=-w/2+w*(i+0.5)/n
            _bx(s,cu+off*math.cos(a),cv+off*math.sin(a),w/n-0.015,d,h0,h1,mat,yawdeg)
    elif d>1.6:
        n=max(1,math.ceil(d/1.6)); a=math.radians(yawdeg-ANG)
        for i in range(n):
            off=-d/2+d*(i+0.5)/n
            _bx(s,cu-off*math.sin(a),cv+off*math.cos(a),w,d/n-0.015,h0,h1,mat,yawdeg)
    else:
        _bx(s,cu,cv,w,d,h0,h1,mat,yawdeg)
def _install(s):
    orig_seg=s.seg
    def walls(u0,u1,v0,v1,h0,h1,mat="wall",sides="NESW"):
        segs=[]
        if "N" in sides: segs.append(((u0,v1),(u1,v1)))
        if "S" in sides: segs.append(((u1,v0),(u0,v0)))
        if "E" in sides: segs.append(((u1,v0),(u1,v1)))
        if "W" in sides: segs.append(((u0,v1),(u0,v0)))
        for a,b in segs:
            L=math.hypot(b[0]-a[0],b[1]-a[1]); n=max(1,math.ceil(L/1.6)); m=max(1,math.ceil(abs(h1-h0)/1.6))
            for i in range(n):
                aa=(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n)
                bb=(a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n)
                for j in range(m):
                    orig_seg(aa,bb,h0+(h1-h0)*j/m,h0+(h1-h0)*(j+1)/m,mat)
    s.walls=walls
    def box(u0,u1,v0,v1,h0,h1,mat="trim"):
        _panel_bx(s,(u0+u1)/2,(v0+v1)/2,abs(u1-u0),abs(v1-v0),h0,h1,mat,ANG)
    s.box=box
    def win(seg,t,w,h0,h1,kind="rect",mat="accent"):
        # flat strip-panel opening: proud trim backing + dark accent sub-panels
        a,b=seg; dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy) or 1
        ux,uy=dx/L,dy/L; nx,ny=uy,-ux
        cx,cy=a[0]+dx*t,a[1]+dy*t
        if (cx-CU)*nx+(cy-CV)*ny<0: nx,ny=-nx,-ny
        phi=math.degrees(math.atan2(dy,dx))
        def panel(off_along,off_out,ww,hh0,hh1,m):
            _panel_bx(s,cx+ux*off_along+nx*off_out,cy+uy*off_along+ny*off_out,ww,0.07,hh0,hh1,m,ANG+phi)
        panel(0,0.07,w+0.2,h0-0.08,h1+0.08,"trim")
        nw=max(1,math.ceil(w/1.1)); nh=max(1,math.ceil((h1-h0)/1.5))
        for i in range(nw):
            for j in range(nh):
                panel(-w/2+w*(i+0.5)/nw,0.145,w/nw-0.055,h0+(h1-h0)*j/nh+0.025,h0+(h1-h0)*(j+1)/nh-0.025,mat)
        if h1-h0>1.15: panel(0,0.19,w, (h0+h1)/2-0.04,(h0+h1)/2+0.04,"trim")
        if kind=="arch":
            for i in (1,2,3):
                ww=w*(1-i/4.2)
                panel(0,0.07,ww+0.16,h1+0.11*(i-1),h1+0.11*i,"trim")
                panel(0,0.145,ww,h1+0.11*(i-1)+0.015,h1+0.11*i-0.015,mat)
        if kind=="door":
            panel(0,0.19,0.09,h0,h1,"trim")
            panel(0,0.07,w+0.12,h1+0.1,h1+0.42,"trim")
            panel(0,0.145,w-0.06,h1+0.15,h1+0.37,mat)
        if kind=="disc":
            panel(0,0.19,w*0.55,h0+0.12,h1-0.12,"trim")
    s.win=win
    def band(u0,u1,v0,v1,h0,h1,mat="trim",off=0.06):
        d=off+0.05
        _panel_bx(s,(u0+u1)/2,v1+off/2,abs(u1-u0)+d,d,h0,h1,mat,ANG)
        _panel_bx(s,(u0+u1)/2,v0-off/2,abs(u1-u0)+d,d,h0,h1,mat,ANG)
        _panel_bx(s,u1+off/2,(v0+v1)/2,d,abs(v1-v0)+d,h0,h1,mat,ANG)
        _panel_bx(s,u0-off/2,(v0+v1)/2,d,abs(v1-v0)+d,h0,h1,mat,ANG)
    s.band=band
    def dormer(u,v,face,h_base,w=1.0,h=1.5,depth=1.3):
        if face in "SN":
            sgn=1 if face=="S" else -1; v1=v+sgn*depth
            walls(u-w/2,u+w/2,min(v,v1),max(v,v1),h_base,h_base+h,sides="EW"+face)
            FR.gable(s.B,u-w/2,u+w/2,min(v,v1),max(v,v1),h_base+h,h_base+h+w*0.55,axis="v",over=0.12)
            win(((u-w/2,v),(u+w/2,v)),0.5,w*0.62,h_base+0.25,h_base+h-0.15)
        else:
            sgn=1 if face=="W" else -1; u1=u+sgn*depth
            walls(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base,h_base+h,sides="NS"+face)
            FR.gable(s.B,min(u,u1),max(u,u1),v-w/2,v+w/2,h_base+h,h_base+h+w*0.55,axis="u",over=0.12)
            win(((u,v-w/2),(u,v+w/2)),0.5,w*0.62,h_base+0.25,h_base+h-0.15)
    s.dormer=dormer
    def rail(seg,h0,h1,n=9):
        a,b=seg; dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy)
        phi=math.degrees(math.atan2(dy,dx))
        _panel_bx(s,(a[0]+b[0])/2,(a[1]+b[1])/2,L,0.07,h1-0.08,h1,"trim",ANG+phi)
        for i in range(n):
            tt=(i+0.5)/n
            _bx(s,a[0]+dx*tt,a[1]+dy*tt,0.06,0.06,h0,h1-0.08,"trim",ANG+phi)
    s.rail=rail
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6,shed_v_step=1.6); s.B.c=tuple(T(CU,CV)); _install(s)
    # Stage 1: footprint lock + massing
    s.walls(-6.9,7.6,-5.5,3.5,0,3.6)
    s.walls(7.6,10.5,-5.5,3.5,0,0.85)  # solid porch railing, east street facade
    FR.hip(s.B,-6.9,10.5,-5.5,3.5,3.6,6.2,3.6,over=0.4)
    FR.slab(s.B,7.5,10.6,-5.6,3.6,0.0,0.22,mat='trim')  # porch deck
 
    # Stage 2: openings/features
    F=((7.6,-5.5),(7.6,3.5)); Bk=((-6.9,3.5),(-6.9,-5.5))
    N=((-6.9,3.5),(7.6,3.5)); S=((7.6,-5.5),(-6.9,-5.5))
    s.win(F,0.5,1.15,0.22,2.45,'door')
    for t in (0.16,0.34,0.68,0.86):
        s.win(F,t,1.15,1.0,2.8)
    for t in (0.18,0.42,0.66,0.88):
        s.win(N,t,1.0,1.05,2.75); s.win(S,t,1.0,1.05,2.75)
    for t in (0.28,0.72):
        s.win(Bk,t,1.0,1.05,2.75)
 
    # Stage 3: materials/refinement
    for v in (-5.1,-1.9,1.3,3.1):  # four square Tuscan porch columns, deck to architrave
        s.column(10.25,v,0.22,3.45,0.19)
    s.box(9.95,10.55,-5.6,3.6,3.28,3.62,mat='trim')  # classical architrave
    # Stage 5 fix: block coursing + diamond beveled porch lights + dormer louvers
    for hh in (0.85,1.7,2.55):  # pressed-block course lines round main block
        s.band(-6.9,7.6,-5.5,3.5,hh,hh+0.07,mat='trim',off=0.025)
    for t in (0.16,0.34,0.68,0.86):
        vv=-5.5+9.0*t
        FR.tri(s.B,(7.84,vv,2.25),(7.84,vv+0.32,1.9),(7.84,vv,1.55),mat='trim')
        FR.tri(s.B,(7.84,vv,2.25),(7.84,vv,1.55),(7.84,vv-0.32,1.9),mat='trim')
        s.box(7.58,7.82,vv-0.72,vv+0.72,2.82,2.98,mat='trim')  # projecting concrete lintel
        s.box(7.58,7.84,vv-0.68,vv+0.68,0.84,0.98,mat='trim')  # projecting concrete sill
    s.dormer(8.6,-1.0,'E',2.9,w=1.5,h=1.35,depth=1.9)  # hipped dormer, street slope
    for hh in (3.35,3.6,3.85):  # louver slats on dormer face
        s.box(8.58,8.78,-1.42,-0.58,hh,hh+0.09,mat='trim')
    s.chimney(-4.8,1.8,3.8,6.0,0.75,mat='wall')
    s.steps(((10.5,-5.5),(10.5,3.5)),0.5,w=2.0,top=0.35,n=2)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6/total 6.2m 1.5-story bungalow + hipped roof/dormer.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Celora Stoddard/Lon Harmon House (83003451), 801 N. 1st Ave., Phoenix.
Evidence read/viewed: Inventory form in Photos PDF Section 7 + inset photo viewed (Text not digitized). Two-story stucco Mission Revival, main mass surrounded by arcaded porch, hipped Spanish tile roof, porch arcade curvilinear parapet with dark projecting band, arched openings over solid railing with sill, centre entrance larger arch + parapet feature, curvilinear parapeted dormer with louvered ventilator on street slope, double-hung windows single/grouped.
MATCH: REASSIGNED: nearest narrow 5.7m strip h3.3 rejected as porch/ancillary; chosen 231m2 h8.6 two-story mass west, score33.1 dist6.9, size/height convergence. identity_held.
Frame: u at 0deg, modelled bounds u -13.3..7.6, v -6.6..7.4 m about anchor
(footprint ring vertex-mean, never NRHP point); openings on modelled walls only,
panelized <=1.6m, proud trim backing + dark glass. No procedural generator;
explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83003451"; NAME="Celora Stoddard/Lon Harmon House"; GERS="558b2928-876f-43ff-83eb-5685c7c4f096"
ANG=0; EAVE=6.6; TOTAL=9.2
U0=-13.3; U1=7.6; V0=-6.6; V1=7.4; CU=-2.8; CV=0.4
WALL=[0.88, 0.82, 0.7, 1]; ROOF=[0.58, 0.3, 0.2, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-112.07473917,33.45690725)
FOOTPRINTS=[
 {'gersId': '558b2928-876f-43ff-83eb-5685c7c4f096', 'version': 1, 'outline': [[-112.0747245, 33.456957], [-112.0748761, 33.4569585], [-112.0748776, 33.4568524], [-112.0747394, 33.456851], [-112.0747393, 33.4568622], [-112.0747005, 33.4568618], [-112.0747004, 33.4568695], [-112.0746629, 33.4568691], [-112.0746614, 33.4569703], [-112.0747243, 33.4569709], [-112.0747245, 33.456957]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Frame
FR=Frame(0,0,ANG,panel=[True,1.6])
PTS=footprint_from_wkb("0103000000010000000b00000070ed4449c8045cc0d25625917dba4040213020c5ca045cc08a90ba9d7dba4040fdcc6acbca045cc0b08cb2237aba404040aec387c8045cc08c12f4177aba4040764e5887c8045cc0aae3e7757aba4040ac1f9be4c7045cc056e58c727aba4040e1bf2fe4c7045cc01b8524b37aba40405f6ee646c7045cc0c786c9af7aba404082d19b40c7045cc025dfb6007eba4040db2d6e48c8045cc0a25cbf057eba404070ed4449c8045cc0d25625917dba4040",-112.07473917,33.45690725)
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
    s.walls(-12.4,1.2,-5.8,6.6,0,6.6)
    FR.hip(s.B,-12.4,1.2,-5.8,6.6,6.6,9.2,3.4,over=0.4)
    # Stage 5 fix: OPEN arcade - solid railing + piers + spandrel, no solid porch walls
    s.walls(6.45,6.8,-4.0,6.6,0,0.95)  # east solid railing
    s.walls(-12.4,6.8,-6.2,-5.85,0,0.95)  # south solid railing
    for v in (-4.0,-1.9,0.2,2.9,5.0,6.45):  # east arcade piers (wide centre entrance gap)
        s.box(6.42,6.85,v-0.24,v+0.24,0.95,3.3,mat='wall')
    for u in (-12.2,-9.2,-6.2,-3.2,-0.2,2.8,5.8):  # south arcade piers
        s.box(u-0.24,u+0.24,-6.25,-5.82,0.95,3.3,mat='wall')
    s.box(6.42,6.85,-4.0,6.6,2.8,3.3,mat='wall')  # east spandrel over arches
    s.box(-12.4,6.8,-6.25,-5.82,2.8,3.3,mat='wall')  # south spandrel
    for v in (-3.2,-1.05,1.55,3.95,5.7):  # stepped arch corbels between east piers
        s.box(6.45,6.82,v-0.85,v-0.45,2.45,2.8,mat='wall'); s.box(6.45,6.82,v+0.45,v+0.85,2.45,2.8,mat='wall')
    for u in (-10.7,-7.7,-4.7,-1.7,1.3,4.3):  # south arch corbels
        s.box(u-0.85,u-0.45,-6.22,-5.85,2.45,2.8,mat='wall'); s.box(u+0.45,u+0.85,-6.22,-5.85,2.45,2.8,mat='wall')
    FR.slab(s.B,1.0,7.0,-4.2,6.8,3.3,3.55,mat='trim')
    FR.slab(s.B,-12.6,7.0,-6.4,-3.8,3.3,3.55,mat='trim')
 
    # Stage 2: openings/features
    E=((6.8,-4.0),(6.8,6.6))
    # no applied dark arches: openings are the open arcade gaps above the railing
    Mu=((1.2,-4.0),(1.2,6.6)); Ms=((-12.4,-5.8),(1.2,-5.8))
    N=((-12.4,6.6),(1.2,6.6)); W=((-12.4,6.6),(-12.4,-5.8))
    for t in (0.2,0.5,0.8):
        s.win(Mu,t,1.0,3.9,5.9); s.win(N,t,1.0,1.1,2.9); s.win(N,t,1.0,3.9,5.9)
        s.win(W,t,1.0,1.1,2.9); s.win(W,t,1.0,3.9,5.9); s.win(Ms,t,1.0,3.9,5.9)
    for t in (0.18,0.82):  # ground openings on inner porch walls, seen through arcade
        s.win(Mu,t,0.95,1.05,2.75); s.win(Ms,t,0.95,1.05,2.75)
    s.win(Mu,0.5,1.25,0.12,2.85,'door')  # centre entrance behind larger arch
    s.win(Ms,0.5,0.95,1.05,2.75)
 
    # Stage 3: materials/refinement
    for i in range(10):  # curvilinear (sine) parapet, east porch - not stepped blocks
        v=-4.0+1.06*i; hh=3.82+0.34*math.sin(math.pi*(i+0.5)/2.5)**2
        if 0.2<v<2.9: hh+=0.38  # raised centre entrance feature
        s.box(6.52,6.92,v,v+1.06,3.55,hh,mat='wall')
    for i in range(16):  # curvilinear parapet, south porch
        u=-12.4+1.2*i; hh=3.82+0.34*math.sin(math.pi*(i+0.5)/3.2)**2
        s.box(u,u+1.2,-6.28,-5.88,3.55,hh,mat='wall')
    s.band(1.2,6.8,-6.2,6.6,3.32,3.56,mat='roof',off=0.08)  # dark projecting parapet band
    s.dormer(0.2,0.9,'E',5.6,w=1.25,h=1.35,depth=1.7)  # parapeted dormer, street slope
    s.chimney(-10.8,4.8,6.2,8.9,0.8,mat='wall')
    s.steps(E,0.5,w=2.2,top=0.4,n=2)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6/total 9.2m two-story + hipped tile roof; Overture h8.6 corroborates.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Dunlap, Charles H., House (83003466), 650 N. 1st Ave., Phoenix.
Evidence read/viewed: Inventory form in Photos PDF Section 7 + inset photo viewed toward W (Text not digitized; form text says 650 N 5th Ave, props 1st Ave). Stucco two-story Mission Revival reinforced concrete, main hipped Spanish-tile roof with hipped tile cupola, two tall battered chimneys, porch two street facades corner lot, porte-cochere interior side yard to two-story garage (not modelled), porch arcade flat roof stepped/curvilinear parapet infilled stucco panels large double-hung, front arcade five identical bays one porte-cochere, solid railing curvilinear top, dark projecting bands, short square columns, porch roof deck.
MATCH: Named candidate Dunlap (Charles H.) House score39.6 name-sim1.00 dist25.4 area215; margin over next 20.8.
Frame: u at 0deg, modelled bounds u -8.8..8.8, v -7.4..6.7 m about anchor
(footprint ring vertex-mean, never NRHP point); openings on modelled walls only,
panelized <=1.6m, proud trim backing + dark glass. No procedural generator;
explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83003466"; NAME="Dunlap, Charles H., House"; GERS="1eec30f1-d3a5-4da1-b3a8-5c5b3b69091a"
ANG=0; EAVE=6.8; TOTAL=10.6
U0=-8.8; U1=8.8; V0=-7.4; V1=6.7; CU=0.0; CV=-0.3
WALL=[0.88, 0.82, 0.7, 1]; ROOF=[0.58, 0.3, 0.2, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-112.07546165,33.45646631)
FOOTPRINTS=[
 {'gersId': '1eec30f1-d3a5-4da1-b3a8-5c5b3b69091a', 'version': 2, 'outline': [[-112.0754714, 33.4565229], [-112.075552, 33.456523], [-112.075552, 33.4564138], [-112.075552, 33.4564033], [-112.0754857, 33.4564033], [-112.0754857, 33.4564069], [-112.0753923, 33.4564068], [-112.0753711, 33.4564068], [-112.0753711, 33.4564644], [-112.075371, 33.4565223], [-112.075458, 33.4565224], [-112.075458, 33.4565048], [-112.0754714, 33.4565048], [-112.0754714, 33.4565229]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Frame
FR=Frame(0,0,ANG,panel=[True,1.6])
PTS=footprint_from_wkb("0103000000010000000e00000022b2fe85d4045cc003b0a6576fba40406f490ed8d5045cc0976f7d586fba40406f490ed8d5045cc0b73874c46bba40406f490ed8d5045cc0aba45f6c6bba40403434f9c1d4045cc0aba45f6c6bba40403434f9c1d4045cc09995928a6bba4040b2b7393ad3045cc005d6bb896bba404011644ee1d2045cc005d6bb896bba404011644ee1d2045cc0e6e4ea6c6dba40404704e3e0d2045cc086329e526fba40402e8eca4dd4045cc01af274536fba40402e8eca4dd4045cc0c73bd1bf6eba404022b2fe85d4045cc0c73bd1bf6eba404022b2fe85d4045cc003b0a6576fba4040",-112.07546165,33.45646631)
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
    s.walls(-8.0,4.6,-6.2,5.9,0,6.8)
    FR.hip(s.B,-8.0,4.6,-6.2,5.9,6.8,9.4,3.6,over=0.4)
    s.walls(4.6,8.0,-6.2,5.9,0,3.4)  # east porch arcade
    s.walls(-8.0,8.0,-6.6,-4.4,0,3.4)  # south porch arcade
    FR.slab(s.B,4.4,8.2,-6.4,6.1,3.4,3.65,mat='trim')
    FR.slab(s.B,-8.2,8.2,-6.8,-4.2,3.4,3.65,mat='trim')
    s.walls(-2.4,0.6,-1.6,1.4,9.0,9.7)  # cupola base seated in hip roof
    FR.hip(s.B,-2.4,0.6,-1.6,1.4,9.7,10.6,1.0,over=0.25)
 
    # Stage 2: openings/features
    E=((8.0,-6.2),(8.0,5.9)); Sp=((8.0,-6.6),(-8.0,-6.6))
    for t in (0.12,0.32,0.52,0.72,0.9):  # five front arcade bays
        s.win(E,t,1.45,0.85,3.05,'arch')
    for t in (0.12,0.3,0.48,0.66,0.84):
        s.win(Sp,t,1.45,0.85,3.05,'arch')
    Mu=((4.6,-4.4),(4.6,5.9)); N=((-8.0,5.9),(4.6,5.9)); W=((-8.0,5.9),(-8.0,-6.2))
    for t in (0.18,0.42,0.66,0.88):
        s.win(Mu,t,1.1,4.1,6.1); s.win(N,t,1.1,1.15,3.0); s.win(N,t,1.1,4.1,6.1)
        s.win(W,t,1.1,1.15,3.0); s.win(W,t,1.1,4.1,6.1)
    s.win(E,0.52,1.2,0.15,2.4,'door')
 
    # Stage 3: materials/refinement
    for v in (-4.6,-0.4,3.8):
        s.box(7.75,8.15,v-1.7,v+1.7,3.65,4.15,mat='wall')  # stepped parapet
    s.band(4.6,8.0,-6.6,5.9,3.42,3.68,mat='accent',off=0.08)  # dark bands
    s.band(-8.0,4.6,-6.2,5.9,6.45,6.8,mat='accent',off=0.07)
    s.chimney(-6.6,4.4,6.4,9.6,0.85,mat='wall')
    s.chimney(3.2,-4.8,6.4,9.6,0.85,mat='wall')  # two tall battered chimneys
    s.rail(((4.8,5.75),(7.85,5.75)),3.65,4.5,n=7)  # porch roof deck rail, seated
    s.steps(E,0.52,w=2.0,top=0.4,n=2)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8/total 10.6m two-story + hip/cupola; Overture h9.7 corroborates, cupola top = total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

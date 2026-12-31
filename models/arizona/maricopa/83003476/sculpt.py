#!/usr/bin/env python3
"""Humbert, William K., House (83003476), 2238 N. Alvarado Rd., Phoenix.
Evidence read/viewed: NPS Text Section 7 + Photos 1-3 viewed (main facade looking west, entry detail, rear west sun porch). Spanish Colonial Revival by Green: white-painted brick broad walls small rectangular windows, low-pitched hipped red clay mission tile roof, dark-stained shallow overhangs heavy rounded rafter ends, two-story irregular T-plan, paired four-light casements white, pair tall narrow arched second-floor windows above arched front door, wrought-iron grilles + balconet east bedroom front, arched doorway stone jamb blocks/voussoirs parabolic extrados, heavy stained 12-panel door, French doors elsewhere, enclosed second-floor rear sun porch.
MATCH: Score38.0 dist2.0 area231, margin only 3.3 over southern neighbour 199m2; front-east/T-plan convergence. identity_held (small margin).
Frame: u at 66deg, modelled bounds u -10.4..10.4, v -6.8..6.8 m about anchor
(footprint ring vertex-mean, never NRHP point); openings on modelled walls only,
panelized <=1.6m, proud trim backing + dark glass. No procedural generator;
explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83003476"; NAME="Humbert, William K., House"; GERS="c1796410-3715-4e13-b439-415f81bc96d0"
ANG=66; EAVE=6.4; TOTAL=8.6
U0=-10.4; U1=10.4; V0=-6.8; V1=6.8; CU=0.0; CV=0.0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.6, 0.3, 0.2, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-112.07133850,33.47275560)
FOOTPRINTS=[
 {'gersId': 'c1796410-3715-4e13-b439-415f81bc96d0', 'version': 2, 'outline': [[-112.0713429, 33.472843], [-112.0714369, 33.472663], [-112.0713319, 33.472625], [-112.0712379, 33.472804], [-112.0713429, 33.472843]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Frame
FR=Frame(0,0,ANG,panel=[True,1.6])
PTS=footprint_from_wkb("010300000001000000050000005193cfe190045cc03e92921e86bc4040914e136c92045cc0be839f3880bc4040576aacb390045cc0d122dbf97ebc404016af68298f045cc080b56ad784bc40405193cfe190045cc03e92921e86bc4040",-112.07133850,33.47275560)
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
    s.walls(-9.9,9.9,-3.4,3.4,0,6.4)
    FR.hip(s.B,-9.9,9.9,-3.4,3.4,6.4,8.6,3.0,over=0.3)
    s.walls(-2.9,2.9,3.4,6.3,0,5.6)  # T-plan rear stem / enclosed sun porch
    FR.hip(s.B,-2.9,2.9,3.4,6.3,5.6,7.4,1.8,over=0.25)
 
    # Stage 2: openings/features
    F=((-9.9,-3.4),(9.9,-3.4)); Bk=((9.9,3.4),(-9.9,3.4))
    L=((-9.9,3.4),(-9.9,-3.4)); R=((9.9,-3.4),(9.9,3.4))
    s.win(F,0.5,1.45,0.12,2.75,'arch')  # arched front door
    for t in (0.465,0.535):
        s.win(F,t,0.62,3.85,5.95,'arch')  # tall narrow arched pair above door
    # Stage 5 fix: broad white walls, SMALL paired four-light casements, sparse
    for t in (0.16,0.84):
        for dt in (-0.018,0.018):
            s.win(F,t+dt,0.42,1.25,2.45); s.win(F,t+dt,0.42,4.15,5.35)
    for t in (0.22,0.78):
        s.win(Bk,t,0.6,1.25,2.45); s.win(Bk,t,0.6,4.15,5.35)
    for seg in (L,R):
        s.win(seg,0.5,0.6,1.25,2.45); s.win(seg,0.5,0.6,4.15,5.35)
    Rp=((2.9,3.4),(2.9,6.3)); Lp=((-2.9,6.3),(-2.9,3.4)); Bp=((2.9,6.3),(-2.9,6.3))
    for seg in (Rp,Lp,Bp):
        for t in (0.3,0.7):
            s.win(seg,t,0.8,3.55,5.0)  # enclosed rear sun porch glazing
        s.win(seg,0.5,0.6,1.25,2.45)
 
    # Stage 3: materials/refinement
    s.band(-9.9,9.9,-3.4,3.4,6.12,6.42,mat='roof',off=0.1)  # dark-stained shallow overhang
    s.brackets(F,6.12,n=13)  # heavy rafter ends, front
    s.box(4.6,6.6,-3.75,-3.35,3.72,3.92,mat='trim')  # balconet deck seated on front wall
    s.rail(((4.65,-3.72),(6.55,-3.72)),3.92,4.72,n=7)
    s.chimney(-8.2,1.8,5.8,8.35,0.8,mat='wall')
    s.steps(F,0.5,w=2.0,top=0.35,n=2)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4/total 8.6m two-story + low-pitched hip tile roof.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

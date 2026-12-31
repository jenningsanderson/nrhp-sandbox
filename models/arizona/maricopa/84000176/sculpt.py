#!/usr/bin/env python3
"""White, E. M., Dairy Barn (84000176), 1810 E. Apache, Tempe.
Evidence read/viewed: Inventory form in Photos PDF Section 7 + inset photo viewed (Text not digitized). Square single-story concrete + river cobble dairy barn painted white, stepped parapet concrete copings + concrete pediment roof line, concrete columns regular intervals infilled river cobble courses, front signage + canopy main entry, two large glass-block windows either side entry, two rear additions stepped parapets plastered white.
MATCH: Score90 point-in-footprint area319 margin54.7; footprint main square + rear addition matches description.
Frame: u at 0deg, modelled bounds u -6.4..6.5, v -14.6..15.8 m about anchor
(footprint ring vertex-mean, never NRHP point); openings on modelled walls only,
panelized <=1.6m, proud trim backing + dark glass. No procedural generator;
explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84000176"; NAME="White, E. M., Dairy Barn"; GERS="a856219a-912f-48a7-8d0d-62e156012894"
ANG=0; EAVE=4.6; TOTAL=6.4
U0=-6.4; U1=6.5; V0=-14.6; V1=15.8; CU=0.05; CV=0.6
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.6, 0.55, 0.48, 1]; ACCENT=[0.2, 0.22, 0.24, 1]; TEXTURE="stone"  # river-cobble courses between concrete columns, painted white
ANCHOR=(-111.90816374,33.41505480)
FOOTPRINTS=[
 {'gersId': 'a856219a-912f-48a7-8d0d-62e156012894', 'version': 1, 'outline': [[-111.9081024, 33.4149263], [-111.9080979, 33.4151931], [-111.9081943, 33.4151942], [-111.9081958, 33.4151078], [-111.9082252, 33.4151081], [-111.9082282, 33.4149278], [-111.9081024, 33.4149263]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Frame
FR=Frame(0,0,ANG,panel=[True,1.6])
PTS=footprint_from_wkb("01030000000100000007000000d35a87591efa5bc00960144e1cb540403e84a7461efa5bc02f03290c25b54040793afcda1ffa5bc0943e631525b5404055d746e11ffa5bc042a89c4022b54040ccd9965c20fa5bc000e7204322b5404084132c6920fa5bc0c299a95a1cb54040d35a87591efa5bc00960144e1cb54040",-111.90816374,33.41505480)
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
    # Stage 5 fix: SQUARE main barn (11.3 x 11.3 m), rear additions separate
    s.walls(-5.6,5.7,-13.8,-2.5,0,4.6)
    s.walls(-2.6,5.7,-2.5,6.2,0,4.0)  # rear addition 1, stepped parapet
    s.walls(-2.6,5.7,6.2,14.9,0,3.5,mat='trim')  # rear addition 2, plastered, lower
    FR.slab(s.B,-4.4,4.5,-12.6,-3.7,4.6,4.88,mat='roof')
    FR.slab(s.B,-1.4,4.5,-1.3,5.0,4.0,4.26,mat='roof')
    FR.slab(s.B,-1.4,4.5,7.4,13.7,3.5,3.74,mat='roof')
    for (a,b) in [(-2.6,0.2),(0.2,3.0),(3.0,5.7)]:  # stepped parapets, additions
        s.box(a,b,5.95,6.45,4.0,4.55 if b<3 else 4.3,mat='wall')
        s.box(a,b,14.65,15.1,3.5,4.05 if b<3 else 3.85,mat='trim')
 
    # Stage 2: openings/features
    F=((5.7,-13.8),(-5.6,-13.8)); E=((5.7,-13.8),(5.7,14.9)); W=((-5.6,-2.5),(-5.6,-13.8))
    Bk=((5.7,14.9),(-2.6,14.9))
    s.win(F,0.5,1.6,0.12,3.1,'door')
    for t in (0.2,0.8):
        s.win(F,t,1.55,1.15,3.35)  # large glass-block windows flanking entry
        uu=5.7-11.3*t
        for du in (-0.38,0,0.38):  # glass-block grid
            s.box(uu+du-0.035,uu+du+0.035,-14.05,-13.92,1.15,3.35,mat='trim')
        for hh in (1.7,2.25,2.8):
            s.box(uu-0.75,uu+0.75,-14.05,-13.92,hh,hh+0.07,mat='trim')
    for t in (0.08,0.2,0.32):  # main square, east
        s.win(E,t,1.1,1.15,3.3)
    for t in (0.48,0.62,0.8,0.93):  # additions, east, lower sills
        s.win(E,t,1.0,1.1,3.0)
    for t in (0.25,0.55,0.85):
        s.win(W,t,1.1,1.15,3.3)
    for t in (0.3,0.7):
        s.win(Bk,t,1.0,1.1,2.9)
 
    # Stage 3: materials/refinement
    for (a,b) in [(-5.6,-2.8),(-2.8,0.0),(0.0,2.8),(2.8,5.7)]:  # stepped front parapet
        hh=5.35 if abs(a+b)<3 else 4.95
        s.box(a,b,-14.05,-13.55,4.6,hh,mat='wall')
    s.box(-1.5,1.6,-14.1,-13.5,5.35,6.4,mat='wall')  # concrete pediment, centre front
    for u in (-4.2,-1.4,1.4,4.2):  # exposed concrete columns, front
        s.box(u-0.22,u+0.22,-13.98,-13.58,0,4.6,mat='trim')
    for v in (-11.0,-8.2,-5.4):  # concrete columns at intervals, main sides
        s.box(5.52,5.92,v-0.22,v+0.22,0,4.6,mat='trim')
        s.box(-5.82,-5.42,v-0.22,v+0.22,0,4.6,mat='trim')
    s.box(-2.4,2.5,-14.12,-13.85,3.72,4.35,mat='trim')  # blank sign panel over canopy
    s.box(-1.7,1.8,-14.55,-13.8,3.35,3.62,mat='roof')  # entry canopy seated on front wall
    s.column(-1.45,-14.35,0,3.35,0.1); s.column(1.55,-14.35,0,3.35,0.1)
    s.band(-2.6,5.7,-2.5,6.2,3.72,4.02,mat='trim',off=0.08)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6/total 6.4m single-story barn + stepped parapet/pediment; Overture h9.3 not used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

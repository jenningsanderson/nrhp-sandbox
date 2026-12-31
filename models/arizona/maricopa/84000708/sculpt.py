#!/usr/bin/env python3
"""Gonzales-Martinez House (84000708), 320 W. 1st St., Tempe.
Evidence read/viewed: NPS inventory Section 7 + Photos 1 viewed; City of Tempe substitute update cited: single-story adobe 20x12ft two rooms central entry facing south double-pitched shingled roof, 10ft-deep rear frame/stucco sleeping-porch/kitchen extension gently pitched shingles, 12x10ft pitched addition west, plaster-covered adobe; modern 1985 additions removed 2023, stabilization 2026.
MATCH: REASSIGNED: nearest 612m2 h13.2 modern block rejected; chosen 87m2 h3.3 north of 1st St score11.7 dist28.3, documented ~9.8x6.7m historic dims shrunk within footprint (modern additions since removed). identity_held.
Frame: u at 27deg, modelled bounds u -6.3..6.3, v -4.2..4.2 m about anchor
(footprint ring vertex-mean, never NRHP point); openings on modelled walls only,
panelized <=1.6m, proud trim backing + dark glass. No procedural generator;
explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84000708"; NAME="Gonzales-Martinez House"; GERS="d82c70fb-742b-44a4-aaaf-6c392f88ef53"
ANG=27; EAVE=3.1; TOTAL=4.4
U0=-6.3; U1=6.3; V0=-4.2; V1=4.2; CU=0.0; CV=0.0
WALL=[0.88, 0.82, 0.7, 1]; ROOF=[0.45, 0.38, 0.32, 1]; ACCENT=[0.2, 0.18, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-111.94333962,33.42980114)
FOOTPRINTS=[
 {'gersId': 'd82c70fb-742b-44a4-aaaf-6c392f88ef53', 'version': 2, 'outline': [[-111.9433381, 33.4298537], [-111.9434033, 33.4298271], [-111.9433419, 33.4297223], [-111.9432767, 33.4297489], [-111.9433381, 33.4298537]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Frame
FR=Frame(0,0,ANG,panel=[True,1.6])
PTS=footprint_from_wkb("010300000001000000050000008824c4a65ffc5bc045c82f7205b74040101c3cb860fc5bc09eb70c9304b74040935cb4b65ffc5bc0536eec2301b740400b653ca55efc5bc0f97e0f0302b740408824c4a65ffc5bc045c82f7205b74040",-111.94333962,33.42980114)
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
    s.walls(-1.2,4.4,-3.3,0.4,0,3.1)  # original adobe, entry south (-v)
    FR.gable(s.B,-1.2,4.4,-3.3,0.4,3.1,4.4,axis='u',over=0.35)
    s.walls(-1.2,4.4,0.4,3.4,0,2.8)  # rear sleeping-porch/kitchen extension
    FR.shed(s.B,-1.2,4.4,0.4,3.4,3.35,2.85)
    s.walls(-4.4,-1.2,-3.0,0.1,0,2.9)  # west pitched addition
    FR.gable(s.B,-4.4,-1.2,-3.0,0.1,2.9,3.85,axis='u',over=0.3)  # west addition lower, separate
 
    # Stage 2: openings/features
    F=((-1.2,-3.3),(4.4,-3.3)); Bk=((4.4,3.4),(-1.2,3.4))
    L=((-4.4,0.1),(-4.4,-3.0)); R=((4.4,-3.3),(4.4,3.4))
    # Stage 5 fix: openings scaled to tiny 20x12 ft adobe
    s.win(F,0.5,0.85,0.12,2.05,'door')  # central south entry
    for t in (0.2,0.8):
        s.win(F,t,0.55,1.25,2.1)
    for t in (0.3,0.7):
        s.win(Bk,t,0.55,1.25,2.05)
    for seg in (L,R):
        s.win(seg,0.5,0.55,1.25,2.05)
 
    # Stage 3: materials/refinement
    s.band(-1.2,4.4,-3.3,0.4,2.82,3.12,mat='trim',off=0.07)
    for u in (-0.4,1.4,3.2,4.2):  # viga ends seated in south wall
        s.box(u-0.1,u+0.1,-3.62,-3.18,2.55,2.75,mat='roof')  # viga ends
    s.chimney(4.0,2.4,2.6,4.35,0.5,mat='wall')  # seated within total 4.4 (was 4.55)
    s.steps(F,0.5,w=1.3,top=0.25,n=2)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.1/total 4.4m single-story adobe + double-pitched shingle roof.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

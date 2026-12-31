#!/usr/bin/env python3
"""Elliott House (84000693), 1010 Maple Ave., Tempe.
Evidence read/viewed: Inventory form in Photos PDF Section 7 + inset photo (Text not digitized). One-story wood-frame clapboard bungalow, shingled medium-pitched central + porch roofs gables fronting, intersecting perpendicular medium-pitched roof, open bracketed gable eaves lattice vents peaks, short south extension medium roof bracketed gable, low rear addition low-pitched open eaves clapboard, front porch single central entry ten-light sidelights, porch roof two short tapering pillars on tall square concrete piers, two low piers two-step entry concrete porch, double-hung discrete, side entry stoop, clapboard garage rear (not modelled).
MATCH: Nearest <=25m assumptive score29.5 dist10.5 area213 bungalow convergence. identity_held; garage flagged unmodelled.
Frame: u at 0deg, modelled bounds u -5.9..8.6, v -9.8..6.6 m about anchor
(footprint ring vertex-mean, never NRHP point); openings on modelled walls only,
panelized <=1.6m, proud trim backing + dark glass. No procedural generator;
explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84000693"; NAME="Elliott House"; GERS="984a6c95-3082-49cd-a159-b79ede7d5edc"
ANG=0; EAVE=3.6; TOTAL=5.5
U0=-5.9; U1=8.6; V0=-9.8; V1=6.6; CU=1.35; CV=-1.6
WALL=[0.86, 0.82, 0.72, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.17, 0.19, 0.21, 1]; TEXTURE="clapboard"
ANCHOR=(-111.94098220,33.41835160)
FOOTPRINTS=[
 {'gersId': '984a6c95-3082-49cd-a159-b79ede7d5edc', 'version': 1, 'outline': [[-111.941041, 33.418408], [-111.941041, 33.418267], [-111.940894, 33.418267], [-111.940894, 33.418408], [-111.941041, 33.418408]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Frame
FR=Frame(0,0,ANG,panel=[True,1.6])
PTS=footprint_from_wkb("010300000001000000050000007dcc07043afc5bc04031b2648eb540407dcc07043afc5bc07effe6c589b540402bc0779b37fc5bc07effe6c589b540402bc0779b37fc5bc04031b2648eb540407dcc07043afc5bc04031b2648eb54040",-111.94098220,33.41835160)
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
    s.walls(-1.8,7.8,-6.2,5.8,0,3.6)
    # Stage 5 fix: medium-pitched roofs lowered; central gable over house only
    # (was stretched over porch, colliding with porch gable + perpendicular roof)
    FR.gable(s.B,-1.8,7.8,-2.6,3.4,3.6,5.5,axis='u',over=0.4)  # central gable fronting west
    FR.gable(s.B,-1.8,7.8,-6.2,5.8,3.6,5.15,axis='v',over=0.4)  # intersecting perpendicular
    s.walls(-1.8,5.8,-9.2,-6.2,0,3.2)  # short south extension
    FR.gable(s.B,-1.8,5.8,-9.2,-6.2,3.2,4.55,axis='v',over=0.35)
    s.walls(7.8,8.2,-4.0,4.0,0,2.7)  # low rear addition east (within bounds)
    FR.shed(s.B,7.6,8.45,-4.2,4.2,3.1,2.75)
    s.walls(-5.2,-1.8,-2.6,3.4,0,0.55)  # front porch deck block west
 
    # Stage 2: openings/features
    F=((-1.8,-6.2),(-1.8,5.8)); Bk=((7.8,5.8),(7.8,-6.2))
    N=((-1.8,5.8),(7.8,5.8)); S=((7.8,-6.2),(-1.8,-6.2))
    s.win(F,0.5,0.95,0.55,2.75,'door')  # central entry, clear under porch gable
    for dt in (-0.062,0.062):  # ten-light sidelights flanking entry
        s.win(F,0.5+dt,0.38,0.75,2.65)
    for vv in (-0.35,0.35):  # sidelight light divisions (trim bars on glass)
        for hh in (1.2,1.7,2.2):
            s.box(-2.02,-1.9,vv-0.17,vv+0.17,hh,hh+0.06,mat='trim')
    for t in (0.16,0.84):
        s.win(F,t,1.0,1.1,2.8)
    for t in (0.2,0.45,0.7,0.9):
        s.win(N,t,1.0,1.1,2.8); s.win(S,t,1.0,1.1,2.8)
    for t in (0.28,0.72):
        s.win(Bk,t,1.0,1.1,2.7)
    s.win(((-1.8,-2.6),(-1.8,3.4)),0.5,0.7,4.15,5.05)  # lattice vent, central gable peak
    for vv in (0.18,0.4,0.62):
        s.box(-2.02,-1.9,vv-0.05,vv+0.05,4.15,5.05,mat='trim')
 
    # Stage 3: materials/refinement
    for v in (-2.1,2.9):  # tall square piers + short tapering pillars, deck to porch roof
        s.box(-5.05,-4.35,v-0.35,v+0.35,0.55,1.75,mat='trim')
        s.column(-4.7,v,1.75,3.35,0.2)
    FR.gable(s.B,-5.5,-1.7,-2.9,3.7,3.35,4.35,axis='u',over=0.3)  # porch gable, below central
    s.brackets(((-5.2,-2.6),(-5.2,3.4)),3.35,n=5)  # bracketed open porch eave
    s.brackets(((-1.8,-2.6),(-1.8,3.4)),3.6,n=5)
    s.chimney(5.8,3.8,3.6,5.45,0.68,mat='wall')  # within total 5.5
    s.steps(((-5.2,-2.6),(-5.2,3.4)),0.5,w=1.9,top=0.55,n=2)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6/total 5.5m one-story bungalow + intersecting gables.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

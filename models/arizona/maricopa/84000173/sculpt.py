#!/usr/bin/env python3
"""Hayden, C. T., House (84000173), 3 W. 1st St., Tempe.
Evidence read/viewed: NPS inventory Section 7 + Photos 1 viewed (Monti's sign, adobe row). Single-story adobe L row house 80ft Mill Ave x 120ft First St, 13 rooms pre-1883 Mexican format, four 20ft-square rooms front Mill, zaguan main entry + flanking rooms west along First, courtyard enclosed west high wall, later second stories removed in 1924 restoration, restaurant use.
MATCH: REASSIGNED: named Hayden Flour Mill + silos rejected; chosen 984m2 h4.3 L-bounding footprint west/south score20.0 dist20.0, documented 24.4x36.6m L convergence, modelled L shrunk within merged footprint. identity_held.
Frame: u at 0deg, modelled bounds u -13.8..30.7, v -10.8..13.4 m about anchor
(footprint ring vertex-mean, never NRHP point); openings on modelled walls only,
panelized <=1.6m, proud trim backing + dark glass. No procedural generator;
explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84000173"; NAME="Hayden, C. T., House"; GERS="4949b2f9-d281-4fc8-9054-f69d32fd240c"
ANG=0; EAVE=4.2; TOTAL=5.4
U0=-13.8; U1=30.7; V0=-10.8; V1=13.4; CU=8.4; CV=1.3
WALL=[0.84, 0.76, 0.62, 1]; ROOF=[0.44, 0.37, 0.29, 1]; ACCENT=[0.2, 0.18, 0.16, 1]; TEXTURE="stucco"  # roof=dark earth flat roof/vigas
ANCHOR=(-111.94052319,33.42926169)
FOOTPRINTS=[
 {'gersId': '4949b2f9-d281-4fc8-9054-f69d32fd240c', 'version': 1, 'outline': [[-111.9406673, 33.4291687], [-111.9401978, 33.4291678], [-111.9401972, 33.4293789], [-111.9406327, 33.4293797], [-111.940633, 33.429284], [-111.940667, 33.429284], [-111.9406673, 33.4291687]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Frame
FR=Frame(0,0,ANG,panel=[True,1.6])
PTS=footprint_from_wkb("01030000000100000007000000aa7a9ee433fc5bc0c17bfdffeeb640405bb164332cfc5bc086bf70f8eeb640409c72e0302cfc5bc0d68b46e3f5b6404015037f5333fc5bc07c88fce9f5b640407522c15433fc5bc0195932c7f2b640404b5b5ce333fc5bc0195932c7f2b64040aa7a9ee433fc5bc0c17bfdffeeb64040",-111.94052319,33.42926169)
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
    s.walls(19.0,29.6,-9.8,12.4,0,4.2)  # east wing along Mill Ave
    s.walls(-9.6,29.6,4.6,12.4,0,4.2)  # north wing along First St
    # Stage 5 fix: flat adobe roofs in dark earth material behind parapets,
    # not pale slabs; parapet walls rise above roof plane
    FR.slab(s.B,19.7,28.9,-9.1,11.7,4.05,4.28,mat='roof')
    FR.slab(s.B,-8.9,28.9,5.3,11.7,4.05,4.28,mat='roof')
    s.band(19.0,29.6,-9.8,12.4,4.2,4.62,mat='wall',off=0.04)  # parapet, east wing
    s.band(-9.6,29.6,4.6,12.4,4.2,4.62,mat='wall',off=0.04)  # parapet, north wing
    s.walls(-9.6,-8.8,-9.8,4.6,0,3.2)  # courtyard west wall
    for i in range(6):  # curvilinear parapet on courtyard west wall (documented)
        v=-9.8+2.4*i; hh=3.45+0.5*math.sin(math.pi*(i+0.5)/3)**2
        s.box(-9.65,-8.75,v,v+2.4,3.2,hh,mat='wall')
    for i in range(4):  # curvilinear parapet, west end wall of north wing
        v=4.6+1.95*i; hh=4.85+0.45*math.sin(math.pi*(i+0.5)/2)**2
        s.box(-9.85,-9.35,v,v+1.95,4.62,hh,mat='wall')
 
    # Stage 2: openings/features
    E=((29.6,-9.8),(29.6,12.4)); N=((-9.6,12.4),(29.6,12.4))
    Cw=((19.0,4.6),(19.0,-9.8)); Cs=((-9.6,4.6),(19.0,4.6)); S=((29.6,-9.8),(19.0,-9.8))
    for t in (0.14,0.38,0.66,0.88):  # four 20-ft rooms fronting Mill Ave
        s.win(E,t,0.95,1.1,2.75)
    s.win(E,0.52,1.25,0.12,2.7,'door')
    for v in (-4.25,1.3,6.85):  # room-division pilasters, east facade
        s.box(29.55,29.78,v-0.18,v+0.18,0,4.2,mat='trim')
    for t in (0.09,0.24,0.4,0.78,0.92):  # one opening per room, First St (zaguan between)
        s.win(N,t,0.95,1.1,2.75)
    for u in (-3.1,3.4,9.9,22.9):  # room-division pilasters, north facade
        s.box(u-0.18,u+0.18,12.35,12.58,0,4.2,mat='trim')
    s.win(N,0.62,1.5,0.12,3.0,'arch')  # zaguan entry, First St
    for t in (0.18,0.42,0.66,0.88):
        s.win(Cw,t,1.0,1.05,2.8); s.win(Cs,t,1.0,1.05,2.8)
    for t in (0.3,0.7):
        s.win(S,t,1.0,1.05,2.8)
 
    # Stage 3: materials/refinement
    s.band(19.0,29.6,-9.8,12.4,4.55,4.72,mat='trim',off=0.09)  # parapet coping
    s.band(-9.6,29.6,4.6,12.4,4.55,4.72,mat='trim',off=0.09)
    for v in (-8.0,-4.0,0.0,4.0,8.0,11.0):  # cottonwood viga ends, east wall
        s.box(29.45,29.95,v-0.11,v+0.11,3.45,3.67,mat='roof')
    for u in (-6.0,0.0,6.0,12.0,18.0,24.0):
        s.box(u-0.11,u+0.11,12.25,12.75,3.45,3.67,mat='roof')
    s.box(29.6,29.85,-2.6,2.6,4.72,5.35,mat='trim')  # blank restaurant sign panel (no lettering)
    s.chimney(24.0,9.5,4.0,5.4,0.75,mat='wall')
    s.steps(E,0.5,w=2.2,top=0.4,n=2)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2/total 5.4m single-story adobe + parapet/vigas.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

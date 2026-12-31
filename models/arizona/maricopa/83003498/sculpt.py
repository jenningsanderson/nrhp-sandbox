#!/usr/bin/env python3
"""San Carlos Hotel (83003498), 202 N. Central Ave., Phoenix.
Evidence read/viewed: NPS Text Section 7 + Photos viewed. Seven-story Renaissance Revival Hotel San Carlos 1928, reinforced concrete scored as masonry, NW corner Central/Monroe, entries east Central + south Monroe recessed off-centre segmental arches, storefronts recessed entries display windows transoms cornice/canopy, entry bays pilasters/entablature 2nd-3rd, balconies above 4th on console brackets, terra-cotta floral panels below 2nd windows, pilasters three asymmetric bays to elaborate 7th, rectangular windows symmetric, terra-cotta insets between 7th windows, continuous cornice, bracketed crowning cornice dentils, original penthouse above 7th, basement/floor 98x138ft.
MATCH: Nearest <=25m assumptive score27.9 dist12.1 area712 L-footprint (south block + NE tower, NW notch); documented 42m depth exceeds this partial/overlapping footprint, modelled dims shrunk to footprint and flagged. identity_held, merged/partial footprint.
Frame: u at 0deg, modelled bounds u -16.0..16.0, v -12.1..19.3 m about anchor
(footprint ring vertex-mean, never NRHP point); openings on modelled walls only,
panelized <=1.6m, proud trim backing + dark glass. No procedural generator;
explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83003498"; NAME="San Carlos Hotel"; GERS="92aa73b6-0d1d-49bf-872e-9d9670c7b1de"
ANG=0; EAVE=23.5; TOTAL=27.5
U0=-16.0; U1=16.0; V0=-12.1; V1=19.3; CU=0.0; CV=3.6
WALL=[0.84, 0.78, 0.68, 1]; ROOF=[0.62, 0.56, 0.48, 1]; ACCENT=[0.14, 0.16, 0.18, 1]; TEXTURE="ashlar"
ANCHOR=(-112.07414036,33.45058003)
FOOTPRINTS=[
 {'gersId': '92aa73b6-0d1d-49bf-872e-9d9670c7b1de', 'version': 1, 'outline': [[-112.0743085, 33.4504742], [-112.073972, 33.4504765], [-112.0739721, 33.4504854], [-112.0739738, 33.4507509], [-112.0741406, 33.4507496], [-112.0741394, 33.4506146], [-112.074308, 33.4506148], [-112.0743085, 33.4504742]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Frame
FR=Frame(0,0,ANG,panel=[True,1.6])
PTS=footprint_from_wkb("0103000000010000000800000026547078c1045cc08c587a23a9b9404076340ef5bb045cc0eb8ec536a9b94040419479f5bb045cc0a9296e81a9b94040b2f09afcbb045cc040129b34b2b94040931337b8be045cc0b157b329b2b9404016962eb3be045cc0d10c3dbdadb9404032755776c1045cc0fa8beabeadb9404026547078c1045cc08c587a23a9b94040",-112.07414036,33.45058003)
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
    global CU,CV  # notch-window outward test (stage 5)
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6,shed_v_step=1.6); s.B.c=tuple(T(CU,CV)); _install(s)
    # Stage 1: footprint lock + massing
    s.walls(-15.2,15.2,-11.3,3.4,0,23.5)
    s.walls(-0.4,15.2,3.4,18.5,0,23.5)
    FR.slab(s.B,-13.4,13.4,-9.5,1.6,23.5,23.85,mat='trim')  # pale inset flat roof S
    FR.slab(s.B,1.4,13.4,5.2,16.7,23.5,23.85,mat='trim')
    s.walls(-6.0,4.0,-4.0,8.0,23.5,26.2)  # original penthouse, seated on roof
    FR.slab(s.B,-6.3,4.3,-4.3,8.3,26.2,26.55,mat='roof')
 
    # Stage 2: openings/features
    E=((15.2,-11.3),(15.2,18.5)); S=((15.2,-11.3),(-15.2,-11.3))
    N=((15.2,18.5),(-0.4,18.5)); W=((-15.2,3.4),(-15.2,-11.3)); Nw=((-15.2,3.4),(-0.4,3.4))
    for fl in range(6):
        h0=4.6+fl*3.05
        for t in (0.07,0.19,0.31,0.43,0.55,0.67,0.79,0.91):
            s.win(E,t,1.15,h0,h0+1.95)
        for t in (0.08,0.2,0.32,0.44,0.56,0.68,0.8,0.92):
            s.win(S,t,1.15,h0,h0+1.95)
        for t in (0.16,0.38,0.62,0.86):
            s.win(N,t,1.1,h0,h0+1.9); s.win(W,t,1.1,h0,h0+1.9)
    # Stage 5 fix: inner-notch elevations were blank - win() outward test uses
    # CU/CV, which flipped notch panels inside the wall. Point it at the notch
    # centre for these modelled notch walls, then restore.
    _cu,_cv=CU,CV; CU,CV=-7.8,11.0
    Nw2=((-15.2,3.4),(-0.4,3.4))       # north wall of south block, faces notch
    Wn=((-0.4,18.5),(-0.4,3.4))        # west wall of NE block, faces notch
    for fl in range(6):
        h0=4.6+fl*3.05
        for t in (0.14,0.34,0.54,0.74,0.9):
            s.win(Nw2,t,1.1,h0,h0+1.9)
        for t in (0.12,0.32,0.52,0.72,0.9):
            s.win(Wn,t,1.1,h0,h0+1.9)
    for t in (0.25,0.55,0.85):  # notch ground-floor openings
        s.win(Nw2,t,1.3,0.4,3.4); s.win(Wn,t,1.3,0.4,3.4)
    CU,CV=_cu,_cv
    for t in (0.1,0.26,0.42,0.68,0.84,0.95):  # storefront panels, panelized <=1.6m
        s.win(E,t,1.5,0.35,3.5); s.win(S,t,1.5,0.35,3.5)
    s.win(E,0.55,1.8,0.12,3.7,'arch'); s.win(S,0.55,1.8,0.12,3.7,'arch')
 
    # Stage 3: materials/refinement
    s.band(-15.2,15.2,-11.3,3.4,22.55,23.55,mat='trim',off=0.14)  # crowning cornice S block
    s.band(-0.4,15.2,3.4,18.5,22.55,23.55,mat='trim',off=0.14)  # crowning cornice NE block
    s.band(-15.2,15.2,-11.3,3.4,3.65,4.05,mat='trim',off=0.1)  # storefront cornice
    for (u,v) in [(15.45,4.8),(-1.2,-11.55)]:  # entry-bay balconies on brackets, seated
        if u>0: s.box(15.2,16.0,v-1.1,v+1.1,13.55,13.85,mat='trim')
        else: s.box(u-1.1,u+1.1,-12.1,-11.3,13.55,13.85,mat='trim')
    s.rail(((15.95,3.75),(15.95,5.85)),13.85,14.75,n=7)
    s.rail(((-2.25,-12.05),(-0.15,-12.05)),13.85,14.75,n=7)
    for t in (0.13,0.37,0.61,0.85):  # terra-cotta inset panels (trim, not glass), S+E
        uu=15.2-30.4*t; s.box(uu-0.45,uu+0.45,-11.42,-11.24,4.05,4.55,mat='trim')
        vv=-11.3+29.8*t; s.box(15.24,15.42,vv-0.45,vv+0.45,4.05,4.55,mat='trim')
    for t in (0.25,0.5,0.75):  # penthouse openings
        s.win(((-6.0,8.0),(4.0,8.0)),t,0.9,24.1,25.7)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 23.5/total 27.5m seven stories + crowning cornice/penthouse; Overture h28.4 corroborates.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

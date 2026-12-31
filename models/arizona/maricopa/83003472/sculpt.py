#!/usr/bin/env python3
"""Elizabeth Seargeant-Emery Oldaker House (83003472), 649 N. 3rd Ave., Phoenix.
Evidence read/viewed: Inventory form in Photos PDF Section 7 + inset photo toward SE (Text not digitized). Brick Craftsman bungalow, wood-shingle gabled main roof shingled gable street facade bellcast eaves, brackets notched fascia rafters, gable pair casement diamond panes + balconet, hipped bellcast roof intersects main left covering corner porch, paired slender wood columns on low solid railing, modillion blocks gable base, segmental-arch masonry openings radial voussoirs, street casements diamond panes, other double-hung diamond upper/single lower, projecting ground-to-gable panel + corner pilasters right of porch, brick sill band integrating three street windows.
MATCH: Nearest <=25m assumptive score30.1 dist9.9 area254 brick bungalow convergence. identity_held.
Frame: u at 0deg, modelled bounds u -8.4..11.5, v -8.9..7.0 m about anchor
(footprint ring vertex-mean, never NRHP point); openings on modelled walls only,
panelized <=1.6m, proud trim backing + dark glass. No procedural generator;
explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83003472"; NAME="Elizabeth Seargeant-Emery Oldaker House"; GERS="4b749eec-ebe1-4746-92b1-f1ab61bca306"
ANG=0; EAVE=3.9; TOTAL=7.0
U0=-8.4; U1=11.5; V0=-8.9; V1=7.0; CU=1.5; CV=-0.9
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.42, 0.34, 0.28, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-112.07741322,33.45647411)
FOOTPRINTS=[
 {'gersId': '4b749eec-ebe1-4746-92b1-f1ab61bca306', 'version': 2, 'outline': [[-112.0774988, 33.4563971], [-112.0773118, 33.4563979], [-112.0773123, 33.4564768], [-112.0772933, 33.4564769], [-112.0772936, 33.4565334], [-112.0773874, 33.456533], [-112.0773873, 33.4565211], [-112.0774885, 33.4565207], [-112.0774883, 33.4564935], [-112.0774994, 33.4564935], [-112.0774991, 33.4564483], [-112.0774988, 33.4563971]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Frame
FR=Frame(0,0,ANG,panel=[True,1.6])
PTS=footprint_from_wkb("0103000000010000000c000000acde86bdf5045cc09f3e5d386bba4040132631adf2045cc0463b133f6bba404007054aaff2045cc0fdb0efd46dba4040cbec985ff2045cc09270c6d56dba40402b0cdb60f2045cc00e44bbaf6fba4040d70748eaf3045cc0bb4560ac6fba40400ca8dce9f3045cc08c378d486fba40403b545392f5045cc0383932456fba4040a6947c91f5045cc015ab06616eba40406a1d0bc0f5045cc015ab06616eba40400bfec8bef5045cc04b68dce56cba4040acde86bdf5045cc09f3e5d386bba4040",-112.07741322,33.45647411)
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
    s.walls(-7.6,7.8,-8.1,4.9,0,3.9)
    FR.gable(s.B,-7.6,10.7,-3.2,6.2,3.9,7.0,axis='u',over=0.45)  # main gable to street (east)
    s.walls(7.8,10.7,-1.2,6.2,0,3.9)  # street block only; porch zone south is OPEN
    # Stage 5 fix: porch hip shrunk to porch footprint, tucked under/clear of main
    # gable slope (no collision, no pale junction patch), top well below ridge
    FR.hip(s.B,7.5,11.0,-8.45,-0.9,3.25,4.35,1.15,over=0.12)
    FR.shed(s.B,-7.6,7.8,-8.1,-3.2,3.35,3.95,over=0.25)  # roof over south rooms, meets gable eave
    s.walls(10.35,10.7,-8.1,-1.2,0,0.85)  # low solid porch railing, east
    s.walls(7.8,10.7,-8.1,-7.75,0,0.85)  # low solid porch railing, south
 
    # Stage 2: openings/features
    F=((10.7,-1.2),(10.7,6.2)); Fp=((10.7,-8.1),(10.7,-1.2))
    N=((-7.6,4.9),(7.8,4.9)); S=((7.8,-8.1),(-7.6,-8.1)); Bk=((-7.6,4.9),(-7.6,-8.1))
    for t in (0.22,0.5,0.78):
        s.win(F,t,1.1,1.0,2.85,'arch')
    s.win(F,0.5,1.15,4.55,6.15)  # gable casement pair (panelized)
    s.win(((7.8,-8.1),(7.8,-1.2)),0.5,1.1,0.15,2.4,'door')  # entry on inner porch wall
    s.win(((7.8,-8.1),(7.8,-1.2)),0.82,0.9,1.05,2.7,'arch')
    for vv in (0.42,2.5,4.58):  # diamond panes, street casements
        FR.tri(s.B,(10.94,vv,2.45),(10.94,vv+0.3,2.05),(10.94,vv,1.65),mat='trim')
        FR.tri(s.B,(10.94,vv,2.45),(10.94,vv,1.65),(10.94,vv-0.3,2.05),mat='trim')
    for t in (0.16,0.38,0.62,0.86):
        s.win(N,t,1.0,1.05,2.8,'arch'); s.win(S,t,1.0,1.05,2.8,'arch')
    for t in (0.28,0.72):
        s.win(Bk,t,1.0,1.05,2.8,'arch')
 
    # Stage 3: materials/refinement
    for v in (-7.7,-4.6,-1.6):  # paired slender porch columns, railing to hip roof
        s.column(10.45,v,0.85,3.28,0.09); s.column(10.45,v+0.28,0.85,3.28,0.09)
    for u in (8.2,9.4):  # paired columns, south porch edge
        s.column(u,-7.9,0.85,3.28,0.09); s.column(u+0.28,-7.9,0.85,3.28,0.09)
    s.box(10.55,10.85,0.6,4.4,0.85,1.08,mat='wall')  # brick sill band, street windows
    s.box(10.5,10.82,4.35,4.75,4.35,4.62,mat='trim')  # balconet sill seated on gable wall
    s.rail(((10.78,0.7),(10.78,4.3)),4.62,5.35,n=9)
    s.brackets(F,3.9,n=7)  # gable eave brackets
    s.chimney(-5.8,2.8,3.7,6.7,0.78,mat='wall')
    s.steps(Fp,0.5,w=1.9,top=0.4,n=2)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9/total 7.0m 1.5-story bungalow + steep shingled gable.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Goodwin Building (84000710), 512-518 S. Mill Ave., Tempe.
Evidence read/viewed: NPS inventory Section 7 + Photos 1 viewed (antique storefronts). One-story rectangular four-bay brick commercial cast-iron storefront supports, original 72x80ft two 25ft bays + 12ft bay to IOOF south, 12x40ft bay added north 1912, small brick warehouse NW 1919 + rear concrete-block/frame additions, south half original massing/detailing storefronts modified, north half stuccoed over.
MATCH: Score37.8 dist2.2 but 2289m2 merged whole-block footprint; modelled documented 25.6m frontage x 24.4m depth shrunk within merged footprint, identity_held, merged shrink flagged.
Frame: u at 0deg, modelled bounds u -14.9..23.1, v -52.2..42.2 m about anchor
(footprint ring vertex-mean, never NRHP point); openings on modelled walls only,
panelized <=1.6m, proud trim backing + dark glass. No procedural generator;
explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84000710"; NAME="Goodwin Building"; GERS="1aa98bd5-2085-4cd5-ae75-1c353a64e619"
ANG=0; EAVE=4.6; TOTAL=5.6
U0=-14.9; U1=23.1; V0=-52.2; V1=42.2; CU=4.0; CV=-8.0
WALL=[0.56, 0.33, 0.25, 1]; ROOF=[0.55, 0.48, 0.42, 1]; ACCENT=[0.14, 0.16, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-111.94041169,33.42494929)
FOOTPRINTS=[
 {'gersId': '1aa98bd5-2085-4cd5-ae75-1c353a64e619', 'version': 1, 'outline': [[-111.940423, 33.4253265], [-111.9404892, 33.4253245], [-111.9404843, 33.4250209], [-111.9403729, 33.4250222], [-111.9403724, 33.4249876], [-111.9405497, 33.4249855], [-111.9405486, 33.4249216], [-111.940421, 33.424923], [-111.9404192, 33.4248137], [-111.9403354, 33.4248147], [-111.9403347, 33.4247703], [-111.9405058, 33.4247684], [-111.9405039, 33.4246489], [-111.9405677, 33.4246482], [-111.9405651, 33.4244811], [-111.9401675, 33.4244855], [-111.9401775, 33.4251144], [-111.9402337, 33.4251129], [-111.9403731, 33.4251109], [-111.9403777, 33.4253278], [-111.940423, 33.4253265]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Frame
FR=Frame(0,0,ANG,panel=[True,1.6])
PTS=footprint_from_wkb("01030000000100000015000000ff59f3e32ffc5bc0a2cf471971b64040700f9df930fc5bc002d8800871b64040b1b90fe530fc5bc0e9ceb81567b64040dce2d0112ffc5bc07889a02067b64040e803b80f2ffc5bc04f9a61fe65b64040cf705ef731fc5bc019e3c3ec65b640401c53c1f231fc5bc097aebbd463b640402fde8fdb2ffc5bc0bb287ae063b64040f32103d42ffc5bc046329a4b60b64040599187742efc5bc016aefd5360b64040d0f297712efc5bc0f36789df5eb64040b12c3d3f31fc5bc0e72f99cf5eb64040ab10453731fc5bc025e428e55ab6404022cbdd4232fc5bc013a749df5ab640409310f63732fc5bc093228d6555b64040c6504eb42bfc5bc02810768a55b64040d8bb3fde2bfc5bc082870e266ab640403606f8c92cfc5bc0ca4d79196ab6404071a2a7122ffc5bc02956b2086ab64040d0d8f2252ffc5bc0318a2f2471b64040ff59f3e32ffc5bc0a2cf471971b64040",-111.94041169,33.42494929)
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
    s.walls(-8.0,16.4,-20.8,4.8,0,4.6)  # documented 24.4 x 25.6m, front east Mill Ave
    FR.slab(s.B,-6.2,14.6,-19.0,3.0,4.6,4.92,mat='roof')  # inset flat roof
    s.walls(-6.0,-1.0,4.8,10.8,0,3.9)  # NW brick warehouse, seated at rear
    FR.slab(s.B,-5.2,-1.8,5.6,10.0,3.9,4.16,mat='roof')
    # Stage 5 fix: stuccoed-over NORTH half (front + north side), brick south half
    s.box(16.4,16.47,-8.0,4.8,0,4.6,mat='trim')
    s.box(-8.0,16.4,4.8,4.87,0,4.6,mat='trim')
    for vv in (-17.1,-9.5,-1.9):  # four-bay divisions: 12ft + 25ft + 25ft + 12ft(north)
        s.box(16.38,16.68,vv-0.22,vv+0.22,0,4.75,mat='trim')
 
    # Stage 2: openings/features
    F=((16.4,-20.8),(16.4,4.8)); Bk=((-8.0,4.8),(-8.0,-20.8))
    N=((-8.0,4.8),(16.4,4.8)); S=((16.4,-20.8),(-8.0,-20.8))
    for (v0,v1) in [(-20.8,-17.1),(-17.1,-9.5),(-9.5,-1.9),(-1.9,4.8)]:  # storefront per bay
        n=max(2,round((v1-v0)/1.9))
        for i in range(n):
            vv=v0+(v1-v0)*(i+0.5)/n
            s.win(F,(vv+20.8)/25.6,1.45,0.4,3.55)
        s.win(F,((v0+v1)/2+20.8)/25.6,1.1,0.12,3.3,'door')
    # side/rear elevations: no invented regular windows (undocumented)
 
    # Stage 3: materials/refinement
    for v in (-20.4,-17.1,-13.3,-9.5,-5.7,-1.9,1.4,4.4):  # cast-iron piers at bay divisions
        s.column(16.58,v,0,4.35,0.13,mat='roof')
    s.box(16.35,16.72,-20.9,4.9,3.85,4.28,mat='trim')  # storefront cornice/sign band seated E
    s.band(-8.0,16.4,-20.8,4.8,4.28,4.62,mat='trim',off=0.1)  # parapet coping
    # invented chimney removed (undocumented)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6/total 5.6m one-story commercial + parapet; Overture h13.3 is merged block, not used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

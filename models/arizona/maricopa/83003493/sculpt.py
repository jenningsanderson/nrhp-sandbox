#!/usr/bin/env python3
"""Pierce, Harry E., House (83003493), 632 N. 3rd Ave., Phoenix.
Evidence read/viewed: NPS inventory Section 7 + Photos 1 viewed. Large two-story brick Colonial Revival/Queen Anne, rectangular box mass broken front by octagonal bay through porch roof to second floor, bell-cast hipped roof deep soffitted overhangs repeated wrap-around porch, Tuscan columns rusticated pedestals plain entablature, pressed concrete block foundation/pedestals, narrow double-hung segmental-arch windows, two major front triple windows, south wrap porch enclosed, two-story rear screen porch wood.
MATCH: Nearest <=25m assumptive score23.9 dist16.1 area256; northern of two similar houses, address order vs Oldaker 649 convergence. identity_held.
Frame: u at 0deg, modelled bounds u -8.2..13.4, v -8.0..6.8 m about anchor
(footprint ring vertex-mean, never NRHP point); openings on modelled walls only,
panelized <=1.6m, proud trim backing + dark glass. No procedural generator;
explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83003493"; NAME="Pierce, Harry E., House"; GERS="41c6a580-bc2c-4708-9bf4-ffbd4f1593bd"
ANG=0; EAVE=6.4; TOTAL=9.0
U0=-8.2; U1=13.4; V0=-8.0; V1=6.8; CU=2.6; CV=-0.6
WALL=[0.52, 0.3, 0.23, 1]; ROOF=[0.4, 0.34, 0.29, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-112.07805380,33.45626755)
FOOTPRINTS=[
 {'gersId': '41c6a580-bc2c-4708-9bf4-ffbd4f1593bd', 'version': 2, 'outline': [[-112.0781141, 33.4563187], [-112.0781366, 33.4563188], [-112.0781375, 33.4562095], [-112.0780625, 33.4562091], [-112.0780626, 33.4561988], [-112.0780178, 33.4561985], [-112.0780055, 33.4562114], [-112.0779144, 33.4562109], [-112.0779136, 33.4563166], [-112.0780533, 33.4563173], [-112.0780533, 33.4563248], [-112.0781141, 33.4563251], [-112.0781141, 33.4563187]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Frame
FR=Frame(0,0,ANG,panel=[True,1.6])
PTS=footprint_from_wkb("0103000000010000000d000000d03648d2ff045cc0d086b2a668ba4040b867a73000055cc0654689a768ba4040d6c56d3400055cc0f04fa91265ba4040d122dbf9fe045cc09d514e0f65ba40409b8246fafe045cc0bb3ce7b864ba404060e05e3efe045cc0fcfd62b664ba40401fdac70afe045cc0fc87992265ba4040ccf8ad8cfc045cc014ca671e65ba404079fa5289fc045cc09bcf149568ba404012b644d3fe045cc0ad0cf49a68ba404012b644d3fe045cc0472dded968ba4040d03648d2ff045cc0066c62dc68ba4040d03648d2ff045cc0d086b2a668ba4040",-112.07805380,33.45626755)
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
    s.walls(-7.4,4.2,-6.1,6.0,0,6.4)
    FR.hip(s.B,-7.4,4.2,-6.1,6.0,6.4,9.0,3.4,over=0.5)
    s.walls(4.2,12.6,-6.1,5.2,0,0.8)  # wrap porch solid base east
    # Stage 5 fix: south wrap porch ENCLOSED (full-height glazed walls), east open
    s.walls(-7.4,12.6,-7.4,-6.1,0,3.35,mat='trim')
    FR.hip(s.B,3.8,13.0,-7.7,5.6,3.35,4.6,2.6,over=0.35)  # porch roof, bay passes through
    # octagonal bay ATTACHED to front wall (u=4.2), through porch roof to 2nd floor,
    # flat cornice at eave - no capped-turret cone
    s.cyl(5.1,0.6,1.5,0,6.4,mat='wall',seg=8)
    s.cyl(5.1,0.6,1.62,6.05,6.4,mat='trim',seg=8)  # bay cornice ring at eave
    s.cyl(5.1,0.6,1.6,3.3,3.62,mat='trim',seg=8)  # band where bay passes porch roof
    # two-story rear (west) screen porch, wood - differentiated pale walls
    s.walls(-8.0,-7.4,-2.2,3.2,0,6.0,mat='trim')
    FR.shed(s.B,-8.05,-7.3,-2.4,3.4,6.25,5.95,over=0.02)
 
    # Stage 2: openings/features
    F=((4.2,-6.1),(4.2,6.0)); Bk=((-7.4,6.0),(-7.4,-6.1))
    N=((-7.4,6.0),(4.2,6.0)); S=((4.2,-6.1),(-7.4,-6.1))
    Bay=((6.6,-0.5),(6.6,1.7))
    s.win(Bay,0.5,1.15,1.0,2.9,'arch'); s.win(Bay,0.5,1.15,3.9,5.9,'arch')
    s.win(F,0.86,1.15,0.15,2.45,'door')
    for tc in (0.22,0.68):  # two major front TRIPLE windows, each floor
        for dt in (-0.055,0,0.055):
            s.win(F,tc+dt,0.5,1.05,2.95,'arch'); s.win(F,tc+dt,0.5,3.95,5.95,'arch')
    for t in (0.12,0.3,0.5,0.7,0.88):  # enclosed south porch glazing
        s.win(((12.6,-7.4),(-7.4,-7.4)),t,1.2,1.0,2.9)
    for t in (0.25,0.55,0.85):  # rear screen porch panels, both floors
        s.win(((-8.0,3.2),(-8.0,-2.2)),t,1.1,0.9,2.8); s.win(((-8.0,3.2),(-8.0,-2.2)),t,1.1,3.8,5.7)
    for t in (0.18,0.42,0.66,0.88):
        s.win(N,t,1.0,1.05,2.95,'arch'); s.win(N,t,1.0,3.95,5.95,'arch')
        s.win(S,t,1.0,1.05,2.95,'arch'); s.win(S,t,1.0,3.95,5.95,'arch')
    for t in (0.28,0.72):
        s.win(Bk,t,1.0,1.05,2.95,'arch'); s.win(Bk,t,1.0,3.95,5.95,'arch')
 
    # Stage 3: materials/refinement
    for v in (-5.7,-2.6,3.4,4.9):  # Tuscan porch columns on pedestals, base to entablature
        s.box(12.15,12.65,v-0.25,v+0.25,0.8,1.25,mat='trim')
        s.column(12.4,v,1.25,3.3,0.15)
    # south porch enclosed: no open columns there
    s.box(12.05,12.75,-6.3,5.4,3.12,3.4,mat='trim')  # porch entablature east
    s.box(-7.6,12.75,-7.55,-6.9,3.12,3.4,mat='trim')
    s.band(-7.4,4.2,-6.1,6.0,6.05,6.42,mat='trim',off=0.1)  # deep soffit band
    s.chimney(-5.6,4.2,5.8,8.7,0.82,mat='wall')
    s.steps(((12.6,-6.1),(12.6,5.2)),0.72,w=2.0,top=0.3,n=2)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4/total 9.0m two-story + bell-cast hip roof.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

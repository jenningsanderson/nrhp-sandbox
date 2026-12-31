#!/usr/bin/env python3
"""U.S. Post Office (83002993), 522 N. Central Ave., Phoenix.
Evidence read/viewed: NPS Text Section 7 + Photos viewed. Two-story Mediterranean Federal Building/Post Office: main block 193x105ft, rear wing 126x60ft, brick, flat roof with sloping red mission-tile outer edge + dentiled cornice, formal north facade, public entries east/west with columned pediments, large ornamental end windows north, two rows windows, flagpole NE.
MATCH: Score115 point-in-footprint, name-sim 1.00, margin 98.7; footprint T-plan matches documented main+rear wing dims.
Frame: u at 0deg, modelled bounds u -33.8..27.0, v -23.0..28.7 m about anchor
(footprint ring vertex-mean, never NRHP point); openings on modelled walls only,
panelized <=1.6m, proud trim backing + dark glass. No procedural generator;
explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83002993"; NAME="U.S. Post Office"; GERS="353e204f-5cc3-43ee-a6db-3c3642401c38"
ANG=0; EAVE=9.6; TOTAL=12.4
U0=-33.8; U1=27.0; V0=-23.0; V1=28.7; CU=-3.4; CV=2.8
WALL=[0.78, 0.68, 0.55, 1]; ROOF=[0.55, 0.3, 0.22, 1]; ACCENT=[0.15, 0.17, 0.19, 1]; TEXTURE="brick"
ANCHOR=(-112.07445347,33.45423405)
FOOTPRINTS=[
 {'gersId': '353e204f-5cc3-43ee-a6db-3c3642401c38', 'version': 1, 'outline': [[-112.0742832, 33.4540299], [-112.0742822, 33.4541892], [-112.074252, 33.454189], [-112.0741688, 33.4541887], [-112.0741676, 33.4543925], [-112.074167, 33.4544876], [-112.0748116, 33.4544903], [-112.0748122, 33.4543941], [-112.0748134, 33.4541931], [-112.0746998, 33.4541926], [-112.0747007, 33.4540317], [-112.0742832, 33.4540299]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Frame
FR=Frame(0,0,ANG,panel=[True,1.6])
PTS=footprint_from_wkb("0103000000010000000c0000001aa9520ec1045cc0fdf3d9a61dba404032eb200ac1045cc0241928df22ba404068ea758bc0045cc0fa997add22ba40408c987e2ebf045cc03c5bf6da22ba40400f1b7629bf045cc01a868f8829ba404051dcf126bf045cc0013851a62cba404022d797b6c9045cc0b46cf7bc2cba4040e0151cb9c9045cc0687ffb9529ba40405d9324bec9045cc0d048dfff22ba40402381abe1c7045cc0e88aadfb22ba404040df71e5c7045cc0746cf3b51dba40401aa9520ec1045cc0fdf3d9a61dba4040",-112.07445347,33.45423405)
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
    s.walls(-32.8,26.0,-4.8,27.6,0,9.6)
    s.walls(-22.4,15.4,-21.8,-4.8,0,8.8)
    FR.slab(s.B,-30.8,24.0,-2.8,25.6,9.6,9.95,mat='trim')  # pale inset flat roof
    FR.slab(s.B,-20.4,13.4,-19.8,-6.8,8.8,9.1,mat='trim')
    for (a,b,c,d) in [(-32.8,26.0,26.9,27.6),(-32.8,26.0,-5.7,-4.8)]:  # sloping tile roof edge N/S
        FR.shed(s.B,a,b,c,d,9.6,11.4)
    FR.shed(s.B,-33.7,-32.8,-4.8,27.6,9.6,11.4)
    FR.shed(s.B,26.0,26.9,-4.8,27.6,9.6,11.4)
 
    # Stage 2: openings/features
    N=((-32.8,27.6),(26.0,27.6)); S=((26.0,-4.8),(-32.8,-4.8))
    E=((26.0,-4.8),(26.0,27.6)); W=((-32.8,27.6),(-32.8,-4.8))
    for t in (0.06,0.16,0.27,0.38,0.5,0.62,0.73,0.84,0.94):
        s.win(N,t,1.35,1.1,4.3,'arch'); s.win(N,t,1.15,5.6,8.4)
    for seg in (E,W):
        for t in (0.14,0.3,0.7,0.86):
            s.win(seg,t,1.25,1.1,4.1,'arch'); s.win(seg,t,1.1,5.6,8.4)
        s.win(seg,0.5,2.2,0.15,3.6,'door')
    RW=((15.4,-21.8),(15.4,-4.8)); RS=((15.4,-21.8),(-22.4,-21.8)); RW2=((-22.4,-4.8),(-22.4,-21.8))
    for t in (0.18,0.42,0.66,0.88):
        s.win(RW,t,1.15,1.1,3.9,'arch'); s.win(RW,t,1.05,5.2,7.8)
        s.win(RW2,t,1.15,1.1,3.9,'arch'); s.win(RW2,t,1.05,5.2,7.8)
    for t in (0.12,0.3,0.5,0.7,0.88):
        s.win(RS,t,1.25,1.1,3.9,'arch'); s.win(RS,t,1.1,5.2,7.8)
    s.win(RS,0.5,2.4,0.15,3.4,'door')
 
    # Stage 3: materials/refinement
    s.band(-32.8,26.0,-4.8,27.6,8.95,9.6,mat='trim',off=0.1)  # dentiled cornice band
    s.band(-22.4,15.4,-21.8,-4.8,8.25,8.8,mat='trim',off=0.09)
    s.band(-32.8,26.0,-4.8,27.6,4.75,5.05,mat='trim',off=0.07)
    for u in (26.35,-33.15):  # entry pediment slabs seated on E/W walls
        s.box(u-0.35,u+0.35,9.6,13.2,4.35,4.75,mat='trim')
        s.column(u,9.9,0,4.35,0.22); s.column(u,12.9,0,4.35,0.22)
    s.column(24.5,26.2,0,12.4,0.07,mat='accent')  # NE flagpole
    s.steps(E,0.5,w=3.2,top=0.6,n=3); s.steps(W,0.5,w=3.2,top=0.6,n=3)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.6/total 12.4m: two tall federal floors + tile roof edge; Overture h16 not used (includes taller elements).",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Anderson, Helen, House (83003449), 149 W. McDowell Rd., Phoenix.
Evidence read/viewed: NPS inventory Section 7 (Photos PDF not digitized). English Cottage Revival, stucco, picturesque combination gablets/gables/dormers/large roof planes, rolled eaves, wood shingles simulating thatch (green woven), casement windows small lights singly/paired, brick entrance steps/details, tall chimney battered top, infilled porch, metal awnings (later).
MATCH: REASSIGNED: nearest Western States Ticket (143 W McDowell) and Locksmith (137 W) rejected; chosen Sauvage-named footprint at 149 W McDowell, in the Helen Anderson House (cited substitute), score21.7 dist18.3. identity_held, duplicate point with LDS ref flagged.
Frame: u at 0deg, modelled bounds u -7.5..8.6, v -10.8..8.4 m about anchor
(footprint ring vertex-mean, never NRHP point); openings on modelled walls only,
panelized <=1.6m, proud trim backing + dark glass. No procedural generator;
explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83003449"; NAME="Anderson, Helen, House"; GERS="01c1d4a1-6d33-46dd-be93-4e411c134b28"
ANG=0; EAVE=4.4; TOTAL=7.2
U0=-7.5; U1=8.6; V0=-10.8; V1=8.4; CU=0.4; CV=-1.2
WALL=[0.86, 0.8, 0.68, 1]; ROOF=[0.38, 0.42, 0.3, 1]; ACCENT=[0.2, 0.22, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-112.07801615,33.46553261)
FOOTPRINTS=[
 {'gersId': '01c1d4a1-6d33-46dd-be93-4e411c134b28', 'version': 2, 'outline': [[-112.0780422, 33.4654388], [-112.077928, 33.4654387], [-112.0779279, 33.4655793], [-112.0779414, 33.4655793], [-112.0779413, 33.4656045], [-112.0780346, 33.4656046], [-112.0780347, 33.4655805], [-112.0780447, 33.4655805], [-112.0780447, 33.4655475], [-112.078093, 33.4655476], [-112.0780931, 33.4654919], [-112.0780421, 33.4654919], [-112.0780422, 33.4654388]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Frame
FR=Frame(0,0,ANG,panel=[True,1.6])
PTS=footprint_from_wkb("0103000000010000000d0000004e2db6a4fe045cc00e25a47f93bb404055dcb8c5fc045cc07965cd7e93bb40408b7c4dc5fc045cc0e8983d1a98bb40404900edfdfc045cc0e8983d1a98bb40407fa081fdfc045cc06a2fa2ed98bb404036bdd584fe045cc0ffee78ee98bb4040011d4185fe045cc0e2934e2498bb4040138832affe045cc0e2934e2498bb4040138832affe045cc0069e7b0f97bb4040fa42c879ff045cc09b5d521097bb4040c5a2337aff045cc0c686133d95bb404084cd4aa4fe045cc0c686133d95bb40404e2db6a4fe045cc00e25a47f93bb4040",-112.07801615,33.46553261)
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
    s.walls(-2.2,7.8,-10.0,5.0,0,4.4)
    FR.gable(s.B,-2.2,7.8,-10.0,5.0,4.4,7.2,axis='v',over=0.4)
    s.walls(-1.5,6.7,5.0,7.7,0,3.6)
    FR.gable(s.B,-1.5,6.7,5.0,7.7,3.6,5.6,axis='u',over=0.35)
    s.walls(-6.8,-2.2,-4.2,1.5,0,3.8)
    FR.gable(s.B,-6.8,-2.2,-4.2,1.5,3.8,6.0,axis='u',over=0.35)
    # Stage 5 fix: picturesque cross-gabled bay breaks the generic main block
    s.walls(7.8,8.35,-2.0,1.0,0,3.9)
    FR.gable(s.B,7.8,8.35,-2.0,1.0,3.9,5.5,axis='u',over=0.2)
 
    # Stage 2: openings/features
    N=((-1.5,7.7),(6.7,7.7)); E=((7.8,-10.0),(7.8,5.0)); S=((7.8,-10.0),(-2.2,-10.0))
    Ww=((-6.8,1.5),(-6.8,-4.2)); Ns=((-6.8,1.5),(-2.2,1.5)); Ss=((-2.2,-4.2),(-6.8,-4.2))
    s.win(N,0.32,1.0,0.15,2.3,'door')
    for t in (0.6,0.66,0.84,0.9):  # small-light casements, paired
        s.win(N,t,0.42,1.15,2.35)
    for t in (0.13,0.32,0.72,0.9):  # small singles; cross-gable bay fills centre-east
        s.win(E,t,0.55,1.15,2.4); s.win(E,t,0.5,3.35,4.2)
    for t in (0.44,0.56):
        s.win(((8.35,-2.0),(8.35,1.0)),t,0.45,1.15,2.4)
    for t in (0.25,0.55,0.82):
        s.win(S,t,0.55,1.15,2.4); s.win(Ww,t,0.55,1.15,2.35)
        s.win(Ns,t,0.5,1.15,2.3); s.win(Ss,t,0.5,1.15,2.3)
 
    # Stage 3: materials/refinement
    s.dormer(1.2,6.9,'N',3.0,w=0.95,h=1.15,depth=1.4)
    s.dormer(7.0,-6.5,'E',3.4,w=0.9,h=1.1,depth=1.4)
    s.dormer(-6.0,-1.3,'W',2.9,w=0.9,h=1.1,depth=1.3)
    s.dormer(7.0,3.4,'E',3.4,w=0.75,h=0.95,depth=1.2)  # small gablet, east slope
    s.dormer(-2.6,-9.6,'S',3.2,w=0.75,h=0.95,depth=1.2)  # small gablet, south slope
    s.box(6.05,7.15,3.05,4.15,3.6,5.4,mat='wall')  # battered chimney base
    s.chimney(6.6,3.6,5.2,7.15,0.72,mat='wall')  # tall chimney within total
    s.band(-2.2,7.8,-10.0,5.0,4.18,4.44,mat='roof',off=0.12)  # rolled eave, main
    s.band(-1.5,6.7,5.0,7.7,3.42,3.64,mat='roof',off=0.1)  # rolled eave, north wing
    s.band(-6.8,-2.2,-4.2,1.5,3.62,3.84,mat='roof',off=0.1)  # rolled eave, west wing
    for uu in (3.4,5.6):  # later metal awnings over north casements (documented)
        FR.shed(s.B,uu-0.65,uu+0.65,7.7,8.25,2.62,2.42,over=0.03)
    s.box(-0.4,1.6,7.7,8.3,0,0.28,mat='trim')  # brick entrance-step cheek/base
    s.steps(N,0.32,w=1.9,top=0.45,n=3)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4/total 7.2m from picturesque steep cottage roof + tall chimney; chimney top = total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

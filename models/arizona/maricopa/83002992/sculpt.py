#!/usr/bin/env python3
"""Gibbes, Carter W., House (83002992), 2233 N. Alvarado, Phoenix.
Evidence read/viewed: NPS Text Section 7 + Photos 1-5 viewed. L-plan Period Revival: main west-facing block two stories, tufa stone first story, half-timber/plaster second, north wing 1.5 stories half-timber/red brick, English clay tile roofs, two-story leaded diamond bay on west facade, gabled portcullis passage in north wing, rear courtyard.
MATCH: REASSIGNED: nearest 68m2 west ancillary rejected; chosen 262m2 L-shaped footprint 8.9m score31.1 fits L-plan/main+north wing convergence. identity_held.
Frame: u at 0deg, modelled bounds u -8.4..9.6, v -10.8..12.8 m about anchor
(footprint ring vertex-mean, never NRHP point); openings on modelled walls only,
panelized <=1.6m, proud trim backing + dark glass. No procedural generator;
explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83002992"; NAME="Gibbes, Carter W., House"; GERS="2f38eb48-fad0-4b8d-ba35-4ba3646ebf40"
ANG=0; EAVE=6.2; TOTAL=9.0
U0=-8.4; U1=9.6; V0=-10.8; V1=12.8; CU=0.6; CV=1.0
WALL=[0.72, 0.61, 0.47, 1]; ROOF=[0.52, 0.29, 0.19, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="stone"  # wall=tufa stone; trim=plaster; roof-mat=clay tile/red brick/timber
ANCHOR=(-112.07040379,33.47222533)
FOOTPRINTS=[
 {'gersId': '2f38eb48-fad0-4b8d-ba35-4ba3646ebf40', 'version': 2, 'outline': [[-112.0704009, 33.472249], [-112.0704899, 33.472249], [-112.0704909, 33.472131], [-112.0704209, 33.47213], [-112.0704209, 33.472173], [-112.0703059, 33.472172], [-112.0703039, 33.472337], [-112.0703999, 33.472338], [-112.0704009, 33.472249]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Frame
FR=Frame(0,0,ANG,panel=[True,1.6])
PTS=footprint_from_wkb("01030000000100000009000000f9c6c67281045cc0cb48bda772bc4040b1cc11e882045cc0cb48bda772bc4040998a43ec82045cc0c136e2c96ebc40401d9da9c681045cc0f1ba7ec16ebc40401d9da9c681045cc0f086342a70bc4040d04d51e47f045cc0200bd12170bc404000d2eddb7f045cc06bd8ef8975bc40401109956e81045cc03b54539275bc4040f9c6c67281045cc0cb48bda772bc4040",-112.07040379,33.47222533)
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
    # Stage 5 fix: material zoning (tufa/plaster/red-brick) + wider leaded bay
    s.walls(-7.8,0.2,-10.2,2.4,0,3.15)  # tufa stone first story
    s.walls(-7.8,0.2,-10.2,2.4,3.15,6.2,mat='trim')  # half-timber/plaster second
    FR.hip(s.B,-7.8,0.2,-10.2,2.4,6.2,9.0,3.2,over=0.35)
    s.walls(-0.2,9.0,-5.6,12.2,0,4.6,mat='roof')  # north wing half-timber/red brick
    FR.gable(s.B,-0.2,9.0,-5.6,12.2,4.6,7.0,axis='v',over=0.35,gmat='roof')
    s.walls(-8.35,-7.8,-3.2,0.4,0,3.15)  # two-story west bay, tufa below
    s.walls(-8.35,-7.8,-3.2,0.4,3.15,6.0,mat='trim')  # plaster above
    FR.hip(s.B,-8.35,-7.8,-3.2,0.4,6.0,6.7,0.4,over=0.05)
 
    # Stage 2: openings/features
    F=((-7.8,-10.2),(-7.8,2.4)); Bk=((0.2,2.4),(0.2,-10.2))
    Nf=((-7.8,2.4),(0.2,2.4)); Sf=((0.2,-10.2),(-7.8,-10.2))
    Bay=((-8.35,-3.2),(-8.35,0.4))
    for t in (0.12,0.3,0.9):  # bay occupies centre-west; no window hidden behind it
        s.win(F,t,0.9,0.95,2.55); s.win(F,t,0.9,3.7,5.5)
    s.win(Bay,0.5,2.7,0.65,2.75); s.win(Bay,0.5,2.7,3.45,5.75)  # wide leaded bay lights
    for vv in (-2.3,-1.4,-0.5):  # leaded-diamond glazing, flat trim diamonds on glass
        for hh in (1.7,4.6):
            FR.tri(s.B,(-8.58,vv,hh+0.42),(-8.58,vv+0.3,hh),(-8.58,vv,hh-0.42),mat='trim')
            FR.tri(s.B,(-8.58,vv,hh+0.42),(-8.58,vv,hh-0.42),(-8.58,vv-0.3,hh),mat='trim')
    s.win(F,0.53,1.15,0.15,2.35,'door')
    for t in (0.22,0.5,0.78):
        s.win(Nf,t,0.9,1.0,2.5); s.win(Nf,t,0.9,3.8,5.4)
        s.win(Sf,t,0.9,1.0,2.5); s.win(Sf,t,0.9,3.8,5.4)
        s.win(Bk,t,0.9,1.0,2.5); s.win(Bk,t,0.9,3.8,5.4)
    E1=((9.0,-5.6),(9.0,12.2)); N1=((9.0,12.2),(-0.2,12.2)); S1=((-0.2,-5.6),(9.0,-5.6))
    for t in (0.12,0.3,0.48,0.66,0.84):
        s.win(E1,t,0.9,1.0,2.6); s.win(E1,t,0.85,3.2,4.35)
    for t in (0.25,0.55,0.85):
        s.win(N1,t,0.9,1.0,2.6); s.win(S1,t,0.9,1.0,2.6)
    s.win(N1,0.5,1.6,0.1,3.1,'arch')  # portcullis passage, north wing
 
    # Stage 3: materials/refinement
    s.band(-7.8,0.2,-10.2,2.4,3.08,3.32,mat='roof',off=0.07)  # timber sill rail (accent=glass only)
    for v in (-9.2,-6.4,-4.6,0.9,1.9):  # timber studs on plaster, west upper
        s.box(-7.95,-7.72,v-0.09,v+0.09,3.32,6.15,mat='roof')
    for u in (-6.4,-3.8,-1.2):  # timber studs, south upper
        s.box(u-0.09,u+0.09,-10.35,-10.12,3.32,6.15,mat='roof')
    for v in (-4.4,-1.6,1.2,4.0,6.8,9.6):  # half-timber framing on red-brick wing, east
        s.box(8.92,9.1,v-0.1,v+0.1,0.1,4.55,mat='trim')
    s.box(8.92,9.1,-5.6,12.2,2.25,2.45,mat='trim')  # wing timber rail
    s.chimney(-6.9,1.4,5.2,8.7,0.85,mat='wall')
    s.chimney(7.8,10.6,4.4,7.6,0.75,mat='wall')
    s.steps(F,0.53,w=1.8,top=0.3,n=2)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2/total 9.0m from two-story main block + steep tile roof in photos; Overture h4.7 not used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

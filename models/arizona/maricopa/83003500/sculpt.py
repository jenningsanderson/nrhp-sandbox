#!/usr/bin/env python3
"""Pieri-Elliot House (83003500), 767 E. Moreland St., Phoenix.
Evidence read/viewed: NPS Text Section 7 + Photos viewed. Two-story stucco concrete-block Prairie cubical house facing north SW corner Moreland/9th, projecting horizontal cornice moulded fascia plaster soffit spherical corner brackets, north porch offset west central round-arch opening, four jardiniere urns on square piers framing entry, porch ten-over-one + narrow four-over-one + wood glass door, three symmetric multiple-light double-hung second north centre wrought-iron balcony scrolled brackets, east bay ten-light cornice, east pairs double-hung/casements, rear south second balcony low wall jardinieres over service porch, chimney casements each level, river-cobble garage/wall rear (not modelled, flagged).
MATCH: Nearest <=25m assumptive score26.1 dist13.9 area175; SW-corner convergence, eastern candidate across 9th St rejected. identity_held; garage second contributing building not modelled.
Frame: u at 0deg, modelled bounds u -6.1..6.7, v -7.9..8.4 m about anchor
(footprint ring vertex-mean, never NRHP point); openings on modelled walls only,
panelized <=1.6m, proud trim backing + dark glass. No procedural generator;
explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83003500"; NAME="Pieri-Elliot House"; GERS="16d4594f-255b-45b3-93ab-83ed2b40d752"
ANG=0; EAVE=6.6; TOTAL=7.6
U0=-6.1; U1=6.7; V0=-7.9; V1=8.4; CU=0.3; CV=0.25
WALL=[0.9, 0.86, 0.78, 1]; ROOF=[0.55, 0.48, 0.4, 1]; ACCENT=[0.17, 0.19, 0.21, 1]; TEXTURE="stucco"
ANCHOR=(-112.06225057,33.46101763)
FOOTPRINTS=[
 {'gersId': '16d4594f-255b-45b3-93ab-83ed2b40d752', 'version': 2, 'outline': [[-112.062312, 33.4610904], [-112.062312, 33.4609496], [-112.062226, 33.4609496], [-112.062226, 33.4609765], [-112.062183, 33.4609765], [-112.062183, 33.4610904], [-112.062312, 33.4610904]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Frame
FR=Frame(0,0,ANG,panel=[True,1.6])
PTS=footprint_from_wkb("010300000001000000070000007f8978ebfc035cc0f23f9e0205bb40407f8978ebfc035cc0598d806500bb40407fbdc282fb035cc0598d806500bb40407fbdc282fb035cc0bedc274701bb404080d767cefa035cc0bedc274701bb404080d767cefa035cc0f23f9e0205bb40407f8978ebfc035cc0f23f9e0205bb4040",-112.06225057,33.46101763)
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
    # Stage 5 fix: porch recessed into cube (offset west), upper floor over it,
    # round-arch front wall + corner post - not a thin applied wall
    s.walls(-0.6,5.9,-7.1,7.6,0,6.6)  # east/main cube
    s.walls(-5.3,-0.6,-7.1,6.3,0,6.6)  # west cube, ground north wall recessed
    s.walls(-5.3,-0.6,6.3,7.6,3.3,6.6)  # second floor over porch
    FR.slab(s.B,-4.6,5.2,-6.4,6.9,6.6,6.95,mat='roof')  # inset flat roof
    s.walls(-5.3,-0.6,7.35,7.6,0,3.3)  # porch front wall with arch opening
    s.box(-5.45,-5.05,7.15,7.6,0,3.3,mat='wall')  # square corner post, NW
    s.walls(5.9,6.45,-2.2,1.8,0,3.4)  # east bay window projection
    FR.slab(s.B,5.8,6.55,-2.4,2.0,3.4,3.68,mat='trim')
 
    # Stage 2: openings/features
    N=((-5.3,7.6),(5.9,7.6)); E=((5.9,-7.1),(5.9,7.6)); S=((5.9,-7.1),(-5.3,-7.1)); W=((-5.3,7.6),(-5.3,-7.1))
    for t in (0.22,0.5,0.78):  # three symmetric multiple-light double-hung, 2nd N
        s.win(N,t,0.9,4.15,6.05)
    s.win(N,0.78,0.9,1.05,2.9); s.win(N,0.93,0.55,1.05,2.9)
    s.win(((-5.3,7.6),(-0.6,7.6)),0.5,1.6,0.15,3.0,'arch')  # central round-arch opening
    for t in (0.14,0.86):  # rectangular porch openings flanking arch
        s.win(((-5.3,7.6),(-0.6,7.6)),t,0.85,0.7,2.85)
    s.win(((-5.3,7.6),(-5.3,6.3)),0.5,0.8,0.7,2.85)  # west porch opening
    # inner porch wall: wide ten-over-one flanked by narrow four-over-one + door
    s.win(((-5.3,6.3),(-0.6,6.3)),0.42,1.5,1.0,2.85)
    s.win(((-5.3,6.3),(-0.6,6.3)),0.14,0.45,1.0,2.85)
    s.win(((-5.3,6.3),(-0.6,6.3)),0.72,0.95,0.15,2.7,'door')
    for t in (0.14,0.34,0.82):
        s.win(E,t,1.05,1.05,2.9); s.win(E,t,1.05,4.15,6.0)
    s.win(((6.45,-2.2),(6.45,1.8)),0.5,1.5,1.15,2.95)  # east bay ten-light
    for t in (0.2,0.5,0.8):
        s.win(S,t,1.05,1.05,2.9); s.win(W,t,1.05,1.05,2.9); s.win(W,t,1.05,4.15,6.0)
    s.win(S,0.5,1.3,4.0,6.05,'door')  # rear balcony door
 
    # Stage 3: materials/refinement
    s.band(-5.3,5.9,-7.1,7.6,6.12,6.68,mat='trim',off=0.24)  # projecting Prairie cornice
    s.band(-5.3,5.9,-7.1,7.6,3.3,3.6,mat='trim',off=0.14)  # cornice repeated over porch/bay level
    for (u,v) in [(-5.3,-7.1),(5.9,-7.1),(-5.3,7.6),(5.9,7.6)]:  # spherical corner brackets
        s.cyl(u,v,0.2,5.78,6.14,mat='trim',seg=10)
    for (u,v) in [(-5.05,7.95),(-0.85,7.95),(-4.15,7.95),(-1.75,7.95)]:  # FOUR jardiniere urns on piers
        s.box(u-0.34,u+0.34,v-0.34,v+0.34,0,1.1,mat='wall')
        s.cyl(u,v,0.36,1.1,1.72,mat='trim',seg=10)
        s.cyl(u,v,0.24,1.72,1.9,mat='trim',seg=10)
    s.box(-0.55,1.35,7.6,8.25,3.82,4.08,mat='trim')  # centre wrought-iron balcony deck
    s.box(-0.35,-0.1,7.6,8.1,3.35,3.82,mat='trim'); s.box(0.9,1.15,7.6,8.1,3.35,3.82,mat='trim')  # scrolled brackets
    s.rail(((-0.5,8.2),(1.3,8.2)),4.08,4.95,n=9)
    s.box(-2.6,2.2,-7.75,-7.1,3.55,3.82,mat='trim')  # rear balcony deck over service porch
    s.box(-2.6,2.2,-7.78,-7.62,3.82,4.55,mat='wall')  # low balcony wall
    s.chimney(4.4,-5.6,5.6,7.6,0.8,mat='wall')
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6/total 7.6m two-story cubical + projecting cornice/parapet.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

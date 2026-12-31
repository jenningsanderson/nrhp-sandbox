#!/usr/bin/env python3
"""Concrete Block House (83003456), 640 N. 6th Ave., Phoenix.
Evidence read/viewed: Inventory form in Photos PDF Section 7 + inset photo (Text not digitized). Vernacular Neoclassical concrete-block cottage square plan, cut-away porch, asphalt-shingled hipped roof bellcast eaves, bellcast hipped dormer pair louvered ventilators flanking boarded light, wood-shingle dormer face, 1/1 double-hung concrete lintels/sills, porch concrete-block pillar SE corner + cast Tuscan columns corners/centre front, rear sleeping porch enclosed wood siding, rear + NE additions wood siding.
MATCH: Nearest <=25m assumptive score28.7 dist11.3 area134 square-plan convergence. identity_held.
Frame: u at 0deg, modelled bounds u -6.1..9.0, v -4.2..6.0 m about anchor
(footprint ring vertex-mean, never NRHP point); openings on modelled walls only,
panelized <=1.6m, proud trim backing + dark glass. No procedural generator;
explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83003456"; NAME="Concrete Block House"; GERS="4d5920cd-cec3-4e25-9c8d-704744b637b3"
ANG=0; EAVE=3.7; TOTAL=6.3
U0=-6.1; U1=9.0; V0=-4.2; V1=6.0; CU=1.4; CV=0.9
WALL=[0.81, 0.77, 0.69, 1]; ROOF=[0.4, 0.35, 0.3, 1]; ACCENT=[0.17, 0.19, 0.21, 1]; TEXTURE="ashlar"
ANCHOR=(-112.08167748,33.45615410)
FOOTPRINTS=[
 {'gersId': '4d5920cd-cec3-4e25-9c8d-704744b637b3', 'version': 2, 'outline': [[-112.081739, 33.4561201], [-112.0815852, 33.4561201], [-112.0815852, 33.4562051], [-112.081739, 33.4562051], [-112.081739, 33.4561201]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Frame
FR=Frame(0,0,ANG,panel=[True,1.6])
PTS=footprint_from_wkb("01030000000100000005000000b2f336363b055cc02d46b82462ba40409c7521b138055cc02d46b82462ba40409c7521b138055cc05b62c0ed64ba4040b2f336363b055cc05b62c0ed64ba4040b2f336363b055cc02d46b82462ba4040",-112.08167748,33.45615410)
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
    s.walls(-5.3,5.6,-3.4,5.2,0,3.7)
    # Stage 5 fix: hip over square main cottage only, not stretched over NE addition
    FR.hip(s.B,-5.3,5.6,-3.4,5.2,3.7,6.3,3.2,over=0.45)
    s.walls(5.6,8.2,0.6,5.2,0,3.2,mat='trim')  # NE wood-siding extension, differentiated
    FR.hip(s.B,5.6,8.2,0.6,5.2,3.2,4.35,1.1,over=0.25)  # its own lower hip
    FR.shed(s.B,5.5,8.35,-3.55,0.65,3.62,3.38,over=0.05)  # cut-away porch roof on columns
    s.walls(-5.3,-3.4,-3.4,5.2,0,2.9)  # rear enclosed sleeping porch, west
    FR.slab(s.B,-5.5,-3.2,-3.6,5.4,2.9,3.12,mat='roof')
 
    # Stage 2: openings/features
    F=((5.6,-3.4),(5.6,0.6)); Fe=((8.2,0.6),(8.2,5.2)); N=((-5.3,5.2),(8.2,5.2))
    S=((5.6,-3.4),(-5.3,-3.4)); Bk=((-5.3,5.2),(-5.3,-3.4))
    s.win(F,0.5,1.1,0.15,2.4,'door')
    for t in (0.25,0.75):
        s.win(Fe,t,1.0,1.05,2.7); s.win(Bk,t,0.95,1.05,2.6)
    for t in (0.16,0.38,0.62,0.86):
        s.win(N,t,1.0,1.05,2.8); s.win(S,t,1.0,1.05,2.8)
 
    # Stage 3: materials/refinement
    s.column(8.0,-3.1,0,3.45,0.24,mat='wall')  # SE concrete-block porch pillar
    s.column(8.0,-0.9,0,3.45,0.16); s.column(8.0,0.5,0,3.45,0.16)  # Tuscan porch columns
    s.box(5.5,8.35,-3.55,0.65,0.0,0.24,mat='trim')  # cut-away porch deck
    # Documented: ONE bellcast hipped dormer, PAIR of louvered ventilators
    # flanking a boarded light, wood-shingle face (cache text) - model that pair.
    s.dormer(6.1,0.9,'E',3.0,w=2.3,h=1.45,depth=1.9)
    for vv in (0.28,1.52):  # louvered ventilator panels flanking centre
        s.box(6.08,6.28,vv-0.3,vv+0.3,3.45,4.25,mat='trim')
        for hh in (3.62,3.85,4.08):
            s.box(6.26,6.36,vv-0.3,vv+0.3,hh,hh+0.07,mat='roof')
    s.box(6.08,6.26,0.62,1.18,3.45,4.25,mat='roof')  # boarded centre light (not glass)
    s.chimney(-3.6,3.6,3.9,6.05,0.72,mat='wall')
    s.steps(((8.2,-3.4),(8.2,0.6)),0.5,w=1.8,top=0.35,n=2)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7/total 6.3m cottage + hipped roof/dormer.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

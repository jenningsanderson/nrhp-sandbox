#!/usr/bin/env python3
"""Ola School (92000415), 5 Ola School Rd., Ola, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche1-4).
1910 two-classroom school on hill facing north, rectangular mass with hipped roof, cupola, open front-gabled porch (square posts, four steps, non-original door), wood frame clapboard, corrugated metal roofs, metal apron obscuring foundation, mostly 1/1 double-hung sash (two west + three south partly obscured), smaller front-gabled library building at rear south connected by open porch (moved 1970s), two small outbuildings SW/NW. Photo 1 viewed (front-gabled porch center, hipped roof wings, weatherboard).
MATCH: Chosen d28c9753 254.2m2 23.7x10.7m true dist 36.3m west of NRHP point - beyond 25m assumptive rule, accepted on identity convergence flagged: only large rectangular building at 5 Ola School Rd, with smaller 74.3m2 building south-west matching rear library and tiny outbuildings matching nomination; NRHP point appears offset east onto road/lawn. REJECTED nearer-point alternatives none (this is nearest). True distance recomputed; original score/distM not trusted.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east,
v 90deg CCW; X(f)/Y(f) are fractions across footprint u/v bounds (rooted in outline).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="92000415"; NAME="Ola School"; GERS="d28c9753-be55-4960-9c0e-89bd42c207ad"
ANG=0; EAVE=4.2; TOTAL=7.6
WALL=[0.9, 0.86, 0.78, 1]; ROOF=[0.55, 0.56, 0.55, 1]; ACCENT=[0.35, 0.36, 0.36, 1]; TEXTURE="clapboard"
ANCHOR=(-116.2901425,44.1768065)
FOOTPRINTS=[
 {'gersId': 'd28c9753-be55-4960-9c0e-89bd42c207ad', 'version': 4, 'outline': [[-116.289994, 44.176855], [-116.290291, 44.176855], [-116.290291, 44.176758], [-116.289994, 44.176758], [-116.289994, 44.176855]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005182fe428f125dc02a91442fa3164640aed4b32094125dc02a91442fa3164640aed4b32094125dc037a79201a01646405182fe428f125dc037a79201a01646405182fe428f125dc02a91442fa3164640",-116.2901425,44.1768065)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
_UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0,U1=min(p[0] for p in _UV),max(p[0] for p in _UV)
V0,V1=min(p[1] for p in _UV),max(p[1] for p in _UV)
W,D=U1-U0,V1-V0
def X(f): return U0+f*W
def Y(f): return V0+f*D
# Stage 6 plain sash: single-quad glass/frame (no fan-triangulated poly, so no
# X/star mullions), meeting rail only unless SASH_V/SASH_H grid is documented;
# arch/gothic/segmental/diamond/disc heads as stacked horizontal bands.
SASH_V=0; SASH_H=0
def sash(s,seg,t,w,h0,h1,kind="rect",mat="accent"):
    a,b=s.T(*seg[0]),s.T(*seg[1]); n,L=s.B.outward(a,b)
    d=[(b[0]-a[0])/L,(b[1]-a[1])/L]
    cx=a[0]+(b[0]-a[0])*t; cy=a[1]+(b[1]-a[1])*t
    def quad(m,u0,u1,z0,z1,off):
        def pt(u,z): return [cx+d[0]*u+n[0]*off,z,-(cy+d[1]*u+n[1]*off)]
        s.B.g.quad(m,pt(u0,z0),pt(u1,z0),pt(u1,z1),pt(u0,z1),normal=[n[0],0,-n[1]])
    def head(m,wid,hh0,hh1,off):
        # glass/frame outline: rect to springing + banded head per kind
        if kind=="disc":
            r=wid/2; hc=(hh0+hh1)/2; nb=7
            for i in range(nb):
                z0=hc-r+2*r*i/nb; z1=hc-r+2*r*(i+1)/nb; zm=(z0+z1)/2
                hw=math.sqrt(max(r*r-(zm-hc)**2,0.001))
                quad(m,-hw,hw,z0,z1,off)
            return hh0
        if kind=="diamond":
            hc=(hh0+hh1)/2; nb=6
            for i in range(nb):
                z0=hh0+(hh1-hh0)*i/nb; z1=hh0+(hh1-hh0)*(i+1)/nb; zm=(z0+z1)/2
                hw=wid/2*(1-abs(zm-hc)/((hh1-hh0)/2))
                quad(m,-max(hw,.02),max(hw,.02),z0,z1,off)
            return hh0
        if kind=="arch": spring=hh1-wid/2
        elif kind=="gothic": spring=hh1-wid*0.55
        elif kind=="seg": spring=hh1-0.30
        else: spring=hh1
        quad(m,-wid/2,wid/2,hh0,spring,off)
        if spring<hh1:
            nb=4
            for i in range(nb):
                z0=spring+(hh1-spring)*i/nb; z1=spring+(hh1-spring)*(i+1)/nb; zm=(z0+z1)/2
                if kind=="arch":
                    r=wid/2; hw=math.sqrt(max(r*r-(zm-spring)**2,0.001))
                elif kind=="seg":
                    f=(zm-spring)/(hh1-spring); hw=wid/2*math.sqrt(max(1-f*f*0.85,0.02))
                else:
                    hw=wid/2*(1-(zm-spring)/(hh1-spring))
                quad(m,-max(hw,.015),max(hw,.015),z0,z1,off)
        return spring
    head("trim",w+0.18,h0-0.06,h1+0.06,0.055)
    spring=head(mat,w,h0,h1,0.075)
    if kind=="door":
        if w>1.3: quad("trim",-0.035,0.035,h0,h1,0.09)
        quad("trim",-w*0.31,w*0.31,h1-0.85,h1-0.18,0.085)
    elif kind=="louver":
        for i in range(4):
            z=h0+(h1-h0)*(i+0.5)/4; quad("trim",-w/2,w/2,z-0.035,z+0.035,0.09)
    elif kind in ("arch","gothic","seg"):
        quad("trim",-0.035,0.035,h0,min(spring,h1),0.09)
        quad("trim",-w/2,w/2,(h0+spring)/2-0.035,(h0+spring)/2+0.035,0.09)
        if kind=="arch": quad("trim",-0.11,0.11,h1-0.02,h1+0.30,0.09)
    elif kind=="rect":
        for i in range(SASH_H+1):
            z=h0+(h1-h0)*(i+1)/(SASH_H+2) if SASH_H else (h0+h1)/2
            quad("trim",-w/2,w/2,z-0.035,z+0.035,0.09)
        nv=SASH_V if SASH_V else (2 if w>1.45 else 0)
        for i in range(nv):
            u=-w/2+w*(i+1)/(nv+1); quad("trim",u-0.03,u+0.03,h0,h1,0.09)
    quad("trim",-w/2-0.12,w/2+0.12,h0-0.14,h0-0.02,0.09)  # sill

def build():
    s=UVSculptor(PTS,T,_th)
    s.win=lambda seg,t,w,h0,h1,kind='rect',mat='accent': sash(s,seg,t,w,h0,h1,kind,mat)  # stage-6 plain sash everywhere
    s.shed_v_step=999  # single-plane shed roofs, no segmented slabs
    # Stage 5 fix: open front-gabled porch on posts (not enclosed entry),
    # documented sash counts, louvered cupola. Identity assumptive - cap noted.
    s.walls(X(0),X(1),Y(0),Y(1),0,EAVE)
    s.roof_hip(X(0),X(1),Y(0),Y(1),EAVE,6.5,4.6,over=0.28)  # stage-6 thin eave
    # open porch: deck, four square posts, front gable, no side walls
    # stage-6: prominent front-gabled porch bay (wider/deeper/taller)
    s.box(X(.355),X(.645),Y(.98),Y(1.23),0,0.5,mat='accent')
    for fx in (.375,.625):
        for fy in (1.20,1.0): s.column(X(fx),Y(fy),0.5,3.55,0.11,mat='trim')
    s.roof_gable(X(.355),X(.645),Y(.97),Y(1.24),3.55,5.15,axis='v',over=0.22)
    s.brackets(((X(.355),Y(1.25)),(X(.645),Y(1.25))),3.5,n=6)
    # cupola with louvered sides and pyramidal cap
    s.walls(X(.45),X(.55),Y(.40),Y(.60),5.9,7.0)
    s.pyramid(X(.5),Y(.5),X(.07)-X(0),Y(.12)-Y(0),7.0,TOTAL)
    s.column(X(.5),Y(.5),TOTAL,TOTAL+0.45,0.045,mat='trim')
    # Stage 5 openings: 2 west, 3 south per text; regular 1/1 sash
    s.win(((X(.42),Y(1)),(X(.58),Y(1))),.5,1.15,0.5,2.9,'door')
    for t in (.11,.25,.75,.89): s.win(((X(0),Y(1)),(X(1),Y(1))),t,1.0,1.35,3.75)
    for t in (.2,.5,.8): s.win(((X(0),Y(0)),(X(1),Y(0))),t,1.0,1.35,3.75)  # 3 south 1/1
    for t in (.3,.7): s.win(((X(0),Y(0)),(X(0),Y(1))),t,1.0,1.35,3.75)  # 2 west 1/1
    for t in (.3,.7): s.win(((X(1),Y(0)),(X(1),Y(1))),t,.95,1.5,3.6)
    for seg in (((X(.45),Y(.60)),(X(.55),Y(.60))),((X(.45),Y(.40)),(X(.55),Y(.40))),
                ((X(.45),Y(.40)),(X(.45),Y(.60))),((X(.55),Y(.40)),(X(.55),Y(.60)))):
        s.win(seg,.5,.65,6.15,6.85,'louver')
    s.band(X(0),X(1),Y(0),Y(1),0,0.6,mat='accent',off=0.07)
    s.steps(((X(.355),Y(1.23)),(X(.645),Y(1.23))),.5,w=2.8,top=0.55,n=4)
    s.chimney(X(.78),Y(.5),5.5,6.8,0.65)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 7.6m from nomination form, stated dimensions and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

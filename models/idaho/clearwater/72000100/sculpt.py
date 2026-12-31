#!/usr/bin/env python3
"""Pierce Courthouse (72000100), ID 11, Pierce, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche1-4).
1862 two-story hewn-log courthouse 36x20ft, 16ft posts, square/half-pitch shake roof (3ft shakes), plank-sided cells with small light holes, later addition and interior remodel, outside retaining much original appearance except addition; historic photo shows steep gable end with vertical board siding, two upper windows, full-width shed porch on posts across gable front, side elevation plain. Photos viewed.
MATCH: Chosen named 'Pierce Courthouse' 78166f51 61.3m2 9.5x6.4m true dist 33.2m west - exact-name identity and 36x20ft size convergence outweigh distance; REJECTED nearest 3351267d 61.5m2 12.4m north (unnamed, 6.2x14.8m elongated, wrong proportions for 36x20) and 511d0d6e 265m2 community-center-scale west. True distances recomputed; original score/distM not trusted (offset bug).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east,
v 90deg CCW; X(f)/Y(f) are fractions across footprint u/v bounds (rooted in outline).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="72000100"; NAME="Pierce Courthouse"; GERS="78166f51-9fa6-486a-b5d2-151e7fabbc4a"
ANG=0; EAVE=4.9; TOTAL=7.8
WALL=[0.48, 0.38, 0.28, 1]; ROOF=[0.4, 0.34, 0.27, 1]; ACCENT=[0.3, 0.24, 0.18, 1]; TEXTURE="clapboard"  # horizontal courses read as log rows with bands below
ANCHOR=(-115.798099025,46.49021035)
FOOTPRINTS=[
 {'gersId': '78166f51-9fa6-486a-b5d2-151e7fabbc4a', 'version': 4, 'outline': [[-115.7981618, 46.4902389], [-115.7981609, 46.4901809], [-115.7980362, 46.4901818], [-115.7980372, 46.4902398], [-115.7981618, 46.4902389]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a8fa3a1515f35cc00f5df525c03e47408a9c741115f35cc0da4f6b3fbe3e47408b016d0613f35cc0160cf846be3e474073bf9e0a13f35cc04a19822dc03e4740a8fa3a1515f35cc00f5df525c03e4740",-115.798099025,46.49021035)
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
    # Stage 5 fix: full-width OPEN shed porch on posts across gable front
    # (was enclosed box), regular openings. Exact-name match, 33.2 m - cap noted.
    s.walls(X(0),X(1),Y(0),Y(1),0,EAVE)
    s.roof_gable(X(0),X(1),Y(0),Y(1),EAVE,TOTAL,axis='u',over=0.28,gable='accent')
    s.box(X(.98),X(1.16),Y(.02),Y(.98),0,0.35,mat='accent')
    for t in (.06,.28,.5,.72,.94): s.column(X(1.13),Y(t),0.35,2.75,0.09,mat='accent')
    # stage-6: ONE shed plane (not segmented/gabled slabs) + thin fascia
    s.B.roof_quad('roof',(s.T(X(.95),Y(-.03)),3.6),(s.T(X(.95),Y(1.03)),3.6),
                  (s.T(X(1.19),Y(1.03)),2.78),(s.T(X(1.19),Y(-.03)),2.78))
    s.box(X(1.17),X(1.20),Y(-.02),Y(1.02),2.62,2.8,mat='trim')
    for z in (0.75,1.35,1.95,2.55,3.15,3.75,4.35):  # hewn-log course shadow lines
        s.band(X(0),X(1),Y(0),Y(1),z,z+0.09,mat='accent',off=0.045)
    for fx in (0,1):
        for fy in (0,1): s.box(X(fx)-0.14,X(fx)+0.14,Y(fy)-0.14,Y(fy)+0.14,0,EAVE,mat='accent')  # notched corners
    # Stage 5 openings: two upper gable windows, door + flanking lower, regular sides
    for t in (.28,.72): s.win(((X(1),Y(0)),(X(1),Y(1))),t,.95,3.15,4.7,'rect','trim')  # lit upper sash, not boarded
    s.win(((X(1),Y(0)),(X(1),Y(1))),.5,1.1,0.35,2.55,'door')
    for t in (.2,.8): s.win(((X(1),Y(0)),(X(1),Y(1))),t,.8,1.2,2.6)
    for t in (.2,.5,.8):
        s.win(((X(0),Y(0)),(X(1),Y(0))),t,.7,1.5,2.9)
        s.win(((X(0),Y(1)),(X(1),Y(1))),t,.7,1.5,2.9)
    for t in (.3,.7): s.win(((X(0),Y(0)),(X(0),Y(1))),t,.75,2.9,4.3)
    s.band(X(0),X(1),Y(0),Y(1),0,0.45,mat='accent',off=0.06)
    s.steps(((X(1.16),Y(.02)),(X(1.16),Y(.98))),.5,w=2.0,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.9m/total 7.8m from nomination form, stated dimensions and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

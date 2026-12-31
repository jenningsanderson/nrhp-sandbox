#!/usr/bin/env python3
"""Jefferson County Courthouse (87001586), 134 N. Clark, Rigby, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche1-4).
1938 Art Deco WPA courthouse, detached two-story on raised basement, original T-plan modified by one-story side/rear additions, five-bay front with centered outset stepped-up entrance, dark-brown to light-tan mottled brick common bond, concrete foundation, flat roof, multi-light steel sash with operable inner sash, cream/blue/orange foliate terra cotta at entry surround/capping course/sills and incised 'Courthouse' panel atop entry bay (lettering not modelled), brick-header row below capping, soldier string courses/lintels, original Art Deco lamps flanking entrance. Photo 1 viewed (five-bay front, stepped entry, one-story side additions).
MATCH: Chosen named 'D.L. Evans Bank' eb2e541d 705.8m2 true dist 2.3m south - courthouse building in bank reuse, T/addition outline; Zions Bank 462m2 49.6m rejected (different bank building). Original score/distM not trusted (offset bug); true distance recomputed.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east,
v 90deg CCW; X(f)/Y(f) are fractions across footprint u/v bounds (rooted in outline).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="87001586"; NAME="Jefferson County Courthouse"; GERS="eb2e541d-7bb9-4db2-a27a-711e32ec5874"
ANG=0; EAVE=9.0; TOTAL=10.4
WALL=[0.48, 0.34, 0.26, 1]; ROOF=[0.4, 0.38, 0.35, 1]; ACCENT=[0.85, 0.78, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-111.911311475,43.673050825)
FOOTPRINTS=[
 {'gersId': 'eb2e541d-7bb9-4db2-a27a-711e32ec5874', 'version': 1, 'outline': [[-111.9112369, 43.6731451], [-111.9113943, 43.6731479], [-111.9113905, 43.673079], [-111.9114945, 43.6730735], [-111.9114907, 43.6728882], [-111.9111354, 43.6728983], [-111.9111164, 43.6730891], [-111.9112331, 43.6730855], [-111.9112369, 43.6731451]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000241a93b451fa5bc038fb5e9e29d64540b110c24854fa5bc07fefdbb529d64540a5d8d13854fa5bc0ec4fe27327d64540f8fe06ed55fa5bc0f226bf4527d64540ecc616dd55fa5bc0a26e563321d64540964eda0a50fa5bc05a04108821d645405a3629bb4ffa5bc0a4e59bc827d6454018e2a2a451fa5bc0b6f468aa27d64540241a93b451fa5bc038fb5e9e29d64540",-111.911311475,43.673050825)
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
SASH_V=2; SASH_H=2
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
    # Stage 5 fix: one-story side/rear additions ROOFED (flat slabs + parapet
    # trim, no open wall boxes/courtyard void), entry terra-cotta + lamps.
    s.walls(X(.06),X(.94),Y(.62),Y(1),0,EAVE)
    s.walls(X(.30),X(.70),Y(.18),Y(.68),0,EAVE)
    # stage-6: thin flat roofs inset behind parapet bands (no pitched slabs)
    s.box(X(.075),X(.925),Y(.635),Y(.985),EAVE,EAVE+0.14,mat='roof')
    s.box(X(.315),X(.685),Y(.195),Y(.665),EAVE,EAVE+0.14,mat='roof')
    s.band(X(.06),X(.94),Y(.62),Y(1),EAVE,EAVE+0.38,mat='wall',off=0.02)
    s.band(X(.30),X(.70),Y(.18),Y(.68),EAVE,EAVE+0.38,mat='wall',off=0.02)
    s.walls(X(0),X(.30),Y(.30),Y(.66),0,4.2)
    s.walls(X(.70),X(1),Y(.30),Y(.66),0,4.2)
    s.walls(X(.18),X(.82),Y(0),Y(.24),0,4.0)
    s.box(X(.015),X(.285),Y(.315),Y(.645),4.2,4.34,mat='roof')
    s.box(X(.715),X(.985),Y(.315),Y(.645),4.2,4.34,mat='roof')
    s.box(X(.195),X(.805),Y(.015),Y(.225),4.0,4.14,mat='roof')
    s.band(X(0),X(.30),Y(.30),Y(.66),4.2,4.48,mat='wall',off=0.02)
    s.band(X(.70),X(1),Y(.30),Y(.66),4.2,4.48,mat='wall',off=0.02)
    s.band(X(.18),X(.82),Y(0),Y(.24),4.0,4.28,mat='wall',off=0.02)
    s.band(X(0),X(.30),Y(.30),Y(.66),3.9,4.2,mat='trim',off=0.08)
    s.band(X(.70),X(1),Y(.30),Y(.66),3.9,4.2,mat='trim',off=0.08)
    s.band(X(.18),X(.82),Y(0),Y(.24),3.7,4.0,mat='trim',off=0.08)
    # stepped-up centered entry bay with terra-cotta surround tiers
    s.walls(X(.42),X(.58),Y(.94),Y(1.05),0,9.7)
    # stage-6: stronger terra-cotta stepped tiers + incised panel zone
    s.box(X(.395),X(.605),Y(.93),Y(1.065),9.55,9.95,mat='trim')
    s.box(X(.425),X(.575),Y(.945),Y(1.07),9.95,TOTAL+0.25,mat='trim')
    s.box(X(.40),X(.44),Y(.99),Y(1.065),0.9,9.0,mat='trim')
    s.box(X(.56),X(.60),Y(.99),Y(1.065),0.9,9.0,mat='trim')
    s.box(X(.40),X(.60),Y(.99),Y(1.065),8.6,9.05,mat='trim')
    s.box(X(.435),X(.565),Y(1.02),Y(1.075),4.45,5.0,mat='trim')
    # Stage 5 openings: five-bay front, regular multi-light sash
    s.win(((X(.42),Y(1.05)),(X(.58),Y(1.05))),.5,1.9,1.25,4.2,'door')
    s.win(((X(.42),Y(1.05)),(X(.58),Y(1.05))),.5,1.15,5.2,8.4)
    for t in (.12,.28,.72,.88):
        s.win(((X(.06),Y(1)),(X(.94),Y(1))),t,1.15,5.4,8.4)
        s.win(((X(.06),Y(1)),(X(.94),Y(1))),t,1.15,1.7,4.5)
    for t in (.25,.5,.75):
        s.win(((X(.06),Y(.62)),(X(.06),Y(1))),t,1.1,5.4,8.4)
        s.win(((X(.94),Y(.62)),(X(.94),Y(1))),t,1.1,5.4,8.4)
        s.win(((X(.18),Y(0)),(X(.82),Y(0))),t,1.1,1.2,3.4)
    for t in (.35,.65):
        s.win(((X(0),Y(.66)),(X(.30),Y(.66))),t,1.1,1.2,3.5)
        s.win(((X(.70),Y(.66)),(X(1),Y(.66))),t,1.1,1.2,3.5)
        s.win(((X(0),Y(.30)),(X(0),Y(.66))),.5,1.1,1.2,3.5)
        s.win(((X(1),Y(.30)),(X(1),Y(.66))),.5,1.1,1.2,3.5)
    s.band(X(.06),X(.94),Y(.62),Y(1),8.55,8.9,mat='trim',off=0.09)
    s.band(X(.06),X(.94),Y(.62),Y(1),4.65,4.9,mat='trim',off=0.07)
    s.band(X(.06),X(.94),Y(.62),Y(1),0,1.2,mat='accent',off=0.06)
    s.steps(((X(.42),Y(1.05)),(X(.58),Y(1.05))),.5,w=3.2,top=1.25,n=6)
    # original Art Deco lamps flanking entrance
    for fx in (.395,.605):
        s.column(X(fx),Y(1.07),1.25,3.6,0.09,mat='accent')
        s.cyl(X(fx),Y(1.07),0.22,3.6,4.05,mat='trim',seg=8)
        s.cone(X(fx),Y(1.07),0.3,4.05,4.35,mat='accent',seg=8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 10.4m from nomination form, stated dimensions and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

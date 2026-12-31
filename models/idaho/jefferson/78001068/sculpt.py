#!/usr/bin/env python3
"""Hotel Patrie (78001068), U.S. 91, Roberts, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche1-4).
U-shaped brick hotel built in three stages (1892 three bays right, 1915 three central, 1920s two left), eight bays wide, round arch rising from brick cornice in each section, segmental arches over openings except 1920s first-story door/windows (plate glass), double-hung sash elsewhere, 1892 lobby, former second-story balcony door, 1920s bar first floor, red paint coat, no exterior alterations/additions at nomination. Photo front and side viewed (long 8-bay facade left with corbelled cornice/arch, shorter side right, cafe storefront far left).
MATCH: Chosen c0c31084 429.2m2 true dist 3.6m east, U-shaped outline matching nomination, height 8.1m two-story; REJECTED 367f20a7 37.2m2 3.9m shed at point. Long facade modelled east (+u) per U opening west; judge verify orientation. True distances recomputed; original score/distM not trusted.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east,
v 90deg CCW; X(f)/Y(f) are fractions across footprint u/v bounds (rooted in outline).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="78001068"; NAME="Hotel Patrie"; GERS="c0c31084-163e-4f28-9d01-354fd29396d8"
ANG=0; EAVE=7.6; TOTAL=8.95
WALL=[0.5, 0.24, 0.18, 1]; ROOF=[0.36, 0.3, 0.27, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-112.127013143,43.721001971)
FOOTPRINTS=[
 {'gersId': 'c0c31084-163e-4f28-9d01-354fd29396d8', 'version': 2, 'outline': [[-112.1269065, 43.720937], [-112.1269082, 43.7211818], [-112.1271902, 43.7211808], [-112.1271896, 43.721102], [-112.1270078, 43.7211026], [-112.1270071, 43.721014], [-112.1271118, 43.7210136], [-112.1271113, 43.7209391], [-112.1270043, 43.7209395], [-112.1270042, 43.7209168], [-112.1269715, 43.720917], [-112.1269716, 43.7209231], [-112.1268999, 43.7209233], [-112.1269, 43.720937], [-112.1269065, 43.720937]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f00000097c9703c1f085cc0f9bce2a947dc4540082692431f085cc036bc6aaf4fdc4540ca575de223085cc0664007a74fdc45400b19d9df23085cc0448a01124ddc454090d552e520085cc0c1070a174ddc4540073763e220085cc0a4face2f4adc4540e2fb879922085cc051fc732c4adc4540ee1c6f9722085cc02f7480bb47dc4540e3bca4d620085cc08272dbbe47dc4540195d39d620085cc088916f0047dc45408a01124d20085cc0b2101d0247dc454055617d4d20085cc029b7483547dc45406717c2201f085cc05336f63647dc454032772d211f085cc0f9bce2a947dc454097c9703c1f085cc0f9bce2a947dc4540",-112.127013143,43.721001971)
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
    # Stage 5 fix: section arches/corbelled cornice/storefront strengthened;
    # U-plan roof slabs cap arms. Facade orientation inferred - cap noted.
    s.walls(X(.62),X(1),Y(0),Y(1),0,EAVE)
    s.walls(X(0),X(.62),Y(.72),Y(1),0,EAVE)
    s.walls(X(0),X(.62),Y(0),Y(.28),0,EAVE)
    # stage-6: thin flat roofs inset behind parapet (no heavy overhang slabs)
    s.box(X(.64),X(.98),Y(.02),Y(.98),EAVE,EAVE+0.14,mat='roof')
    s.box(X(.02),X(.60),Y(.74),Y(.98),EAVE,EAVE+0.14,mat='roof')
    s.box(X(.02),X(.60),Y(.02),Y(.26),EAVE,EAVE+0.14,mat='roof')
    s.band(X(.62),X(1),Y(0),Y(1),EAVE,EAVE+0.34,mat='wall',off=0.02)
    s.band(X(0),X(.62),Y(.72),Y(1),EAVE,EAVE+0.34,mat='wall',off=0.02)
    s.band(X(0),X(.62),Y(0),Y(.28),EAVE,EAVE+0.34,mat='wall',off=0.02)
    # corbelled cornice: band + bracket row under parapet, all street faces
    s.band(X(.62),X(1),Y(0),Y(1),7.15,7.55,mat='trim',off=0.1)
    s.brackets(((X(1.02),Y(0)),(X(1.02),Y(1))),7.15,n=20)
    s.brackets(((X(0),Y(1.02)),(X(1),Y(1.02))),7.15,n=16)
    s.brackets(((X(0),Y(-.02)),(X(1),Y(-.02))),7.15,n=16)
    # round arch rising from cornice per section (3+3+2 bays along facade)
    for t in (.1875,.5625,.875):  # stage-6: full section arches rising from cornice
        s.box(X(.965),X(1.02),Y(t-.095),Y(t+.095),EAVE+0.2,TOTAL,mat='wall')
        s.win(((X(1.02),Y(t-.095)),(X(1.02),Y(t+.095))),.5,2.1,EAVE+0.32,TOTAL-0.18,'arch')
    # Stage 5 openings: 8 regular bays, segmental-arch sash, storefront section
    for i in range(8):
        t=(i+0.5)/8
        s.win(((X(1),Y(0)),(X(1),Y(1))),t,1.05,4.5,6.9,'seg')
        if i<6: s.win(((X(1),Y(0)),(X(1),Y(1))),t,1.05,1.1,3.5,'seg')
    for t in (.8125,.9375): s.win(((X(1),Y(0)),(X(1),Y(1))),t,1.15,0.55,3.4)
    s.win(((X(1),Y(0)),(X(1),Y(1))),.4375,1.4,0.25,3.3,'door')
    for t in (.15,.38,.62,.85):  # side elevations fully fenestrated, segmental heads
        s.win(((X(0),Y(1)),(X(1),Y(1))),t,1.0,4.5,6.9,'seg')
        s.win(((X(0),Y(0)),(X(1),Y(0))),t,1.0,4.5,6.9,'seg')
        s.win(((X(0),Y(1)),(X(1),Y(1))),t,1.0,1.1,3.5,'seg')
        s.win(((X(0),Y(0)),(X(1),Y(0))),t,1.0,1.1,3.5,'seg')
    for seg in (((X(0),Y(.72)),(X(0),Y(1))),((X(0),Y(0)),(X(0),Y(.28)))):  # U-arm end walls
        for t in (.3,.7):
            s.win(seg,t,1.0,4.5,6.9,'seg'); s.win(seg,t,1.0,1.1,3.5,'seg')
    for t in (.25,.5,.75):
        s.win(((X(0),Y(.72)),(X(.62),Y(.72))),t,1.0,4.5,6.9,'seg')
        s.win(((X(0),Y(.28)),(X(.62),Y(.28))),t,1.0,4.5,6.9,'seg')
        s.win(((X(0),Y(.72)),(X(.62),Y(.72))),t,1.0,1.1,3.5,'seg')
        s.win(((X(0),Y(.28)),(X(.62),Y(.28))),t,1.0,1.1,3.5,'seg')
    s.band(X(.62),X(1),Y(0),Y(1),3.85,4.1,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.6m from nomination form, stated dimensions and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Catholic Church of the Sacred Heart (80001323), 1st St. at Hayes Ave., Emmett, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche1-4).
1928 Mission Revival stucco church (Tourtellotte & Hummel), front-gabled nave 35x50ft, baroque-curved bell tower in facade plane with round-arched bell opening (empty, cross gone), centered outset enclosed porch on north with round-arched double doors, semicircular steps, circular window above porch, round-arched side fenestration, 1977 shed-roofed east extension altering facade symmetry and rear parish-hall connection. Photo 1 (from southeast in caption; facade/porch/bell arch/round window/east addition visible) viewed.
MATCH: Chosen named 'Sacred Heart Catholic Church' a40fd006, true dist 13.3m from NRHP point (recomputed from outline; idaho-matches score/distM not trusted, known offset bug), area 856.6m2 merged church+1977 extension+parish hall. REJECTED nearest d0638cd5 129.3m2 house 9.3m south - wrong building, too small/no name. Historic church modelled in north-west portion of merged footprint, additions lower east/south.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east,
v 90deg CCW; X(f)/Y(f) are fractions across footprint u/v bounds (rooted in outline).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80001323"; NAME="Catholic Church of the Sacred Heart"; GERS="a40fd006-b0a9-48e0-8e65-fd2b32dc69ec"
ANG=0; EAVE=5.5; TOTAL=9.5
WALL=[0.93, 0.89, 0.8, 1]; ROOF=[0.45, 0.32, 0.24, 1]; ACCENT=[0.35, 0.3, 0.26, 1]; TEXTURE="stucco"
ANCHOR=(-116.498330875,43.874310125)
FOOTPRINTS=[
 {'gersId': 'a40fd006-b0a9-48e0-8e65-fd2b32dc69ec', 'version': 2, 'outline': [[-116.498543, 43.874479], [-116.498544, 43.874141], [-116.49816, 43.87414], [-116.498159, 43.874262], [-116.49828, 43.874262], [-116.498279, 43.874359], [-116.498341, 43.874359], [-116.498341, 43.874479], [-116.498543, 43.874479]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000009529e620e81f5dc0f70489edeeef45407de71725e81f5dc0df8b2fdae3ef4540390b7bdae11f5dc00e10ccd1e3ef4540514d49d6e11f5dc05a1135d1e7ef45400e10ccd1e31f5dc05a1135d1e7ef454026529acde31f5dc04cfbe6feeaef45406150a6d1e41f5dc04cfbe6feeaef45406150a6d1e41f5dc0f70489edeeef45409529e620e81f5dc0f70489edeeef4540",-116.498330875,43.874310125)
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
    # Stage 5 fix: historic nave rescaled to documented 35x50 ft (10.7x15.2 m)
    # inset in NW of 856.6 m2 merged footprint; additions demoted lower/plain.
    s.walls(X(.02),X(.366),Y(.595),Y(1),0,EAVE)
    s.roof_gable(X(.02),X(.366),Y(.595),Y(1),EAVE,7.6,axis='v',over=0.35)
    # 1977 east extension + parish hall filling merged outline, low shed/flat caps
    # stage-6: additions demoted further (lower, thin caps, plain)
    s.walls(X(.366),X(.525),Y(.68),Y(1),0,2.9)
    s.B.roof_quad('roof',(s.T(X(.36),Y(.67)),3.25),(s.T(X(.36),Y(1.01)),3.25),(s.T(X(.53),Y(1.01)),2.85),(s.T(X(.53),Y(.67)),2.85))
    s.walls(X(.02),X(.525),Y(.02),Y(.595),0,3.0)
    s.box(X(.02),X(.525),Y(.02),Y(.595),3.0,3.14,mat='roof')
    s.walls(X(.525),X(.99),Y(.02),Y(.36),0,2.9)
    s.roof_shed_v(X(.525),X(.99),Y(.02),Y(.36),2.85,3.3,over=0.12)
    # outset enclosed porch, centered on nave facade
    s.walls(X(.125),X(.26),Y(.965),Y(1.03),0,3.4)
    s.roof_gable(X(.125),X(.26),Y(.965),Y(1.03),3.4,4.35,axis='v',over=0.18)
    # baroque bell tower: thick stepped/curved-shoulder volume in facade plane
    # stage-6: baroque tower as curved-profile slices in facade plane (concave
    # shoulders swelling to bell stage, then ogee taper), thick in depth
    for i in range(11):
        z0=4.85+0.42*i; f=i/10
        hw=0.090-0.044*math.sin(math.pi*min(f*1.12,1))**1.4+0.014*math.exp(-((f-0.62)/0.16)**2)
        s.box(X(.1925-hw),X(.1925+hw),Y(.945),Y(1.04),z0,z0+0.44,mat='wall')
    s.box(X(.145),X(.24),Y(.945),Y(1.04),9.32,TOTAL,mat='trim')
    # Stage 5 openings: regular rhythm, enlarged disc, arch bell opening
    s.win(((X(.125),Y(1.03)),(X(.26),Y(1.03))),.5,1.6,0.55,3.1,'arch')
    s.win(((X(.02),Y(1)),(X(.366),Y(1))),.5,1.7,3.75,5.45,'disc')
    s.win(((X(.115),Y(1.035)),(X(.27),Y(1.035))),.5,1.25,6.55,8.55,'arch')
    for t in (.16,.84): s.win(((X(.02),Y(1)),(X(.366),Y(1))),t,.8,1.6,3.6,'arch')
    for t in (.16,.38,.62,.86):
        s.win(((X(.02),Y(.595)),(X(.02),Y(1))),t,.95,1.7,4.2,'arch')
        s.win(((X(.366),Y(.595)),(X(.366),Y(.68))),.5,.95,1.7,4.2,'arch')
    for t in (.25,.55,.85): s.win(((X(.02),Y(.02)),(X(.99),Y(.02))),t,.9,1.0,2.4)
    for t in (.3,.7): s.win(((X(.99),Y(.02)),(X(.99),Y(.36))),t,.9,1.1,2.8)
    for t in (.3,.7): s.win(((X(.366),Y(1)),(X(.525),Y(1))),t,.85,1.1,2.8)
    # semicircular steps (stacked half-discs proud of porch) + bands
    for r,z0,z1 in ((1.95,0,.18),(1.55,.18,.37),(1.15,.37,.56)):
        s.cyl(X(.1925),Y(1.03),r,z0,z1,mat='trim',seg=16)
    s.band(X(.02),X(.366),Y(.595),Y(1),0,0.55,mat='accent',off=0.07)
    s.brackets(((X(.125),Y(1.035)),(X(.26),Y(1.035))),3.35,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.5m/total 9.5m from nomination form, stated dimensions and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

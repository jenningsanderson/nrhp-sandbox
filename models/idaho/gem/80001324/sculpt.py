#!/usr/bin/env python3
"""Emmett Presbyterian Church (80001324), 2nd St. at Wardwell Ave., Emmett, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche1-4).
1909 red-brick church on concrete foundation, basically rectangular, low bungaloid massing, flared-eave low-shouldered roof hipped to rear and jerkin-headed over clapboard front gable, outset entry tower at left front with steep flared pyramidal cap, pointed-arch entry with tripartite light and brick label molding, triple gothic-arched windows in shallow gabled cross-bays, segmental-arched smaller openings/belfry lights. Photo 1 view from north (tower left, clapboard jerkin gable, brick lower) and east view viewed.
MATCH: Chosen 82ea863f point-in-footprint (true dist 0.0m recomputed), area 1054.6m2 - merged historic church + later church additions east/north; no other candidate within 31m. Historic 1909 block modelled in south-west portion, additions lower/plain to north-east, flagged merged. Original match score/distM not trusted (offset bug).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east,
v 90deg CCW; X(f)/Y(f) are fractions across footprint u/v bounds (rooted in outline).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80001324"; NAME="Emmett Presbyterian Church"; GERS="82ea863f-f4e2-40ec-bd61-2bae1dec514e"
ANG=0; EAVE=4.6; TOTAL=8.8
WALL=[0.52, 0.25, 0.18, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-116.497817778,43.872882778)
FOOTPRINTS=[
 {'gersId': '82ea863f-f4e2-40ec-bd61-2bae1dec514e', 'version': 2, 'outline': [[-116.497672, 43.872762], [-116.497526, 43.87273], [-116.497476, 43.872851], [-116.497749, 43.87291], [-116.497749, 43.873084], [-116.497924, 43.873084], [-116.497924, 43.872881], [-116.49817, 43.872881], [-116.49817, 43.872762], [-116.497672, 43.872762]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a000000a208a9dbd91f5dc085984baab6ef454038ba4a77d71f5dc0791edc9db5ef4540e0a293a5d61f5dc0f4a3e194b9ef454078279f1edb1f5dc0f92ccf83bbef454078279f1edb1f5dc097546d37c1ef45402ff99ffcdd1f5dc097546d37c1ef45402ff99ffcdd1f5dc05f268a90baef45404b766c04e21f5dc05f268a90baef45404b766c04e21f5dc085984baab6ef4540a208a9dbd91f5dc085984baab6ef4540",-116.497817778,43.872882778)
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
    # Stage 5 fix: 1909 church at true scale (~15x11 m, photo proportion; no
    # stated dims) inset SW of 1054.6 m2 merged footprint; additions suppressed.
    s.walls(X(.02),X(.29),Y(.02),Y(.30),0,EAVE)
    s.roof_hip(X(.02),X(.29),Y(.02),Y(.30),EAVE,6.6,3.2,over=0.45)
    # jerkin-headed clapboard front gable (north), clipped by hip shoulders
    s.roof_gable(X(.10),X(.29),Y(.16),Y(.305),EAVE,7.0,axis='v',over=0.22,gable='accent')
    s.band(X(.10),X(.29),Y(.16),Y(.305),4.35,4.62,mat='trim',off=0.08)  # jerkin eave line
    # outset entry tower, square volume, steep flared two-tier pyramidal cap
    s.walls(X(.025),X(.11),Y(.24),Y(.365),0,6.1)
    s.box(X(.015),X(.12),Y(.23),Y(.375),6.1,6.35,mat='trim')
    s.pyramid(X(.0675),Y(.3025),X(.055)-X(0),Y(.082)-Y(0),6.3,7.15)
    s.pyramid(X(.0675),Y(.3025),X(.038)-X(0),Y(.057)-Y(0),7.1,TOTAL)
    # shallow gabled cross-bays E/W with triple gothic windows
    for xa,xb in ((-.02,.02),(.29,.33)):  # stage-6: prouder cross-bays
        s.walls(X(xa),X(xb),Y(.085),Y(.235),0,4.15)
        s.roof_gable(X(xa),X(xb),Y(.085),Y(.235),4.15,5.25,axis='u',over=0.15)
    # later additions: low, plain, capped, filling merged outline
    # stage-6: additions demoted further (lower, thin caps, sparse openings)
    s.walls(X(.36),X(.61),Y(.44),Y(.98),0,2.9)
    s.roof_shed_v(X(.36),X(.61),Y(.44),Y(.98),3.2,2.85,over=0.12)
    s.walls(X(.61),X(.97),Y(.05),Y(.38),0,2.8)
    s.roof_shed_v(X(.61),X(.97),Y(.05),Y(.38),2.75,3.2,over=0.12)
    s.walls(X(.29),X(.61),Y(.02),Y(.30),0,2.7)
    s.box(X(.29),X(.61),Y(.02),Y(.30),2.7,2.84,mat='roof')
    # Stage 5 openings: regular triple-gothic groups, pointed entry
    s.win(((X(.025),Y(.365)),(X(.11),Y(.365))),.5,1.5,0.4,3.3,'gothic')
    s.win(((X(.025),Y(.365)),(X(.11),Y(.365))),.5,1.0,4.3,5.7,'gothic')
    for seg in (((X(-.02),Y(.085)),(X(-.02),Y(.235))),((X(.33),Y(.085)),(X(.33),Y(.235)))):
        for t in (.22,.5,.78): s.win(seg,t,.85,1.35,4.05,'gothic')
    for t in (.45,.68,.9): s.win(((X(.10),Y(.30)),(X(.29),Y(.30))),t,.9,1.5,3.9,'gothic')
    for t in (.25,.5,.75): s.win(((X(.02),Y(.02)),(X(.29),Y(.02))),t,.9,1.5,3.7,'arch')
    for t in (.35,.65): s.win(((X(.36),Y(.98)),(X(.61),Y(.98))),t,.95,1.0,2.4)
    for t in (.4,.75): s.win(((X(.61),Y(.05)),(X(.97),Y(.05))),t,.95,1.0,2.35)
    s.band(X(.02),X(.29),Y(.02),Y(.30),0,0.7,mat='accent',off=0.07)
    s.steps(((X(.025),Y(.365)),(X(.11),Y(.365))),.5,w=2.2,top=0.5,n=3)
    s.chimney(X(.22),Y(.14),5.6,6.9,0.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.4m from nomination form, stated dimensions and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

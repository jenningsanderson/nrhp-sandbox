#!/usr/bin/env python3
"""Sweet Methodist Episcopal Church (97000766), 7200 Sweet-Ola Hwy, Sweet, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche1-4).
1905 one-and-a-half-story rectangular church approx 24x36ft main, west-facing gabled front, basalt rubble foundation, wood frame white shiplap, steeply pitched ridged-metal gable roof over wood shingles, 8x8ft projecting gabled entry with double doors and pointed false-Gothic tympanum with four triangular lights, square 6x6ft belfry above entry with diamond casement west, louvered top third all sides, steep flared hipped cap and wooden spire, 2/2 sash with false-Gothic arches (one each side of west facade, three south, two north, one NE rear), plain white trim, c.1958 concrete-block furnace room 17x13ft on north with block chimney, rear offset door with transom. Photo 1 viewed (west front, entry, belfry, spire, south side).
MATCH: Chosen 21220266 point-in-footprint (true dist 0.0m recomputed), area 267.9m2 merged church+furnace room+nearby annex; historic church modelled west/central portion, furnace/annex lower north-east. Original score/distM not trusted (offset bug).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -13deg from east,
v 90deg CCW; X(f)/Y(f) are fractions across footprint u/v bounds (rooted in outline).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="97000766"; NAME="Sweet Methodist Episcopal Church"; GERS="21220266-d02d-4c3f-8367-ddab68bb1d41"
ANG=-13; EAVE=4.6; TOTAL=10.5
WALL=[0.94, 0.92, 0.88, 1]; ROOF=[0.5, 0.51, 0.5, 1]; ACCENT=[0.38, 0.36, 0.33, 1]; TEXTURE="clapboard"
ANCHOR=(-116.32766925,43.96904225)
FOOTPRINTS=[
 {'gersId': '21220266-d02d-4c3f-8367-ddab68bb1d41', 'version': 2, 'outline': [[-116.327737, 43.969061], [-116.327798, 43.969071], [-116.327826, 43.968984], [-116.327627, 43.968951], [-116.327599, 43.96904], [-116.327533, 43.969029], [-116.327516, 43.969084], [-116.327718, 43.969118], [-116.327737, 43.969061]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000001b2c9ca4f9145dc01f6adb300afc45406e6c76a4fa145dc04240be840afc4540d331e719fb145dc0732cefaa07fc454058923cd7f7145dc097361c9606fc4540f3cccb61f7145dc00742b28009fc454017d7f84cf6145dc013f06b2409fc4540ac3aab05f6145dc0d789cbf10afc4540e013eb54f9145dc083fb010f0cfc45401b2c9ca4f9145dc01f6adb300afc4540",-116.32766925,43.96904225)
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
    # Stage 5 fix: church rescaled to documented 24x36 ft (7.3x11 m), entry
    # 8x8 ft, belfry 6x6 ft, furnace 17x13 ft; annex demoted in merged outline.
    s.walls(X(.10),X(.605),Y(.28),Y(.725),0,EAVE)
    s.roof_gable(X(.10),X(.605),Y(.28),Y(.725),EAVE,7.35,axis='u',over=0.26)
    s.walls(X(0),X(.112),Y(.425),Y(.575),0,3.3)
    s.roof_gable(X(0),X(.112),Y(.425),Y(.575),3.3,4.4,axis='u',over=0.28)
    # square belfry, louvered top third, flared cap and spire
    s.walls(X(.014),X(.098),Y(.444),Y(.556),3.3,7.4)
    s.box(X(.0),X(.112),Y(.43),Y(.57),7.4,7.62,mat='trim')
    s.pyramid(X(.056),Y(.5),X(.062)-X(0),Y(.075)-Y(0),7.6,8.55)
    s.cone(X(.056),Y(.5),0.62,8.5,TOTAL,seg=8)
    # c.1958 concrete-block furnace room north, plain; annex east demoted
    s.walls(X(.30),X(.54),Y(.725),Y(.97),0,3.0,mat='accent')
    s.roof_shed_v(X(.30),X(.54),Y(.725),Y(.97),3.35,2.95,over=0.13)
    s.walls(X(.70),X(.97),Y(.35),Y(.75),0,2.55)  # stage-6 annex demoted, one thin shed roof
    s.B.roof_quad('roof',(s.T(X(.695),Y(.345)),2.95),(s.T(X(.695),Y(.755)),2.95),(s.T(X(.975),Y(.755)),2.55),(s.T(X(.975),Y(.345)),2.55))
    # Stage 5 openings per text: W 1+1, S 3, N 2, rear 1+door; regular gothic
    s.win(((X(0),Y(.425)),(X(0),Y(.575))),.5,1.4,0.35,2.9,'gothic')
    s.win(((X(.10),Y(.28)),(X(.10),Y(.725))),.16,.9,1.6,3.9,'gothic')
    s.win(((X(.10),Y(.28)),(X(.10),Y(.725))),.84,.9,1.6,3.9,'gothic')
    s.win(((X(.014),Y(.444)),(X(.014),Y(.556))),.5,.72,4.7,5.85,'diamond')  # documented diamond casement
    for seg in (((X(.014),Y(.556)),(X(.098),Y(.556))),((X(.014),Y(.444)),(X(.098),Y(.444))),
                ((X(.014),Y(.444)),(X(.014),Y(.556))),((X(.098),Y(.444)),(X(.098),Y(.556)))):
        s.win(seg,.5,.72,6.35,7.25,'louver')
    for t in (.22,.5,.78): s.win(((X(.10),Y(.28)),(X(.605),Y(.28))),t,.9,1.6,3.9,'gothic')
    for t in (.18,.88): s.win(((X(.10),Y(.725)),(X(.605),Y(.725))),t,.9,1.6,3.9,'gothic')
    s.win(((X(.605),Y(.28)),(X(.605),Y(.725))),.22,.85,0.35,2.7,'door')
    s.win(((X(.605),Y(.28)),(X(.605),Y(.725))),.72,.9,1.6,3.9,'gothic')
    for t in (.3,.7): s.win(((X(.30),Y(.97)),(X(.54),Y(.97))),t,.8,1.1,2.5)
    s.band(X(.10),X(.605),Y(.28),Y(.725),0,0.65,mat='accent',off=0.07)
    s.chimney(X(.42),Y(.85),3.0,5.4,0.7,mat='accent')
    s.steps(((X(0),Y(.425)),(X(0),Y(.575))),.5,w=2.0,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 10.5m from nomination form, stated dimensions and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

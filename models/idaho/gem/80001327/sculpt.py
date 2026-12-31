#!/usr/bin/env python3
"""St. Mary's Episcopal Church (80001327), 1st St. at Wardwell Ave., Emmett, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche1-4).
1886 frame nave moved 1928, wood-shingle siding, ell plan: main gabled block with eave returns facing north to First St, smaller gabled sacristy ell at left rear toward Wardwell, outset crenellated entrance tower at left front, half-hexagonal apse at back of nave, pointed-arch openings, large diamond-paned amber tripartite facade window, rectangular double doors in fictive lancet frame, round-headed nave/sacristy lights in pointed frames. 1962 Ashton House addition right side visually separable (not in chosen footprint). Photo 1 from northwest viewed (dark shingles, crenellated tower, sacristy ell left).
MATCH: Chosen 0d17add7 point-in-footprint (true dist 0.0m recomputed), area 132.1m2, ell outline matching nave+sacristy; nearest other 804484eb 200.7m2 9.7m south rejected (separate building across). Original score/distM not trusted (offset bug).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east,
v 90deg CCW; X(f)/Y(f) are fractions across footprint u/v bounds (rooted in outline).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80001327"; NAME="St. Mary's Episcopal Church"; GERS="0d17add7-57c7-4766-a25e-178e2759448b"
ANG=0; EAVE=4.4; TOTAL=7.0
WALL=[0.36, 0.28, 0.22, 1]; ROOF=[0.3, 0.26, 0.23, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="shingle"
ANCHOR=(-116.4977935,43.874046333)
FOOTPRINTS=[
 {'gersId': '0d17add7-57c7-4766-a25e-178e2759448b', 'version': 2, 'outline': [[-116.497701, 43.874059], [-116.497794, 43.874059], [-116.497795, 43.874088], [-116.497886, 43.874087], [-116.497885, 43.873992], [-116.4977, 43.873993], [-116.497701, 43.874059]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000f08b4b55da1f5dc022e3512ae1ef454048895ddbdb1f5dc022e3512ae1ef454030478fdfdb1f5dc0bce9961de2ef4540b8c83d5ddd1f5dc0ec6d3315e2ef4540d00a0c59dd1f5dc09a7b48f8deef454007ce1951da1f5dc06af7ab00dfef4540f08b4b55da1f5dc022e3512ae1ef4540",-116.4977935,43.874046333)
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
    # Stage 5 fix: square crenellated tower volume (not slab), half-hex apse,
    # diamond tripartite facade window; ell footprint already fits.
    s.walls(X(.30),X(1),Y(0),Y(.72),0,EAVE)
    s.roof_gable(X(.30),X(1),Y(0),Y(.72),EAVE,6.95,axis='v',over=0.2)  # stage-6 steep gable, thin eave
    for xa,xb in ((.28,.42),(.88,1.02)): s.box(X(xa),X(xb),Y(.70),Y(.76),4.28,4.48,mat='trim')  # eave returns
    s.walls(X(0),X(.48),Y(.55),Y(1),0,3.8)
    s.roof_gable(X(0),X(.48),Y(.55),Y(1),3.8,5.7,axis='u',over=0.2)
    # entrance tower: 3.6x3.6 m square, proud of facade, crenellated all sides
    s.walls(X(.28),X(.52),Y(.58),Y(.92),0,5.6)
    # stage-6: SOLID tower cap (no hollow ring), small thick merlons on it
    s.box(X(.27),X(.53),Y(.57),Y(.93),5.6,5.78,mat='trim')
    s.box(X(.28),X(.52),Y(.58),Y(.92),5.78,6.34,mat='wall')  # solid cap near merlon tops
    for i in range(4):
        s.box(X(.285+i*.058),X(.325+i*.058),Y(.875),Y(.925),6.12,6.48,mat='wall')
        s.box(X(.285+i*.058),X(.325+i*.058),Y(.575),Y(.625),6.12,6.48,mat='wall')
        s.box(X(.275),X(.315),Y(.615+i*.075),Y(.66+i*.075),6.12,6.48,mat='wall')
        s.box(X(.485),X(.525),Y(.615+i*.075),Y(.66+i*.075),6.12,6.48,mat='wall')
    # half-hexagonal apse at back of nave with faceted cap
    s.prism([(X(.52),Y(0)),(X(.565),Y(-.085)),(X(.735),Y(-.085)),(X(.78),Y(0))],0,3.9,mat='wall',cap='roof')
    s.pyramid(X(.65),Y(-.03),X(.13)-X(0),Y(.075)-Y(0),3.9,4.8)
    # Stage 5 openings: regular pointed sash; tripartite diamond window
    for t in (.36,.5,.64): s.win(((X(.52),Y(.72)),(X(1),Y(.72))),t,.62,1.5,4.0,'gothic')
    s.win(((X(.52),Y(.72)),(X(1),Y(.72))),.5,.75,4.55,5.3,'disc')
    s.win(((X(.28),Y(.92)),(X(.52),Y(.92))),.5,1.4,0.35,3.3,'gothic')
    s.win(((X(.28),Y(.92)),(X(.52),Y(.92))),.5,.7,4.0,5.2,'gothic')
    s.win(((X(.52),Y(.58)),(X(.52),Y(.92))),.5,.7,1.8,3.8,'gothic')
    for t in (.22,.5,.78):
        s.win(((X(1),Y(0)),(X(1),Y(.72))),t,.8,1.5,3.6,'gothic')
        s.win(((X(.30),Y(0)),(X(.30),Y(.55))),t,.8,1.5,3.6,'gothic')
    for t in (.3,.65): s.win(((X(0),Y(1)),(X(.28),Y(1))),t,.8,1.3,3.1,'gothic')
    s.win(((X(.565),Y(-.085)),(X(.735),Y(-.085))),.5,.9,1.5,3.4,'gothic')
    s.band(X(.30),X(1),Y(0),Y(.72),0,0.5,mat='accent',off=0.06)
    s.steps(((X(.28),Y(.92)),(X(.52),Y(.92))),.5,w=2.0,top=0.45,n=3)
    s.column(X(.65),Y(.72),6.9,TOTAL,0.05,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 7.0m from nomination form, stated dimensions and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Bliss, F. T., House (82000345), E. 2nd and McKinley Sts., Emmett, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche1-4).
1909 one-and-a-half-story bungaloid-eclectic house, rectangular body long side/entrance and lateral ridge to street (north), rough-cut random-coursed stone first story, deeply flared shingled upper half-story with subsidiary front wall-dormer gable and side gables, low-pitched gables with raked eaves on figure-four brackets, exposed notched rafters, gabled entry porch slightly left of center crossing facade to sun porch ending in glassed polygonal gazebo at left front corner, stone porch supports, triple sash in gables, ABAB broad/narrow first-story window band, stone side/rear porches, two stone chimneys. Photo 1 from north viewed.
MATCH: REJECTED nearest 5440aab8 32.4m2 shed/garage 0.9m at NRHP point - too small for house (outbuildings noted in nomination). Chosen beb7d07e 150.1m2 true dist 18.4m west, L-outline house+rear wing, assumptive <=25m flagged; 715629df 300m2 20.7m north rejected (oversize, across 2nd St from SW-corner location). True distances recomputed; original score/distM not trusted.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east,
v 90deg CCW; X(f)/Y(f) are fractions across footprint u/v bounds (rooted in outline).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82000345"; NAME="Bliss, F. T., House"; GERS="beb7d07e-7d0f-4820-acb0-ab95958cdb93"
ANG=0; EAVE=3.6; TOTAL=6.4
WALL=[0.62, 0.55, 0.47, 1]; ROOF=[0.38, 0.33, 0.28, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="stone"
ANCHOR=(-116.496274167,43.873084667)
FOOTPRINTS=[
 {'gersId': 'beb7d07e-7d0f-4820-acb0-ab95958cdb93', 'version': 2, 'outline': [[-116.496256, 43.873075], [-116.496255, 43.873022], [-116.496197, 43.873023], [-116.496202, 43.873159], [-116.496369, 43.873156], [-116.496366, 43.873073], [-116.496256, 43.873075]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000679c86a8c21f5dc044faedebc0ef45407fde54a4c21f5dc02158552fbfef4540e4d70fb1c11f5dc0f2d3b837bfef45406d8d08c6c11f5dc0a29a92acc3ef4540e36f7b82c41f5dc031276893c3ef45402a36e675c41f5dc0a30227dbc0ef4540679c86a8c21f5dc044faedebc0ef4540",-116.496274167,43.873084667)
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
    # Stage 5 fix: stone first story vs flared shingled half-story split,
    # wall dormer, polygonal gazebo. Identity assumptive (18.4 m) - cap noted.
    s.walls(X(.04),X(.96),Y(.30),Y(.96),0,3.0,mat='wall')
    # flared shingle skirt (wider) then inset shingled half-story, dark roof mat
    s.walls(X(.01),X(.99),Y(.27),Y(.99),3.0,3.38,mat='roof')  # stage-6 thinner flare
    s.walls(X(.07),X(.93),Y(.33),Y(.93),3.38,4.3,mat='roof')
    s.band(X(.04),X(.96),Y(.30),Y(.96),2.86,3.04,mat='trim',off=0.1)  # stone/shingle split
    s.roof_gable(X(.04),X(.96),Y(.30),Y(.96),4.3,5.85,axis='u',over=0.3)  # low pitch, thin eave
    # subsidiary front wall-dormer gable, triple sash
    s.walls(X(.40),X(.60),Y(.88),Y(1.0),3.0,4.95,mat='roof')
    s.roof_gable(X(.40),X(.60),Y(.88),Y(1.0),4.95,5.6,axis='v',over=0.16)
    for t in (.24,.5,.76): s.win(((X(.40),Y(1.0)),(X(.60),Y(1.0))),t,.58,3.6,4.75)
    # side gable dormers
    s.dormer(X(.94),Y(.63),'E',4.0,w=1.5,h=1.2,depth=1.1)
    s.dormer(X(.06),Y(.63),'W',4.0,w=1.5,h=1.2,depth=1.1)
    # rear wing, lower
    s.walls(X(.62),X(1),Y(0),Y(.34),0,2.7)
    s.roof_shed_v(X(.62),X(1),Y(0),Y(.34),2.45,3.15,over=0.16)
    # glassed polygonal gazebo at left front corner + sun-porch link
    import math as _m
    gp=[(X(.11)+1.85*_m.cos(_m.radians(a)),Y(.93)+1.85*_m.sin(_m.radians(a))) for a in (0,60,120,180,240,300)]
    s.prism(gp,0,0.45,mat='wall',cap='trim')
    s.prism(gp,0.45,2.75,mat='accent',cap='roof')
    s.cone(X(.11),Y(.93),2.15,2.75,3.85,seg=6)
    s.walls(X(.20),X(.42),Y(.90),Y(.99),0,2.75,mat='accent')
    s.roof_shed_v(X(.20),X(.42),Y(.90),Y(.99),3.15,2.85,over=0.2)
    # gabled entry porch slightly left of center, stone supports
    s.walls(X(.42),X(.60),Y(.96),Y(1.02),0,2.9,sides='EW')
    s.roof_gable(X(.42),X(.60),Y(.94),Y(1.03),2.9,3.75,axis='v',over=0.17)
    s.column(X(.435),Y(1.01),0.45,2.9,0.17,mat='wall')
    s.column(X(.585),Y(1.01),0.45,2.9,0.17,mat='wall')
    # Stage 5 openings: ABAB broad/narrow band, regular elsewhere
    s.win(((X(.42),Y(.96)),(X(.60),Y(.96))),.5,1.2,0.45,2.75,'door')
    for t,w in ((.70,1.15),(.815,.6),(.915,1.0)): s.win(((X(0),Y(.96)),(X(1),Y(.96))),t,w,1.0,2.7)
    for t in (.28,.5,.72):
        s.win(((X(.04),Y(.30)),(X(.04),Y(.96))),t,.85,1.0,2.7)
        s.win(((X(.96),Y(.30)),(X(.96),Y(.96))),t,.85,1.0,2.7)
    for t in (.25,.55,.85): s.win(((X(.04),Y(.30)),(X(.96),Y(.30))),t,.85,1.0,2.7)
    for t in (.3,.55,.8): s.win(((X(.20),Y(.99)),(X(.42),Y(.99))),t,.8,0.9,2.5)
    s.chimney(X(.88),Y(.62),4.8,6.55,0.85,mat='wall')
    s.chimney(X(.16),Y(.45),4.7,6.25,0.8,mat='wall')
    s.brackets(((X(.01),Y(1.0)),(X(.99),Y(1.0))),4.3,n=11)
    s.brackets(((X(.01),Y(.26)),(X(.99),Y(.26))),4.3,n=11)
    s.steps(((X(.42),Y(1.02)),(X(.60),Y(1.02))),.5,w=2.2,top=0.5,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.4m from nomination form, stated dimensions and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

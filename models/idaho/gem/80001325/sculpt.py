#!/usr/bin/env python3
"""First Baptist Church of Emmett (80001325), 1st St. at Hayes Ave., Emmett, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche1-4).
1909-15 imposing red-brick church, stone/light-brick trim, faces south, rectangular body, flared hip-and-ridge roof front-to-back, broad hip-roofed half-hexagonal side bays, tall battlemented bell tower with main entry outset at left front corner (round-arched stained/louvered ranges, stone-coped merlins, corbeled courses), tall gabled pavilion with large round-arched stained-glass window outset at right front flanked by parapets, very tall basement with light-brick quoins and outset stone sill course, large round-arched stained windows in side bays under barrel caps. Photo 1 from southeast viewed.
MATCH: Chosen named 'Emmett First Baptist Church' fb3544f5 point-in-footprint (true dist 0.0m recomputed), area 616.9m2; parish building 471b565b 28m east rejected (separate), Sacred Heart a40fd006 24m south is 80001323. Original score/distM not trusted (offset bug).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east,
v 90deg CCW; X(f)/Y(f) are fractions across footprint u/v bounds (rooted in outline).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80001325"; NAME="First Baptist Church of Emmett"; GERS="fb3544f5-4712-45bc-b493-e86789a93364"
ANG=0; EAVE=7.9; TOTAL=11.5
WALL=[0.55, 0.26, 0.19, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-116.4984523,43.874910337)
FOOTPRINTS=[
 {'gersId': 'fb3544f5-4712-45bc-b493-e86789a93364', 'version': 1, 'outline': [[-116.498547, 43.8746918], [-116.4983852, 43.8746884], [-116.4983749, 43.8749408], [-116.4983283, 43.8749398], [-116.4983233, 43.8750615], [-116.4985591, 43.8750666], [-116.498564, 43.8749472], [-116.4985366, 43.8749466], [-116.498547, 43.8746918]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000003621ad31e81f5dc0298aa1e6f5ef4540deb3098be51f5dc064181ccaf5ef45406d29d65fe51f5dc0d1f7640ffeef4540f6ca619ce41f5dc0017c0107feef45406d156987e41f5dc08e3ee60302f04540e2676d64e81f5dc03469ae2e02f04540a1bdfa78e81f5dc007dd1445feef4540fa360e06e81f5dc08a5f0c40feef45403621ad31e81f5dc0298aa1e6f5ef4540",-116.4984523,43.874910337)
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
    # Stage 5 fix: body shortened from 41.8 m bounds to ~17x24 m historic block
    # inset in named footprint; north remainder demoted as lower addition.
    s.walls(X(.06),X(.94),Y(.08),Y(.66),0,EAVE)
    s.roof_hip(X(.06),X(.94),Y(.08),Y(.66),EAVE,10.1,4.2,over=0.26)  # stage-6 steeper, thin eave
    s.walls(X(.10),X(.90),Y(.66),Y(.97),0,3.4)  # stage-6 north remainder demoted
    s.roof_shed_v(X(.10),X(.90),Y(.66),Y(.97),3.75,3.35,over=0.14)
    # tall square battlemented tower, left front, corbelled courses
    s.walls(X(.04),X(.33),Y(0),Y(.135),0,10.7)
    s.band(X(.04),X(.33),Y(0),Y(.135),7.0,7.35,mat='trim',off=0.12)
    s.band(X(.04),X(.33),Y(0),Y(.135),9.7,10.05,mat='trim',off=0.14)
    s.box(X(.025),X(.345),Y(-.012),Y(.147),10.7,11.0,mat='trim')
    s.box(X(.05),X(.32),Y(.01),Y(.125),11.0,11.36,mat='roof')  # solid cap, shallow merlon ring
    for i in range(5):
        s.box(X(.04+i*.062),X(.082+i*.062),Y(-.012),Y(.018),11.0,TOTAL,mat='wall')
        s.box(X(.04+i*.062),X(.082+i*.062),Y(.117),Y(.147),11.0,TOTAL,mat='wall')
    for i in range(3):
        s.box(X(.025),X(.055),Y(.02+i*.045),Y(.048+i*.045),11.0,TOTAL,mat='wall')
        s.box(X(.315),X(.345),Y(.02+i*.045),Y(.048+i*.045),11.0,TOTAL,mat='wall')
    # right gabled pavilion with parapets
    s.walls(X(.58),X(.94),Y(0),Y(.14),0,8.2)
    s.roof_gable(X(.58),X(.94),Y(0),Y(.14),8.2,10.0,axis='v',over=0.22)
    s.box(X(.545),X(.585),Y(-.01),Y(.15),7.6,8.9,mat='wall')
    s.box(X(.935),X(.975),Y(-.01),Y(.15),7.6,8.9,mat='wall')
    # half-hexagonal side bays, hip-capped, proud of both flanks
    # stage-6: true half-hexagonal bays (angled cheeks + flat face), full height
    s.prism([(X(.94),Y(.24)),(X(1.01),Y(.315)),(X(1.01),Y(.445)),(X(.94),Y(.52))],0,6.5,mat='wall',cap='roof')
    s.prism([(X(.06),Y(.52)),(X(-.01),Y(.445)),(X(-.01),Y(.315)),(X(.06),Y(.24))],0,6.5,mat='wall',cap='roof')
    s.pyramid(X(.975),Y(.38),X(.04)-X(0),Y(.10)-Y(0),6.5,7.45)
    s.pyramid(X(.025),Y(.38),X(.04)-X(0),Y(.10)-Y(0),6.5,7.45)
    # Stage 5 openings: regular sash (<=1.15 m, single mullion, no star)
    s.win(((X(.04),Y(0)),(X(.33),Y(0))),.5,1.5,1.7,4.1,'door')
    for z in ((5.1,6.8),(8.1,9.6)):
        for t in (.28,.72): s.win(((X(.04),Y(0)),(X(.33),Y(0))),t,.85,z[0],z[1],'arch')
        s.win(((X(.04),Y(0)),(X(.04),Y(.135))),.5,.85,z[0],z[1],'arch')
    s.win(((X(.58),Y(0)),(X(.94),Y(0))),.5,2.4,2.6,7.7,'arch')
    s.win(((X(1.01),Y(.315)),(X(1.01),Y(.445))),.5,1.15,2.6,6.1,'arch')
    s.win(((X(-.01),Y(.315)),(X(-.01),Y(.445))),.5,1.15,2.6,6.1,'arch')
    s.win(((X(.94),Y(.24)),(X(1.01),Y(.315))),.5,.8,2.6,5.8,'arch')
    s.win(((X(.06),Y(.52)),(X(-.01),Y(.445))),.5,.8,2.6,5.8,'arch')
    for t in (.16,.34,.78,.94):
        s.win(((X(.94),Y(.08)),(X(.94),Y(.66))),t,.9,2.8,5.6)
        s.win(((X(.06),Y(.08)),(X(.06),Y(.66))),t,.9,2.8,5.6)
    for t in (.35,.65): s.win(((X(.10),Y(.97)),(X(.90),Y(.97))),t,.95,1.2,2.8)
    for t in (.2,.4,.6,.8): s.win(((X(.06),Y(.08)),(X(.94),Y(.08))),t,.85,0.35,1.45)
    s.band(X(.06),X(.94),Y(.08),Y(.66),1.55,1.8,mat='trim',off=0.09)
    s.band(X(.06),X(.94),Y(.08),Y(.66),0,1.55,mat='accent',off=0.05)
    s.chimney(X(.72),Y(.45),8.4,10.0,0.85)
    s.steps(((X(.04),Y(0)),(X(.33),Y(0))),.5,w=2.6,top=1.65,n=6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 11.5m from nomination form, stated dimensions and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

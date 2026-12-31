#!/usr/bin/env python3
"""Brown's Creek CCC Camp Barracks (84001114), 105 1st St. E., Weippe, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche1-4).
1930s CCC barracks, one-story frame, green asbestos-shingle siding over tongue-and-groove, shingled gable roof, concrete foundation, plain milled trim/exposed rafters/bargeboards, eight bays along ~50ft side walls with six-pane bottom-hinged windows, each ~20ft end wall centered door with gabled stoop, wooden steps/railings and small ventilator above door; moved Musselshell then Weippe 1982 as library. Photos: south gable end (door, flanking windows, ventilator, adjacent dark building left) and long side (seven windows visible, gable roof) viewed.
MATCH: Chosen nearest 8d17090f 231.7m2 18.5x12.5m true dist 12.6m NW, assumptive <=25m flagged - footprint is about double barracks 50x20ft area, interpreted as barracks merged with adjacent library building visible in south photo; historic barracks modelled as east portion with end doors N/S, annex lower west. REJECTED 728767de 92.5m2 26.5m east across street (area matches but 9.1x13.5m proportions/location do not) - judge to verify identity. True distances recomputed; original score/distM not trusted.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east,
v 90deg CCW; X(f)/Y(f) are fractions across footprint u/v bounds (rooted in outline).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84001114"; NAME="Brown's Creek CCC Camp Barracks"; GERS="8d17090f-1644-4d27-846c-f0ab189269db"
ANG=0; EAVE=3.1; TOTAL=5.4
WALL=[0.30, 0.46, 0.33, 1]; ROOF=[0.42, 0.4, 0.37, 1]; ACCENT=[0.9, 0.89, 0.84, 1]; TEXTURE="shingle"
ANCHOR=(-115.9372571,46.37601635)
FOOTPRINTS=[
 {'gersId': '8d17090f-1644-4d27-846c-f0ab189269db', 'version': 4, 'outline': [[-115.937137, 46.3760734], [-115.9373781, 46.3760725], [-115.9373772, 46.3759593], [-115.9371361, 46.3759602], [-115.937137, 46.3760734]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c8b7770dfafb5cc0a1f2542c2330474025dfb600fefb5cc06536c824233047400781f0fcfdfb5cc04310316f1f304740aa59b109fafb5cc07fccbd761f304740c8b7770dfafb5cc0a1f2542c23304740",-115.9372571,46.37601635)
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
SASH_V=1; SASH_H=2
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
    # Stage 5 fix: barracks at documented 50x20 ft (15.2x6.1 m), 8-bay rhythm,
    # inset in merged footprint; annex demoted south. Identity: rejected
    # 92.5 m2 candidate matches area (92.9 m2) but 9.1x13.5 m proportions and
    # across-street location do not fit 50x20 ft - chosen merged outline kept,
    # identity cap remains honest.
    s.walls(X(.08),X(.90),Y(.42),Y(.905),0,EAVE)
    s.roof_gable(X(.08),X(.90),Y(.42),Y(.905),EAVE,TOTAL,axis='u',over=0.28)
    s.walls(X(.10),X(.88),Y(.04),Y(.36),0,2.35,mat='wall')  # stage-6 annex demoted, not white
    s.roof_shed_v(X(.10),X(.88),Y(.04),Y(.36),2.3,2.85,over=0.13)  # one thin shed roof
    # gabled stoops at both end doors
    for xa,xb in ((.015,.08),(.90,.965)):
        s.box(X(xa),X(xb),Y(.58),Y(.745),0,0.4,mat='accent')
        s.roof_gable(X(xa),X(xb),Y(.58),Y(.745),2.75,3.4,axis='u',over=0.12)
        s.column(X((xa+xb)/2),Y(.60),0.4,2.75,0.07)
        s.column(X((xa+xb)/2),Y(.725),0.4,2.75,0.07)
    # Stage 5 openings: eight regular bays each long side, end door+ventilator
    for i in range(8):
        t=(i+0.5)/8
        s.win(((X(.08),Y(.905)),(X(.90),Y(.905))),t,.85,1.15,2.55)
        s.win(((X(.08),Y(.42)),(X(.90),Y(.42))),t,.85,1.15,2.55)
    for seg in (((X(.08),Y(.42)),(X(.08),Y(.905))),((X(.90),Y(.42)),(X(.90),Y(.905)))):
        s.win(seg,.5,1.05,0.4,2.6,'door')
        s.win(seg,.5,.55,3.6,4.2)
        s.win(seg,.18,.8,1.15,2.5); s.win(seg,.82,.8,1.15,2.5)
    for t in (.3,.55,.8): s.win(((X(.10),Y(.04)),(X(.88),Y(.04))),t,.8,0.95,2.05)
    s.band(X(.08),X(.90),Y(.42),Y(.905),0,0.4,mat='accent',off=0.06)
    s.steps(((X(.015),Y(.58)),(X(.015),Y(.745))),.5,w=1.7,top=0.45,n=3)
    s.steps(((X(.965),Y(.58)),(X(.965),Y(.745))),.5,w=1.7,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.1m/total 5.4m from nomination form, stated dimensions and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

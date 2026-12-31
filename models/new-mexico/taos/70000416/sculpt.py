#!/usr/bin/env python3
"""San Francisco de Assisi Mission Church (70000416), The Plaza, Ranchos de Taos.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. San Francisco de Assisi, Ranchos de Taos (c.1772/1816): white-stuccoed adobe church 120ft long, exceptionally massive walls, east front with twin bell towers, wide buttresses full width of towers flanking arched entrance portal with double paneled doors, single choir window in east facade, beehive-curved buttresses at transept corners, wide buttress against west apse, one large window each nave side wall, clerestory over nave roof, forecourt with thick adobe walls. Photos viewed: east front twin towers, north side.
MATCH: REASSIGNED within candidates: top candidate score120 is named 'Ranchos De Taos Post Office' - rejected as wrong building despite point-in-footprint (NRHP point/polygon covers plaza block). Chosen candidate 2 score39.4 named 'San Francisco De Asissi Church', area440m2, bbox c.33x31m consistent with 120ft church + transepts; dist74.2m reflects NRHP point at plaza/post-office side, not church. Same GERS is top candidate for Ranchos de Taos Plaza district 78001830 (district, not sculpted) - no duplicate sculpt.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 24.54m at 221.8deg, v 36.12m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="70000416"; NAME='San Francisco de Assisi Mission Church'; GERS="33a73759-fef8-4cda-b4d8-b695362f92b0"
ANG=221.80; EAVE=9.0; TOTAL=13.5; W=24.54; D=36.12; CU=2.15; CV=2.48
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.96, 0.94, 0.9, 1]; ROOF=[0.52, 0.47, 0.41, 1]; ACCENT=[0.22, 0.16, 0.11, 1]; TEXTURE="stucco"
ANCHOR=(-105.60841538, 36.3584628)
FOOTPRINTS=[
 {'gersId': '33a73759-fef8-4cda-b4d8-b695362f92b0', 'version': 2, 'outline': [[-105.6085275, 36.3585374], [-105.60851, 36.3585189], [-105.6086197, 36.3584678], [-105.6085694, 36.3584068], [-105.6084685, 36.3584522], [-105.6083553, 36.358332], [-105.608327, 36.3583493], [-105.6082893, 36.3583092], [-105.608252, 36.358332], [-105.608283, 36.3583649], [-105.6082559, 36.3583815], [-105.6083718, 36.3585047], [-105.60834, 36.358524], [-105.6083899, 36.358577], [-105.6084355, 36.3585492], [-105.608454, 36.3585688], [-105.6084916, 36.3585907], [-105.6085365, 36.358564], [-105.6085275, 36.3585374]]},
]
PTS_UV=[(2.00,-12.85), (2.19,-10.28), (13.29,-12.62), (14.42,-4.59), (4.33,-2.30), (5.62,14.37), (2.46,14.63), (2.89,20.19), (-1.28,20.54), (-1.63,15.98), (-4.67,16.23), (-6.00,-0.85), (-9.55,-0.54), (-10.12,-7.89), (-5.02,-8.32), (-5.23,-11.04), (-4.33,-15.09), (0.64,-15.58)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000013000000ddcd531df2665ac04ab2b38de42d42407e52edd3f1665ac0bb3f83f2e32d4240e3cc0aa0f3665ac0a4d5da45e22d42402a9611cdf2665ac0fe542646e02d42405b09dd25f1665ac0f216fec2e12d42404a76114bef665ac01d8eaed2dd2d424086915ed4ee665ac0b205ce63de2d42406e803e36ee665ac08fed6b13dd2d424080eecb99ed665ac01d8eaed2dd2d42409eedd11bee665ac064c4aae6de2d4240578627aaed665ac0e7feea71df2d4240c1334690ef665ac02cfb647be32d42405036e50aef665ac0626a4b1de42d4240dfed30dcef665ac0840ce4d9e52d42406d8e739bf0665ac0e400b0f0e42d4240b4c70be9f0665ac0d8ae1a95e52d42400179c086f1665ac02b93d04ce62d4240077b1343f2665ac0f0c2d66ce52d4240ddcd531df2665ac04ab2b38de42d4240",ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    E=lambda i:(PTS_UV[i],PTS_UV[(i+1)%len(PTS_UV)])
    def wing(u0,u1,v0,v1,h,mat='wall',par=0.34):
        # solid wing + inset flat roof + parapet strips (not a roof slab)
        s.box(u0,u1,v0,v1,0,h,mat=mat)
        s.box(u0+0.18,u1-0.18,v0+0.18,v1-0.18,h,h+0.14,mat='roof')
        if par:
            s.box(u0,u1,v1-0.2,v1,h,h+par,mat=mat); s.box(u0,u1,v0,v0+0.2,h,h+par,mat=mat)
            s.box(u0,u0+0.2,v0,v1,h,h+par,mat=mat); s.box(u1-0.2,u1,v0,v1,h,h+par,mat=mat)
    def upper(u0,u1,v0,v1,h0,h1,mat='wall',par=0.3):
        s.box(u0,u1,v0,v1,h0,h1,mat=mat)
        s.box(u0+0.18,u1-0.18,v0+0.18,v1-0.18,h1,h1+0.14,mat='roof')
        if par:
            s.box(u0,u1,v1-0.2,v1,h1,h1+par,mat=mat); s.box(u0,u1,v0,v0+0.2,h1,h1+par,mat=mat)
            s.box(u0,u0+0.2,v0,v1,h1,h1+par,mat=mat); s.box(u1-0.2,u1,v0,v1,h1,h1+par,mat=mat)
    def portal(u0,u1,vface,vout,h=2.7):
        s.box(u0,u1,min(vface,vout),max(vface,vout),h,h+0.16,mat='roof')
        s.box(u0,u1,vout-0.14,vout+0.14,h-0.28,h,mat='accent')  # beam
        n=max(2,int((u1-u0)/2.6))
        for i in range(n+1): s.column(u0+(u1-u0)*i/n,vout,0,h-0.2,0.16)
    def portal_u(v0,v1,uface,uout,h=2.7):
        s.box(min(uface,uout),max(uface,uout),v0,v1,h,h+0.16,mat='roof')
        s.box(uout-0.14,uout+0.14,v0,v1,h-0.28,h,mat='accent')
        n=max(2,int((v1-v0)/2.6))
        for i in range(n+1): s.column(uout,v0+(v1-v0)*i/n,0,h-0.2,0.16)
    def segportal(i,off,h=2.65):
        a,b=E(i); dx,dy=b[0]-a[0],b[1]-a[1]; L=(dx*dx+dy*dy)**0.5
        nx,ny=dy/L,-dx/L
        mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2
        if (mx-CU)*nx+(my-CV)*ny<0: nx,ny=-nx,-ny
        n=max(3,int(L/2.6))
        for k in range(n+1):
            t=0.05+0.9*k/n; s.column(a[0]+dx*t+nx*off,a[1]+dy*t+ny*off,0,h-0.2,0.16)
        for k in range(n*2):
            t=0.05+0.9*(k+0.5)/(n*2); cx,cy=a[0]+dx*t+nx*off/2,a[1]+dy*t+ny*off/2
            s.box(cx-0.9,cx+0.9,cy-0.9,cy+0.9,h,h+0.15,mat='roof')
    def iwin(u,vface,w=1.0,h0=1.0,h1=2.6):
        # proud framed opening centred on the actual wing wall plane
        s.box(u-w/2-0.13,u+w/2+0.13,vface-0.06,vface+0.06,h0-0.1,h1+0.1,mat='trim')
        s.box(u-w/2,u+w/2,vface-0.09,vface+0.09,h0,h1,mat='accent')
        s.box(u-0.04,u+0.04,vface-0.11,vface+0.11,h0,h1,mat='trim')
        s.box(u-w/2,u+w/2,vface-0.11,vface+0.11,(h0+h1)/2-0.04,(h0+h1)/2+0.04,mat='trim')
    def idoor(u,vface,w=1.1,h=2.45):
        s.box(u-w/2-0.13,u+w/2+0.13,vface-0.06,vface+0.06,0,h+0.12,mat='trim')
        s.box(u-w/2,u+w/2,vface-0.09,vface+0.09,0.04,h,mat='accent')
        s.box(u-w*0.32,u+w*0.32,vface-0.11,vface+0.11,h-0.95,h-0.22,mat='trim')
    def iwin_u(v,uface,w=1.0,h0=1.0,h1=2.6):
        s.box(uface-0.06,uface+0.06,v-w/2-0.13,v+w/2+0.13,h0-0.1,h1+0.1,mat='trim')
        s.box(uface-0.09,uface+0.09,v-w/2,v+w/2,h0,h1,mat='accent')
        s.box(uface-0.11,uface+0.11,v-0.04,v+0.04,h0,h1,mat='trim')
        s.box(uface-0.11,uface+0.11,v-w/2,v+w/2,(h0+h1)/2-0.04,(h0+h1)/2+0.04,mat='trim')
    def idoor_u(v,uface,w=1.1,h=2.45):
        s.box(uface-0.06,uface+0.06,v-w/2-0.13,v+w/2+0.13,0,h+0.12,mat='trim')
        s.box(uface-0.09,uface+0.09,v-w/2,v+w/2,0.04,h,mat='accent')
        s.box(uface-0.11,uface+0.11,v-w*0.32,v+w*0.32,h-0.95,h-0.22,mat='trim')
    # Stage 6: bloated shell removed; nave/transept stepped down,
    # beehive buttresses tapered, forecourt low wall, sparse openings.
    wing(-4.6,4.6,-13.5,12,8.5)          # nave
    wing(-8.5,11.5,-12.8,-5,8.15)        # transept, demoted below nave
    upper(-3.6,3.6,-8,8,8.5,9.45)        # clerestory over nave
    for cx,cy in ((11.6,-6),(-8.6,-6),(0.2,-14.7)):  # beehive/apse buttresses, tapered
        s.cyl(cx,cy,2.4,0,5.2,mat='wall',seg=18)
        s.cyl(cx,cy,1.75,5.2,7.9,mat='wall',seg=18)
    for u0,u1 in ((-5.6,-1.8),(2.6,5.8)):        # twin bell towers
        s.box(u0,u1,11.6,15.9,0,12.3,mat='wall')
        s.box(u0-0.25,u1+0.25,11.4,16.1,12.3,12.85,mat='wall')
        s.win(((u0,15.9),(u1,15.9)),0.5,1.25,9.3,11.7,'arch')
        uc=(u0+u1)/2
        s.box(uc-0.08,uc+0.08,13.6,13.78,12.85,14.15,mat='accent')
        s.box(uc-0.5,uc+0.5,13.6,13.78,13.65,13.82,mat='accent')
    s.box(-1.7,2.5,14.6,16.2,0,8.8,mat='wall')   # entrance buttress mass between towers
    s.win(((-1.7,16.2),(2.5,16.2)),0.5,2.0,0.05,4.1,'arch')   # arched portal
    s.win(((-1.7,16.2),(2.5,16.2)),0.5,1.15,5.5,7.5,'rect')  # single choir window
    iwin_u(2,4.6,1.25,4.0,7.0); iwin_u(2,-4.6,1.25,4.0,7.0)  # one window per nave side
    s.seg((-5.6,17.6),(-1.9,17.9),0,1.35,'wall')  # forecourt adobe wall, gate gap
    s.seg((2.7,18.1),(6.0,17.7),0,1.35,'wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 13.5m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()

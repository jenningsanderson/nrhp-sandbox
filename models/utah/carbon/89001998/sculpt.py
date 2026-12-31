#!/usr/bin/env python3
"""US Post Office--Price Main (95 S. Carbon Ave., Price).
Evidence: One-story Price Main Post Office on raised basement, brick/steel, flat symmetrical west facade 5 bays: 3 round-arched central bays (entry + Palladian windows), single-bay wings, limestone pilasters/basement/water table/belt/cornice, slate hipped roof over front, flat tar rear. Photos pp.1-4 viewed.
MATCH: Top candidate point-in score 90, 782.7 m2 33.9x25.7 m. Confident (duplicate claim as Price Tavern 2nd candidate rejected there).
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="89001998"; NAME='US Post Office--Price Main'; GERS="9f21df6f-74e2-4084-a0b1-91fdd688637c"
ANG=0; EAVE=6.4; TOTAL=9.0
WALL=[0.6, 0.36, 0.28, 1]; ROOF=[0.3, 0.34, 0.4, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-110.81083761666667, 39.59837423333334)
FOOTPRINTS=[
 {'gersId': '9f21df6f-74e2-4084-a0b1-91fdd688637c', 'version': 3, 'outline': [[-110.8108177, 39.5984681], [-110.8110453, 39.598467], [-110.8110434, 39.5982359], [-110.8106503, 39.5982378], [-110.8106517, 39.5984187], [-110.8108173, 39.5984179], [-110.8108177, 39.5984681]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000002621ec6fe4b35bc081994a9a9acc4340c5c48b2ae8b35bc01c5e10919acc4340bfa89322e8b35bc085e574fe92cc434087bfcbb1e1b35bc0911d650e93cc434098fcaab7e1b35bc04de8e4fb98cc4340fca13e6ee4b35bc0a6eb2ef598cc43402621ec6fe4b35bc081994a9a9acc4340",-110.81083761666667,39.59837423333334)
T,_th=uv_transform(ANG)
# footprint bbox in local frame (metres, anchor origin)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,1.2,mat='trim')
    s.walls(U0,U1,V0,V1,1.2,6.4)
    s.roof_hip(U0,U0+13,V0,V1,6.4,9.0,5.5,over=0.4)  # slate hip over front (west)
    s.box(U0+12,U1,V0,V1,6.4,6.65,mat='roof')  # flat rear roof
    W((U0,V0),(U0,V1),[0.5],1.8,1.3,4.6,'arch')
    W((U0,V0),(U0,V1),[0.32,0.68],1.9,1.9,5.0,'arch')  # Palladian windows
    W((U0,V0),(U0,V1),[0.1,0.9],1.2,2.1,4.8)
    for t in (0.18,0.4,0.62,0.85):
     W((U0,V0),(U1,V0),[t],1.15,2.1,4.8); W((U0,V1),(U1,V1),[t],1.15,2.1,4.8)
    for t in (0.3,0.7): W((U1,V0),(U1,V1),[t],1.2,2.1,4.8)
    W((U1,V0),(U1,V1),[0.5],1.6,1.3,4.0,'door')
    s.steps(((U0,V0),(U0,V1)),0.5,w=3.0,top=1.2,n=6)
    s.band(U0,U1,V0,V1,5.95,6.4,mat='trim',off=0.14)  # limestone cornice
    s.band(U0,U1,V0,V1,1.2,1.6,mat='trim',off=0.09)
    for t in (0.02,0.22,0.78,0.98):
     v=V0+Dp*t; s.box(U0-0.15,U0+0.12,v-0.4,v+0.4,1.2,6.4,mat='trim')  # limestone pilasters
    # stage-5 fix: front hip/flat rear, Palladian arches, limestone trim
    s.roof_hip(U0-0.2,U0+13,V0,V1,6.45,9.15,5.2,over=0.35)
    s.walls(U0+12,U1,V0,V1,6.4,6.95,mat='wall')
    s.box(U0+12.3,U1-0.3,V0+0.3,V1-0.3,6.55,6.75,mat='roof')
    W((U0-0.06,V0),(U0-0.06,V1),[0.5],2.2,1.25,4.95,'arch')
    W((U0-0.06,V0),(U0-0.06,V1),[0.31,0.69],2.3,1.8,5.35,'arch')
    W((U0-0.06,V0),(U0-0.06,V1),[0.09,0.91],1.45,2.0,5.0,'arch')
    for t in (0.02,0.2,0.8,0.98):
     v=V0+Dp*t; s.box(U0-0.28,U0+0.08,v-0.48,v+0.48,1.2,6.45,mat='trim')
    s.band(U0,U1,V0,V1,5.9,6.45,mat='trim',off=0.17)
    s.band(U0,U1,V0,V1,3.55,3.85,mat='trim',off=0.1)
    s.band(U0,U1,V0,V1,1.15,1.65,mat='trim',off=0.12)
    s.steps(((U0,V0),(U0,V1)),0.5,w=3.6,top=1.2,n=7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave/parapet 6.4, slate hip top 9.0 m from photos; Overture height 4.25 m ML low.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

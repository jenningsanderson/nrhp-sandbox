#!/usr/bin/env python3
"""Ocilla Public School (04001186), 4th and Alder Sts., Ocilla.
Evidence: NPS nomination Section 7 + Photos PDF (cache-ga5). 1934-36 Ocilla Public School: one-story U-shaped Colonial Revival, stucco with brick quoins, three-part facade dominated by auditorium with metal side-gable roof, ornate arched entrances/windows, smaller side-gable entrance pavilions to classroom wings with banks of sash, courtyard open north later closed c.1960 by International Style cafeteria/classroom building (flat roofs, breezeways). Photos 1-2 viewed. U wings modelled; c.1960 north block simplified as low link.
MATCH: Score90 point-in-footprint area2532 U-shaped outline. GERS 2e7ec3d1-3673-49e1-98fd-614cfac70f88 v2 score 90.0 dist 0.0m area 2532.0m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 88.7deg, front at +v (inferred street side; openings on all elevations).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="04001186"; NAME='Ocilla Public School'; GERS="2e7ec3d1-3673-49e1-98fd-614cfac70f88"
ANG=88.7; EAVE=4.6; TOTAL=8.4
U0,U1,V0,V1=-25,25,-20,20
WALL=[0.86, 0.82, 0.72, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.5, 0.28, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-83.25375840,31.59492160)
FOOTPRINTS=[{'gersId': '2e7ec3d1-3673-49e1-98fd-614cfac70f88', 'version': 2, 'outline': [[-83.25346, 31.594636], [-83.253445, 31.595219], [-83.253636, 31.595223], [-83.253648, 31.594805], [-83.253814, 31.594808], [-83.253803, 31.595226], [-83.253991, 31.59523], [-83.254005, 31.594714], [-83.25389, 31.594711], [-83.253892, 31.594644], [-83.25346, 31.594636]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000007b64ab038d054c036069d103a983f406c95607138d054c034f5ba4560983f40a6457d923bd054c0b7d3d68860983f40882cd2c43bd054c04e7ff62345983f401651137d3ed054c030664b5645983f401c28f04e3ed054c099ba2bbb60983f409d9e776341d054c01c9947fe60983f405001309e41d054c02d793c2d3f983f4003b2d7bb3fd054c04b92e7fa3e983f40d32d3bc43fd054c03bc3d4963a983f4007b64ab038d054c036069d103a983f40",-83.25375840,31.59492160)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-25,25,-20,-11,0,EAVE)
    s.walls(-25,-16,-11,20,0,EAVE); s.walls(16,25,-11,20,0,EAVE)
    s.walls(-16,16,17,20,0,3.6)
    s.roof_gable(-9,9,-21,-10,EAVE+1.2,TOTAL,axis='u',over=0.4)
    s.roof_gable(-25,-16,-11,20,EAVE,6.4,axis='v',over=0.4); s.roof_gable(16,25,-11,20,EAVE,6.4,axis='v',over=0.4)
    s.roof_gable(-25,-9,-20,-11,EAVE,6.2,axis='u',over=0.4); s.roof_gable(9,25,-20,-11,EAVE,6.2,axis='u',over=0.4)
    # Stage 5 fix: facade reads at scale -- tall arched auditorium openings,
    # ornate arched entrances, banks of sash on both classroom wings.
    for u in (-21,-17.5,-6.5,6.5,17.5,21):
        s.win(((-25,-20),(25,-20)),(u+25)/50,1.9,0.95,4.15,'arch')
    for u in (-4.2,4.2):
        s.win(((-25,-20),(25,-20)),(u+25)/50,1.7,1.1,5.5,'arch')
    s.win(((-25,-20),(25,-20)),0.5,3.1,0.15,4.35,'arch')
    for v in range(-7,19,3):
        for seg in (((-25,-11),(-25,20)),((25,20),(25,-11)),
                    ((-16,20),(-16,-11)),((16,-11),(16,20))):
            s.win(seg,(v+11)/31,1.65,1.0,3.95)
    for u in (-25,-16,16,25):
        for v in (-20,20): s.box(u-0.45,u+0.45,v-0.45,v+0.45,0,EAVE,mat='accent')
    for u in (-14,14):
        s.box(u-2.5,u+2.5,-21.4,-19.8,0,5.35,mat='wall')
        s.roof_gable(u-2.5,u+2.5,-21.4,-19.6,5.35,6.7,axis='v',over=0.3)
        s.win(((u-2.5,-21.4),(u+2.5,-21.4)),0.5,2.3,0.15,4.15,'arch')
        for du in (-2.5,2.5):
            for h in (0.3,1.7,3.1):
                s.box(u+du-0.42,u+du+0.42,-21.55,-20.9,h,h+0.95,mat='accent')
    for u in (-9,9):
        for h in (0.3,1.7,3.1):
            s.box(u-0.42,u+0.42,-20.45,-19.95,h,h+0.95,mat='accent')
    s.win(((-9,-20),(9,-20)),0.5,1.25,5.15,6.35,'disc')
    s.steps(((-25,-20),(25,-20)),0.5,w=4.0,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 8.4m from nomination form, photo proportion and footprint scale; Overture height 4.376407623291016 noted not blindly used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""El Paso and Southwestern Railroad Passenger Depot--Douglas (86000792), Fourteenth St. and H Ave., Douglas.
Evidence read/viewed: 1913 Beaux Arts depot: central 2-story block 59x112ft, open porticos 52x57ft at each end with 3-arch arcades (nine elliptical arches each), beige brick + terra cotta, truncated hip clay-tile roof around flat centre with large hemispherical dome/skylight, entablature and capped parapet. Photos 1-3 viewed. Now Douglas Police Department (Overture name).
MATCH: Score 35.7 dist 4.3m area 1097.7m2, 68.2x16.1m; name is later use of same building. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 68.2m at -155.6deg, v depth 16.1m, modelled block offset (-9.3,-2.7) within footprint; openings sit on modelled walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86000792"; NAME='El Paso and Southwestern Railroad Passenger Depot--Douglas'; GERS="d2509302-17f6-4896-946d-2be2b1b777a3"
ANG=-155.6; EAVE=8.0; TOTAL=11.2; W=68.2; D=16.1; OX=-9.3; OY=-2.7
WALL=[0.84, 0.76, 0.64, 1]; ROOF=[0.66, 0.36, 0.25, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-109.55658853,31.34926483)
FOOTPRINTS=[
 {'gersId': 'd2509302-17f6-4896-946d-2be2b1b777a3', 'version': 2, 'outline': [[-109.5567432, 31.349151], [-109.5561494, 31.3493832], [-109.5562203, 31.3495155], [-109.556873, 31.3492603], [-109.5568021, 31.349128], [-109.5567432, 31.349151]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000060000004e113baea1635bc09e5dbef561593f40292ca7f397635bc096c5692d71593f40c477071d99635bc0f1f109d979593f40a0c1a6cea3635bc0894a7e1f69593f40067646a5a2635bc02e1ede7360593f404e113baea1635bc09e5dbef561593f40",-109.55658853,31.34926483)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+OX,D2+OY),(W2+OX,D2+OY)); Bk=((W2+OX,-D2+OY),(-W2+OX,-D2+OY))
Lf=((-W2+OX,-D2+OY),(-W2+OX,D2+OY)); Rt=((W2+OX,D2+OY),(W2+OX,-D2+OY))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(OX-17,OX+17,-D2+OY,D2+OY,0,EAVE)
    s.roof_hip(OX-17,OX+17,-D2+OY,D2+OY,EAVE,TOTAL,5.5,over=0.45)
    for cu in (OX-25.5,OX+25.5):
        s.walls(cu-8.5,cu+8.5,-D2+OY,D2+OY,0,5.4)
        s.box(cu-8.5,cu+8.5,-D2+OY,D2+OY,5.4,5.85,mat='trim')
    # Stage 2: openings/features on modelled walls
    CF=((OX-17,D2+OY),(OX+17,D2+OY))
    for t in (0.1,0.24,0.38,0.62,0.76,0.9):
        s.win(CF,t,1.35,0.8,3.9,'arch'); s.win(CF,t,1.15,4.9,7.2)
    s.win(CF,0.5,1.9,0.25,3.9,'arch')
    CB=((OX+17,-D2+OY),(OX-17,-D2+OY))
    for t in (0.14,0.32,0.5,0.68,0.86):
        s.win(CB,t,1.35,0.8,3.9,'arch'); s.win(CB,t,1.15,4.9,7.2)
    for cu in (OX-25.5,OX+25.5):
        for seg in (((cu-8.5,D2+OY),(cu+8.5,D2+OY)),((cu+8.5,-D2+OY),(cu-8.5,-D2+OY))):
            for t in (0.18,0.5,0.82): s.win(seg,t,2.5,0.25,4.5,'arch')
    # Stage 3: materials/refinement (porches attached, documented features only)
    # central dome on flat roof centre + entablature bands
    s.cyl(OX,OY,4.6,TOTAL-0.7,TOTAL+0.7,mat='trim',seg=18)
    s.cone(OX,OY,4.9,TOTAL+0.7,TOTAL+3.1,mat='roof',seg=18)
    s.band(OX-17,OX+17,-D2+OY,D2+OY,EAVE-0.65,EAVE+0.15,mat='trim',off=0.14)
    for cu in (OX-25.5,OX+25.5):
        s.band(cu-8.5,cu+8.5,-D2+OY,D2+OY,4.95,5.45,mat='trim',off=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 11.2m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

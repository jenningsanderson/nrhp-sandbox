#!/usr/bin/env python3
"""Union High School (99001665), 3455 W. 72nd Ave., Westminster, Colorado.
Evidence: Section7: 1929+1939 2-story Art Deco blonde wire-cut brick, dark brown accent coping/sills/belts, diamond diapering parapet, symmetrical south facade central entry bay pilasters stepped parapet, inside bays paired windows outside bays 5 windows/floor, L plan 210x115ft.
MATCH: score90 point-in; 60.3x30.1m vs text 64x35m L-plan.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.2deg, W=60.3m D=30.1m centred CU=4.24 CV=-1.65 (footprint extents); front facade S side.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="99001665"; NAME='Union High School'; GERS="ba078ed6-c728-4c6e-a498-fad30b71f24f"
ANG=0.2; EAVE=8.4; TOTAL=9.4; W=60.3; D=30.1; CU=4.24; CV=-1.65
WALL=[0.8, 0.68, 0.5, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.42, 0.3, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-105.03277028333333,39.82763668333333)
FOOTPRINTS=[
 {'gersId': 'ba078ed6-c728-4c6e-a498-fad30b71f24f', 'version': 2, 'outline': [[-105.0323675, 39.827487], [-105.0323685, 39.8276678], [-105.0328696, 39.8276662], [-105.0328701, 39.8277575], [-105.0330738, 39.8277569], [-105.0330722, 39.8274847], [-105.0323675, 39.827487]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000037d224f12425ac0bd6e1118ebe94340eb3a545312425ac0e479ba04f1e94340164218891a425ac097804ef7f0e943400a21318b1a425ac065c22ff5f3e94340af5692e11d425ac0e84427f0f3e94340095adcda1d425ac05e38c604ebe94340037d224f12425ac0bd6e1118ebe94340",-105.03277028333333,39.82763668333333)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+CU,-D2+CV),(W2+CU,-D2+CV)); Bk=((W2+CU,D2+CV),(-W2+CU,D2+CV)); Lf=((-W2+CU,D2+CV),(-W2+CU,-D2+CV)); Rt=((W2+CU,-D2+CV),(W2+CU,D2+CV))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.box(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.15,EAVE,mat='roof')
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.55,EAVE,mat='trim',off=0.12)

    # STAGE2 openings/features
    s.win(F,0.62,2.6,0.3,4.0,'arch'); s.win(F,0.62,2.2,4.9,7.5)
    for t in (0.14,0.24,0.34,0.44,0.52,0.72,0.8,0.88,0.95):
        s.win(F,t,1.5,1.4,3.9); s.win(F,t,1.5,5.0,7.5)
    for seg in (Lf,Rt):
        for t in (0.25,0.5,0.75):
            s.win(seg,t,1.6,1.4,3.9); s.win(seg,t,1.6,5.0,7.5)
    for t in (0.15,0.35,0.55,0.75,0.9):
        s.win(Bk,t,1.6,1.4,3.9); s.win(Bk,t,1.6,5.0,7.5)
    # STAGE3 materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,7.8,8.4,mat='accent',off=0.13)
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,4.35,4.65,mat='accent',off=0.09)
    for u in (CU+4.2,CU+10.6):
        s.box(u-0.7,u+0.7,CV-D2-0.45,CV-D2+0.2,0,9.8,mat='wall')
        s.box(u-0.9,u+0.9,CV-D2-0.5,CV-D2+0.25,9.8,10.15,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.4m/total 9.4m parapet; Overture 5.86m low.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

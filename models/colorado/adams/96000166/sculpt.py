#!/usr/bin/env python3
"""Gregory, William J., House (96000166), 8140 Lowell Blvd., Westminster, Colorado.
Evidence: Section7+Photos: 2.5-story Dutch Colonial Revival red/dark brick Flemish bond, side gambrel flared boxed eaves, central 2-story shed dormer bands of 3 sash, south broad porch brick piers/balustrade, AD 1910 panels west, chimney.
MATCH: score55.2 name dist1.1 margin49.2; 12.4x11.0m.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -0.2deg, W=12.4m D=11.0m centred CU=-0.0 CV=-0.0 (footprint extents); front facade S side.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="96000166"; NAME='Gregory, William J., House'; GERS="29c36b98-bdfd-4764-9f1b-1365c4a0fbb3"
ANG=-0.2; EAVE=5.6; TOTAL=9.8; W=12.4; D=11.0; CU=-0.0; CV=-0.0
WALL=[0.55, 0.32, 0.27, 1]; ROOF=[0.36, 0.32, 0.3, 1]; ACCENT=[0.9, 0.87, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-105.03406315,39.8443431)
FOOTPRINTS=[
 {'gersId': '29c36b98-bdfd-4764-9f1b-1365c4a0fbb3', 'version': 2, 'outline': [[-105.0341354, 39.8443929], [-105.0341357, 39.8442936], [-105.0339909, 39.8442933], [-105.0339906, 39.8443926], [-105.0341354, 39.8443929]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b2a83e462f425ac0c03c091115ec434011c880472f425ac06e1c0cd011ec434025f72ae82c425ac0afdd87cd11ec4340c5d7e8e62c425ac001fe840e15ec4340b2a83e462f425ac0c03c091115ec4340",-105.03406315,39.8443431)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+CU,-D2+CV),(W2+CU,-D2+CV)); Bk=((W2+CU,D2+CV),(-W2+CU,D2+CV)); Lf=((-W2+CU,D2+CV),(-W2+CU,-D2+CV)); Rt=((W2+CU,-D2+CV),(W2+CU,D2+CV))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.45)
    s.box(CU-W2,CU+W2,CV-D2-0.7,CV-D2+1.8,5.0,5.75,mat='roof')
    s.box(CU-W2,CU+W2,CV+D2-1.8,CV+D2+0.7,5.0,5.75,mat='roof')
    # STAGE2 openings/features
    for t in (0.2,0.8):
        s.win(F,t,1.2,1.2,3.4); s.win(F,t,1.2,4.0,5.4)
    s.win(F,0.5,1.4,0.5,3.2,'door')
    for seg in (Lf,Rt):
        for t in (0.3,0.7):
            s.win(seg,t,1.1,1.3,3.4); s.win(seg,t,1.1,4.1,5.9)
    for t in (0.3,0.7):
        s.win(Bk,t,1.1,1.3,3.4); s.win(Bk,t,1.1,4.1,5.9)
    # STAGE3 materials/refinement
    s.box(CU-2.7,CU+2.7,CV-D2-0.25,CV-D2+2.6,5.4,8.5,mat='wall')
    s.roof_shed_v(CU-2.7,CU+2.7,CV-D2-0.25,CV-D2+2.6,8.5,9.1,over=0.2)
    for u in (CU-1.7,CU,CU+1.7):
        s.box(u-0.55,u+0.55,CV-D2-0.42,CV-D2-0.2,6.0,7.3,mat='accent')
        s.box(u-0.55,u+0.55,CV-D2-0.42,CV-D2-0.2,7.45,8.35,mat='accent')
    s.box(CU-W2+0.6,CU+W2-0.6,CV-D2-2.3,CV-D2,0.35,0.6,mat='trim')
    s.box(CU-W2+0.6,CU+W2-0.6,CV-D2-2.3,CV-D2-2.0,0.6,1.5,mat='wall')
    for u in (CU-W2+1.0,CU-2.2,CU+2.2,CU+W2-1.0):
        s.box(u-0.35,u+0.35,CV-D2-2.25,CV-D2-1.85,0.6,3.9,mat='wall')
    s.chimney(CU+3.4,CV+1.5,8.2,10.6,0.85)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6m/total 9.8m 2.5-story gambrel photo proportion; Overture 3.87m is eave artefact.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Brighton High School (97001665), 830 E. Bridge St., Brighton, Colorado.
Evidence: Section7+Photos: 2-story flat-roof red brick Byzantine Revival, blonde brick/terra cotta, N-S classroom wings E/W gym centre auditorium projecting north, 3 north entrances terra cotta, parapet dog-tooth, window bays of 4-5, NE chimney.
MATCH: score90 point-in merged school complex 2618m2; main block modelled within.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.0deg, W=54.0m D=42.0m centred CU=0.0 CV=-2.0 (footprint extents); front facade N side.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="97001665"; NAME='Brighton High School'; GERS="dc2ad746-5c67-4b20-bb39-7110d579dd13"
ANG=0.0; EAVE=8.6; TOTAL=9.6; W=54.0; D=42.0; CU=0.0; CV=-2.0
WALL=[0.55, 0.3, 0.25, 1]; ROOF=[0.35, 0.32, 0.3, 1]; ACCENT=[0.82, 0.7, 0.55, 1]; TEXTURE="brick"
ANCHOR=(-104.81191502142858,39.98622366428572)
FOOTPRINTS=[
 {'gersId': 'dc2ad746-5c67-4b20-bb39-7110d579dd13', 'version': 2, 'outline': [[-104.8120211, 39.9864142], [-104.8122419, 39.9864122], [-104.8122369, 39.986082], [-104.8121069, 39.9860832], [-104.8121073, 39.9861127], [-104.8117969, 39.9861154], [-104.8117964, 39.9860802], [-104.8118193, 39.98608], [-104.8118164, 39.9858877], [-104.8115953, 39.9858896], [-104.8116032, 39.9864137], [-104.8118214, 39.9864118], [-104.8118238, 39.9865752], [-104.8120235, 39.9865734], [-104.8120211, 39.9864142]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f0000005d0a5927f8335ac0aea70cd242fe4340383c73c5fb335ac00db045c142fe4340af867ab0fb335ac04f965aef37fe4340c816388ff9335ac049916bf937fe4340f195e590f9335ac0cb55e2f038fe4340a11ffc7af4335ac07e8a880739fe4340ad40e378f4335ac0d81d41e037fe4340bef0efd8f4335ac0ae9e93de37fe4340d016c6ccf4335ac0ab83729131fe434096c5692df1335ac0b7bb62a131fe43400d558c4ef1335ac0c6e9dacd42fe434059ccbee1f4335ac0bab1eabd42fe434053c7cfebf4335ac0b7859d1848fe434057056a31f8335ac0400d840948fe43405d0a5927f8335ac0aea70cd242fe4340",-104.81191502142858,39.98622366428572)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2+CU,D2+CV),(-W2+CU,D2+CV)); Bk=((-W2+CU,-D2+CV),(W2+CU,-D2+CV)); Lf=((W2+CU,-D2+CV),(W2+CU,D2+CV)); Rt=((-W2+CU,D2+CV),(-W2+CU,-D2+CV))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.box(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.15,EAVE,mat='roof')
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.55,EAVE,mat='trim',off=0.12)
    s.walls(CU-9,CU+9,CV+D2,CV+D2+9,0,8.0)
    s.roof_gable(CU-9,CU+9,CV+D2,CV+D2+9,8.0,10.4,axis='v',over=0.4)
    # STAGE2 openings/features
    for i in range(10):
        t=0.07+i*0.095
        s.win(F,t,2.6,1.4,3.9); s.win(F,t,2.6,5.0,7.6)
        s.win(Bk,t,2.6,1.4,3.9); s.win(Bk,t,2.6,5.0,7.6)
    for seg in (Lf,Rt):
        for i in range(6):
            t=0.1+i*0.16
            s.win(seg,t,2.4,1.4,3.9); s.win(seg,t,2.4,5.0,7.6)
    s.win(F,0.5,3.2,0.3,4.2,'arch')
    # STAGE3 materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,1.25,mat='trim',off=0.1)
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,7.65,8.05,mat='trim',off=0.12)
    s.chimney(CU+W2-6,CV+D2-6,8.6,12.2,1.7)
    for u in (CU-18,CU+18):
        s.box(u-1.8,u+1.8,CV+D2,CV+D2+0.5,0,5.2,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6m/total 9.6m parapet; Overture 7.54m low for 2-story school.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

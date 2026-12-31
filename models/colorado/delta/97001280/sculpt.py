#!/usr/bin/env python3
"""Stolte House (97001280), 1812 CO 65, Cedaredge, Colorado.
Evidence: Section7+Photos: 1911 two-story+attic ornamental rock-faced concrete block, irregular plan 3150sqft, cross-gabled red shingle roof, white shingle gables 4/4 windows, 1/1 sash, east bay, large wraparound south/west porch white fretwork.
MATCH: assumptive nearest score18.3 dist21.7 margin7.2; isolated house, smaller rival likely outbuilding.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -89.8deg, W=18.2m D=14.2m centred CU=0.58 CV=1.12 (footprint extents); front facade E side.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="97001280"; NAME='Stolte House'; GERS="3e4e329f-50d1-4461-bc7c-355a790962cb"
ANG=-89.8; EAVE=6.2; TOTAL=10.0; W=18.2; D=14.2; CU=0.58; CV=1.12
WALL=[0.66, 0.6, 0.54, 1]; ROOF=[0.55, 0.28, 0.22, 1]; ACCENT=[0.92, 0.9, 0.86, 1]; TEXTURE="stone"
ANCHOR=(-107.92277003333334,38.91733398333333)
FOOTPRINTS=[
 {'gersId': '3e4e329f-50d1-4461-bc7c-355a790962cb', 'version': 4, 'outline': [[-107.9228385, 38.9172462], [-107.9226749, 38.9172466], [-107.9226756, 38.9174114], [-107.9227963, 38.9174111], [-107.922796, 38.9173444], [-107.9228389, 38.9173442], [-107.9228385, 38.9172462]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000573f36c90ffb5ac0adb0cf5268754340c415061b0dfb5ac000af2a56687543404db4f51d0dfb5ac021fd9bbc6d754340ab5736180ffb5ac063be17ba6d7543404c38f4160ffb5ac09995928a6b75434081bee3ca0ffb5ac07016e5886b754340573f36c90ffb5ac0adb0cf5268754340",-107.92277003333334,38.91733398333333)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2+CU,-D2+CV),(W2+CU,D2+CV)); Bk=((-W2+CU,D2+CV),(-W2+CU,-D2+CV)); Lf=((-W2+CU,-D2+CV),(W2+CU,-D2+CV)); Rt=((W2+CU,D2+CV),(-W2+CU,D2+CV))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.4)
    s.roof_gable(CU-W2+2,CU+W2-2,CV-3.2,CV+3.2,6.2,9.4,axis='v',over=0.35)
    # STAGE2 openings/features
    for t in (0.22,0.5,0.78):
        s.win(F,t,1.15,1.3,3.6); s.win(F,t,1.15,4.3,6.0)
    s.win(F,0.5,1.4,0.5,3.3,'door'); s.win(F,0.5,1.0,7.0,8.6)
    for seg in (Lf,Rt):
        for t in (0.25,0.5,0.75):
            s.win(seg,t,1.15,1.3,3.6); s.win(seg,t,1.15,4.3,6.0)
    for t in (0.3,0.7):
        s.win(Bk,t,1.15,1.4,3.6); s.win(Bk,t,1.15,4.4,6.0)
    # STAGE3 materials/refinement
    s.box(CU+W2-0.2,CU+W2+2.3,CV-D2,CV+D2,3.15,3.4,mat='roof')
    s.box(CU-W2+3,CU+W2+2.3,CV-D2-2.3,CV-D2,3.15,3.4,mat='roof')
    for v in [CV-D2+1+i*3.0 for i in range(5)]:
        s.column(CU+W2+2.0,v,0.45,3.15,0.11)
    s.rail(((CU+W2+2.15,CV-D2+0.3),(CU+W2+2.15,CV+D2-0.3)),0.5,1.4,n=16)
    s.chimney(CU-3,CV+2,8.4,10.8,0.85)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m/total 10.0m photo; Overture 5.70m close to eave.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

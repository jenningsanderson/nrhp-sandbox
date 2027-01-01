#!/usr/bin/env python3
"""Bethel Missionary Baptist Church (94001519), Jct. of Webster and Lane Sts., SE corner, Tatums.
Evidence: Bethel Missionary Baptist Church: 40x60 ft one-story wood clapboard gable-end church, front-gabled asphalt roof slight overhang, square pyramidal enclosed bell tower at west/front end with vents/lightning rod, central double doors, five 1/1 windows each side. Photos viewed.
MATCH: Score 90.0 point-in margin 66.1, 245m2 vs 40x60ft=223m2. Identity confidence high. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 11.8m at 90.8deg, v depth 20.8m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="94001519"; NAME='Bethel Missionary Baptist Church'; GERS="bd4c51c5-a34e-4a16-8aeb-d3ded56c80b0"
ANG=90.79; EAVE=4.0; TOTAL=6.8; W=11.75; D=20.83
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.45, 0.42, 0.4, 1]; TEXTURE="clapboard"
ANCHOR=(-97.46149640,34.48240257)
FOOTPRINTS=[{'gersId': 'bd4c51c5-a34e-4a16-8aeb-d3ded56c80b0', 'version': 2, 'outline': [[-97.4613838, 34.482457], [-97.4616108, 34.4824544], [-97.461609, 34.4823482], [-97.461382, 34.4823507], [-97.4613838, 34.482457]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000def9ea4f875d58c0f65ca626c13d4140bf5e06088b5d58c0d9e7d610c13d414083a279008b5d58c06924f895bd3d4140a33d5e48875d58c0f2d9f0aabd3d4140def9ea4f875d58c0f65ca626c13d4140",-97.46149640,34.48240257)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.4)
    s.box(-1.5,1.5,D2-3.2,D2-0.2,4.6,7.0,mat='wall')
    s.pyramid(0,D2-1.7,1.85,1.85,7.0,8.7,mat='roof')
    # Stage 2: openings/features
    for t in (0.167, 0.5, 0.833):
        if abs(t-0.5)>0.08 or 1.2>3.5: s.win(F,t,1.15,1.2,3.1,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9):
        s.win(Lf,t,1.0,1.2,3.1,'rect'); s.win(Rt,t,1.0,1.2,3.1,'rect')
    for t in (0.25, 0.75): s.win(Bk,t,1.0,1.2,3.1,'rect')
    s.win(F,0.5,1.7,0.15,2.85,'door')
    # Stage 3: materials/refinement
    s.win(F,0.5,0.7,5.5,6.4)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    s.band(-W2,W2,-D2,D2,0,0.45,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.0m/total 6.8m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

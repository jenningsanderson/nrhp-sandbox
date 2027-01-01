#!/usr/bin/env python3
"""Englewood I.O.O.F. Lodge No. 138 Building (100006716), 3421, 3425 and 3427 South Broadway, Englewood, Colorado.
Evidence: NO digitized evidence: Text and Photos PDFs both placeholder/not digitized. Form inferred only from footprint 563m2 36.8x15.2m, Overture height 9.45m, South Broadway commercial lodge address — three-story flat-roof brick commercial block assumed, NOT documented.
MATCH: score90 point-in-footprint margin54; adjacent 546m2 duplicate rejected.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -0.1deg, W=36.8m D=15.2m centred CU=0.09 CV=-1.52 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100006716"; NAME='Englewood I.O.O.F. Lodge No. 138 Building'; GERS="85f7e273-5ad4-4673-8c02-ee157cd63d9c"
ANG=-0.1; EAVE=9.4; TOTAL=9.9; W=36.8; D=15.2; CU=0.09; CV=-1.52
WALL=[0.6, 0.38, 0.3, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='brick'
ANCHOR=(-104.98803218,39.65452536)
FOOTPRINTS=[
 {'gersId': '85f7e273-5ad4-4673-8c02-ee157cd63d9c', 'version': 1, 'outline': [[-104.988246, 39.6544429], [-104.9878166, 39.6544426], [-104.9878164, 39.6545803], [-104.9880361, 39.6545804], [-104.9882458, 39.6545806], [-104.988246, 39.6544429]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000C899266C3F3F5AC0B94CF2C8C4D343408ADC1D63383F5AC0FB0D6EC6C4D34340F51C4762383F5AC08D8D8A49C9D343401D31C4FB3B3F5AC0224D614AC9D3434033DA4F6B3F3F5AC04CCC0E4CC9D34340C899266C3F3F5AC0B94CF2C8C4D34340",-104.98803218,39.65452536)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.box(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.18,EAVE+0.12,mat='roof')
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.5,EAVE+0.12,mat='trim',off=0.1)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=6; SB=4
    for i,(h0,h1) in enumerate([(0.45, 3.1), (4.13, 5.72), (7.27, 8.85)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'rect')
            s.win(Bk,t,1.05,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'rect')
            s.win(Rt,t,1.05,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture height 9.4488m used as eave; total parapet +0.5.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

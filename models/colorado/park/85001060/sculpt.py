#!/usr/bin/env python3
"""Tarryall School (85001060), 31000 County Rd., Tarryall, Colorado.
Evidence: Nomination + Photo 1 viewed: 1921 one-room white frame school rectangular one story front south gable open bell tower cupola, metal roof, symmetrical windows, teacherage separate.
MATCH: assumptive nearest score21 dist19m 103m2; flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -87.9deg, W=12.4m D=8.2m centred CU=0.0 CV=-0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="85001060"; NAME='Tarryall School'; GERS="70fffbaa-7e08-4418-adf8-1fc5ec5cad98"
ANG=-87.9; EAVE=3.6; TOTAL=6.2; W=12.4; D=8.2; CU=0.0; CV=-0.0
WALL=[0.92, 0.9, 0.86, 1]; ROOF=[0.56, 0.58, 0.56, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='wood'
ANCHOR=(-105.474337575,39.120329999999996)
FOOTPRINTS=[
 {'gersId': '70fffbaa-7e08-4418-adf8-1fc5ec5cad98', 'version': 4, 'outline': [[-105.4743827, 39.1202726], [-105.4742873, 39.1202752], [-105.4742925, 39.1203874], [-105.4743878, 39.1203848], [-105.4743827, 39.1202726]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000729241495C5E5AC06DCDB117658F43401F9A1EB95A5E5AC08B42812D658F43403D0FEECE5A5E5AC0DCECB4DA688F4340C5A7A55E5C5E5AC0BE77E5C4688F4340729241495C5E5AC06DCDB117658F4340",-105.474337575,39.120329999999996)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='v',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=3
    for i,(h0,h1) in enumerate([(0.9, 3.05)]):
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
    s.box(CU-0.55,CU+0.55,CV+D2-1.0,CV+D2+0.1,5.8,6.9,mat='trim'); s.pyramid(CU,CV+D2-0.45,0.8,0.8,6.9,7.9)
    s.steps(F,0.5,w=2.0,top=0.6,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'one-story+belfry form/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

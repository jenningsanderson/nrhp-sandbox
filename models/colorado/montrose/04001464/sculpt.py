#!/usr/bin/env python3
"""Silesca Ranger Station (04001464), Grand Mesa, Uncompahgre and Gunnison National Forest, Grand Mesa, Colorado.
Evidence: Section 7 + Photo 1 viewed: Rustic log ranger station combination building concrete foundation wood/log walls wood/metal roof stone chimney, porch steps; pump house/barn/corral/dwelling foundation not modelled.
MATCH: assumptive nearest score27 dist13m 56m2/8.6x6.6m log cabin scale; flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -15.6deg, W=8.6m D=6.6m centred CU=0.01 CV=-0.01 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="04001464"; NAME='Silesca Ranger Station'; GERS="e032c885-5347-435f-a75b-02e6884e9ec7"
ANG=-15.6; EAVE=3.2; TOTAL=5.4; W=8.6; D=6.6; CU=0.01; CV=-0.01
WALL=[0.52, 0.4, 0.3, 1]; ROOF=[0.5, 0.52, 0.5, 1]; ACCENT=[0.62, 0.56, 0.5, 1]; TEXTURE='log'
ANCHOR=(-108.12539375,38.332264)
FOOTPRINTS=[
 {'gersId': 'e032c885-5347-435f-a75b-02e6884e9ec7', 'version': 4, 'outline': [[-108.125336, 38.332282], [-108.125431, 38.332303], [-108.125451, 38.332246], [-108.125357, 38.332225], [-108.125336, 38.332282]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000BC40498105085BC055867137882A4340E5B9BE0F07085BC06DAE9AE7882A43400890A16307085BC0081D7409872A4340C7D45DD905085BC0F1F44A59862A4340BC40498105085BC055867137882A4340",-108.12539375,38.332264)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=2
    for i,(h0,h1) in enumerate([(0.9, 2.65)]):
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
    s.chimney(CU+W2-1.2,CV,4.4,6.6,0.65,mat='accent')
    s.box(CU-2.4,CU+2.4,CV+D2,CV+D2+1.7,2.7,2.92,mat='roof')
    for u in (CU-2.1,CU+2.1): s.column(u,CV+D2+1.5,0.4,2.7,0.11)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'one-story log form/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

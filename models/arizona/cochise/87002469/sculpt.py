#!/usr/bin/env python3
"""Silver Peak Lookout Complex (87002469), Coronado National Forest, Portal.
Evidence: Silver Peak Lookout cab (photo viewed, distant on peak; Text not digitized): small square cab, window band, low hip/pyramid roof; complex of 3, modelled matched cab only. Detail limited by distant photo, labelled.
MATCH: score 51.4, named 'Silver Peak Lookout', 16.7m2 at 9.3m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 4.1m at 149.6deg, v depth 4.1m, front facade at +v (offset u 0.0m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87002469"; NAME="Silver Peak Lookout Complex"; GERS="9b9d5e31-d140-4acb-8261-141614fd341c"
ANG=149.61; EAVE=2.8; TOTAL=4.2; W=4.1; D=4.1; OX=0.0
WALL=[0.78, 0.74, 0.68, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.25, 0.22, 0.2, 1]; TEXTURE="wood"
ANCHOR=(-109.19947188,31.90577064)
FOOTPRINTS=[
 {'gersId': '9b9d5e31-d140-4acb-8261-141614fd341c', 'version': 1, 'outline': [[-109.1994455, 31.9057798], [-109.1994826, 31.9057984], [-109.1995048, 31.9057665], [-109.1994677, 31.9057479], [-109.1994588, 31.9057606], [-109.1994455, 31.9057798]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000600000066f50eb7c34c5bc09f605a2fe1e73f40bfc7aa52c44c5bc0e5c46867e2e73f4048d9c7afc44c5bc0f84f3750e0e73f40ef062c14c44c5bc0b2eb2818dfe73f4090b9d7eec34c5bc05e013beddfe73f4066f50eb7c34c5bc09f605a2fe1e73f40",-109.19947188,31.90577064)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# modelled-wall segments (front +v); OX shifts block within merged footprint where noted
F=((-W2+OX,D2),(W2+OX,D2)); Bk=((W2+OX,-D2),(-W2+OX,-D2)); Lf=((-W2+OX,-D2),(-W2+OX,D2)); Rt=((W2+OX,D2),(W2+OX,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (walls are the modelled rectangle; openings below sit on these walls)
    s.walls(-W2+OX,W2+OX,-D2,D2,0,EAVE)
    s.pyramid(0,0,W2+0.38,D2+0.38,EAVE,TOTAL)  # low pyramid roof
    s.win(F,0.5,0.95,0.18,2.55,'door')
    # continuous lookout glazing band on all four walls (front split around the door)
    for p,q in (((-W2,D2),(-0.62,D2)),((0.62,D2),(W2,D2)),((W2,-D2),(-W2,-D2)),
                ((-W2,-D2),(-W2,D2)),((W2,D2),(W2,-D2))):
        s.seg(p,q,1.32,2.62,mat='accent',off=0.07)
    # mullions over the band, regular spacing on each modelled wall
    for u in (-1.55,-0.78,0.78,1.55):
        s.box(u-0.045,u+0.045,D2-0.02,D2+0.12,1.32,2.62,mat='trim')
        s.box(u-0.045,u+0.045,-D2-0.12,-D2+0.02,1.32,2.62,mat='trim')
    for v in (-1.55,-0.78,0,0.78,1.55):
        s.box(-W2-0.12,-W2+0.02,v-0.045,v+0.045,1.32,2.62,mat='trim')
        s.box(W2-0.02,W2+0.12,v-0.045,v+0.045,1.32,2.62,mat='trim')
    s.band(-W2,W2,-D2,D2,1.18,1.34,mat='trim',off=0.09)  # sill
    s.band(-W2,W2,-D2,D2,2.6,2.8,mat='trim',off=0.09)  # head
    s.band(-W2,W2,-D2,D2,0,0.5,mat='accent',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.8m/total 4.2m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

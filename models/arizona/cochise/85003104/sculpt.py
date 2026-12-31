#!/usr/bin/env python3
"""US Post Office and Customs House--Douglas Main (85003104), 601 Tenth St., Douglas.
Evidence read/viewed: Brick post office/customs house with stone trim: 7-bay central portion articulated by flat brick pilasters with concrete Tuscan bases/capitals, end wings tied by horizontal stone entablature, concrete cornice band and base band, plaques above doors/windows, raised entry steps. Photos 1-5 viewed.
MATCH: Score 36.1 dist 3.9m area 1572.5m2; footprint deeper than historic front block (rear additions/merged), modelled front block + lower rear wing within footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 40.7m at -90.1deg, v depth 42.7m, modelled block offset (2.5,-1.9) within footprint; openings sit on modelled walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85003104"; NAME='US Post Office and Customs House--Douglas Main'; GERS="5c097523-e780-4fd0-81b6-03fe0a502cd7"
ANG=-90.1; EAVE=7.6; TOTAL=8.7; W=40.7; D=42.7; OX=2.5; OY=-1.9
WALL=[0.62, 0.42, 0.34, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-109.55330653,31.34477521)
FOOTPRINTS=[
 {'gersId': '5c097523-e780-4fd0-81b6-03fe0a502cd7', 'version': 2, 'outline': [[-109.5535512, 31.3445686], [-109.5531242, 31.3445682], [-109.553103, 31.3445895], [-109.5531019, 31.3446364], [-109.5531239, 31.3446364], [-109.5531236, 31.3449332], [-109.5532604, 31.3449333], [-109.5532605, 31.344866], [-109.5533516, 31.344866], [-109.5533515, 31.3449068], [-109.5534188, 31.3449069], [-109.5534188, 31.3449365], [-109.5535508, 31.3449366], [-109.5535512, 31.3445686]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e000000572a03626d635bc07f3ad4a535583f4013680b6366635bc0d93d1e9f35583f407214200a66635bc0850b790437583f40c0f6820566635bc0dc0253173a583f40b448c96166635bc0dc0253173a583f405529876066635bc0fc4dcd8a4d583f40000b4f9e68635bc026cd7a8c4d583f40ca6aba9e68635bc099805f2349583f401d4cd41c6a635bc099805f2349583f4053ec681c6a635bc0032be2cf4b583f4076bfaf366b635bc02daa8fd14b583f4076bfaf366b635bc05bb22ac24d583f402dab55606d635bc08531d8c34d583f40572a03626d635bc07f3ad4a535583f40",-109.55330653,31.34477521)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+OX,D2+OY),(W2+OX,D2+OY)); Bk=((W2+OX,-D2+OY),(-W2+OX,-D2+OY))
Lf=((-W2+OX,-D2+OY),(-W2+OX,D2+OY)); Rt=((W2+OX,D2+OY),(W2+OX,-D2+OY))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # frame u = N-S length, v = E-W depth, front east (+v)
    # stage 5: front block dominates; rear wing cut back/narrowed (merged footprint rear omitted)
    s.walls(-17.5,22.9,OY+1,OY+17.4,0,EAVE)
    s.walls(-10.0,15.3,OY-10,OY+1,0,5.2)
    s.box(-16.5,21.9,OY+2,OY+16.4,EAVE,EAVE+0.3,mat='roof')
    s.box(-9.0,14.3,OY-9,OY+0,5.2,5.45,mat='roof')
    # Stage 2: openings/features on modelled walls
    FF=((-17.5,OY+17.4),(22.9,OY+17.4))
    for t in (0.09,0.21,0.33,0.67,0.79,0.91):
        s.win(FF,t,1.5,1.4,5.9)
        s.win(FF,t,1.1,6.15,6.85)  # concrete plaque above window
    s.win(FF,0.46,1.45,1.1,4.9,'door'); s.win(FF,0.54,1.45,1.1,4.9,'door')
    s.win(FF,0.5,1.6,5.35,6.85)  # plaque/transom over doors
    for seg in (((-17.5,OY+1),(-17.5,OY+17.4)),((22.9,OY+17.4),(22.9,OY+1))):
        for t in (0.25,0.55,0.85): s.win(seg,t,1.2,1.6,5.4)
    RB=((15.3,OY-10),(-10.0,OY-10))
    for t in (0.2,0.5,0.8): s.win(RB,t,1.1,1.4,4.4)
    # Stage 3: materials/refinement (porches attached, documented features only)
    for i in range(8):
        u=-17.5+2.9+i*(40.4-5.8)/7
        s.box(u-0.48,u+0.48,OY+17.4,OY+17.78,0.7,EAVE-0.55,mat='wall')  # Tuscan pilasters
        s.box(u-0.62,u+0.62,OY+17.4,OY+17.86,EAVE-0.95,EAVE-0.55,mat='trim')  # capitals
        s.box(u-0.62,u+0.62,OY+17.4,OY+17.86,0.7,1.15,mat='trim')  # bases
    s.box(-17.5,22.9,OY+17.3,OY+17.8,EAVE-0.55,EAVE+0.25,mat='trim')  # entablature/cornice
    s.box(-17.5,22.9,OY+17.3,OY+17.75,0,0.75,mat='trim')
    s.steps(FF,0.5,w=5.2,top=1.1,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.7m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

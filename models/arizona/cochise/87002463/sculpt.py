#!/usr/bin/env python3
"""Barfoot Lookout Complex (87002463), Buena Vista Peak, Portal.
Evidence: Barfoot Lookout cab (Photos PDF viewed; Text not digitized): square lookout cab, continuous window band all sides with mullions, low hip roof wide eaves, panelled lower walls, on rocky peak; complex of 3, modelled matched cab only.
MATCH: score 57.0, named 'Barfoot Lookout', 28.8m2 at 2.8m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 5.5m at 179.3deg, v depth 5.3m, front facade at +v (offset u 0.0m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87002463"; NAME="Barfoot Lookout Complex"; GERS="50005b9f-06ac-4327-873f-d1ade42029e2"
ANG=179.3; EAVE=3.0; TOTAL=4.6; W=5.5; D=5.3; OX=0.0
WALL=[0.75, 0.72, 0.66, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.25, 0.22, 0.2, 1]; TEXTURE="wood"
ANCHOR=(-109.27374586,31.91650772)
FOOTPRINTS=[
 {'gersId': '50005b9f-06ac-4327-873f-d1ade42029e2', 'version': 1, 'outline': [[-109.2737168, 31.9165361], [-109.2737744, 31.9165367], [-109.2737751, 31.9164889], [-109.2737456, 31.9164886], [-109.2737174, 31.9164883], [-109.2737168, 31.9165361]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000060000006917789384515bc0771a1f1ca2ea3f40d99e0f8585515bc072153026a2ea3f40623dff8785515bc0a3a53c049fea3f4021db430c85515bc0262834ff9eea3f402756fc9584515bc0a9aa2bfa9eea3f406917789384515bc0771a1f1ca2ea3f40",-109.27374586,31.91650772)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# modelled-wall segments (front +v); OX shifts block within merged footprint where noted
F=((-W2+OX,D2),(W2+OX,D2)); Bk=((W2+OX,-D2),(-W2+OX,-D2)); Lf=((-W2+OX,-D2),(-W2+OX,D2)); Rt=((W2+OX,D2),(W2+OX,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (walls are the modelled rectangle; openings below sit on these walls)
    s.walls(-W2+OX,W2+OX,-D2,D2,0,EAVE)
    s.roof_hip(-W2+OX,W2+OX,-D2,D2,EAVE,TOTAL,1.7,over=0.38)
    s.win(F,0.25,1.0,1.05,2.75)
    s.win(F,0.5,1.0,1.05,2.75)
    s.win(F,0.75,1.0,1.05,2.75)
    s.win(F,0.5,1.15,0.22,2.45,'door')
    s.win(Lf,0.333,0.95,1.05,2.75); s.win(Rt,0.333,0.95,1.05,2.75)
    s.win(Lf,0.667,0.95,1.05,2.75); s.win(Rt,0.667,0.95,1.05,2.75)
    s.win(Bk,0.32,0.95,1.05,2.75); s.win(Bk,0.68,0.95,1.05,2.75)
    for seg in (F,Bk,Lf,Rt):
        for t in (0.22,0.5,0.78): s.win(seg,t,1.15,1.55,2.85)
    s.band(-W2,W2,-D2,D2,0,0.55,mat='accent',off=0.06)
    s.column(0,0,TOTAL,TOTAL+1.6,0.035,mat='accent')  # antenna/lightning rod
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.0m/total 4.6m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

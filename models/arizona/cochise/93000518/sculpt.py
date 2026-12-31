#!/usr/bin/env python3
"""Rustler Park Fire Guard Station (93000518), SE of Chiricahua NM, Coronado NF, Douglas.
Evidence: 1935-36 Rustler Park cabin: rectangular square-notched log, stone foundation, high gable wood shingle, stone steps west to small stone/concrete porch, panelled door 1 pane, 6-pane tip-hinged windows double/single, later shower projection south shed roof (Section 7; photo 1 is barn, cabin from text). Complex of 4, modelled cabin only.
MATCH: chose middle 78.8m2 at 18.2m as cabin (bunkhouse west, barn east 157m2 per text layout); rejected marginally nearer 62.9m2 west building as bunkhouse. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 8.7m at -176.6deg, v depth 10.4m, front facade at +v (offset u 0.0m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="93000518"; NAME="Rustler Park Fire Guard Station"; GERS="1d12843d-be5e-42cd-a00e-84c14a1eb4a0"
ANG=-176.59; EAVE=3.1; TOTAL=5.6; W=8.7; D=10.4; OX=0.0
WALL=[0.42, 0.3, 0.2, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.25, 0.22, 0.2, 1]; TEXTURE="log"
ANCHOR=(-109.27848703,31.90261004)
FOOTPRINTS=[
 {'gersId': '1d12843d-be5e-42cd-a00e-84c14a1eb4a0', 'version': 1, 'outline': [[-109.2784436, 31.9026665], [-109.2785359, 31.9026618], [-109.2785332, 31.9026236], [-109.2785305, 31.9025853], [-109.2784651, 31.9025887], [-109.2784639, 31.9025715], [-109.278437, 31.9025729], [-109.2784436, 31.9026665]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000008000000f4f11a05d2515bc0ddb1d82615e73f40c3503d88d3515bc03759fed714e73f406a36ea7cd3515bc008991a5712e73f40111c9771d3515bc0b05989d40fe73f40f464485fd2515bc0393d940d10e73f4077e73f5ad2515bc03acd02ed0ee73f40c43f6ce9d1515bc081c17f040fe73f40f4f11a05d2515bc0ddb1d82615e73f40",-109.27848703,31.90261004)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# modelled-wall segments (front +v); OX shifts block within merged footprint where noted
F=((-W2+OX,D2),(W2+OX,D2)); Bk=((W2+OX,-D2),(-W2+OX,-D2)); Lf=((-W2+OX,-D2),(-W2+OX,D2)); Rt=((W2+OX,D2),(W2+OX,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (walls are the modelled rectangle; openings below sit on these walls)
    s.walls(-W2+OX,W2+OX,-D2,D2,0,EAVE)
    s.roof_gable(-W2+OX,W2+OX,-D2,D2,EAVE,TOTAL,axis='u',over=0.38)
    s.win(F,0.22,0.78,1.2,2.5); s.win(F,0.78,0.78,1.2,2.5)  # 6-pane tip-hinged windows
    s.win(F,0.5,1.05,0.55,2.55,'door')
    for t in (0.3,0.42,0.68,0.8):  # paired tip-hinged windows on side walls
        s.win(Lf,t,0.68,1.2,2.5); s.win(Rt,t,0.68,1.2,2.5)
    s.win(Bk,0.72,0.78,1.2,2.5)
    s.win(Bk,0.5,1.05,0.22,2.35,'door')
    # small stone/concrete porch: raised stone platform, cheek walls, wide stone steps
    s.box(-1.9,1.9,D2,D2+1.7,0,0.55,mat='accent')
    for u in (-1.9,1.55): s.box(u,u+0.35,D2,D2+1.7,0.55,1.05,mat='accent')
    s.steps((( -1.2,D2+1.7),(1.2,D2+1.7)),0.5,w=2.2,top=0.55,n=3)
    # south shed-roof shower projection with its own window on its back wall
    s.walls(-2.2,0.6,-D2-1.8,-D2,0,2.45)
    s.win(((0.6,-D2-1.8),(-2.2,-D2-1.8)),0.5,0.68,1.25,2.2)
    s.roof_shed_v(-2.45,0.85,-D2-2.05,-D2+0.25,2.3,2.85,over=0.12)
    s.band(-W2,W2,-D2,D2,0,0.62,mat='accent',off=0.09)  # stone foundation
    for i in range(5): s.band(-W2,W2,-D2,D2,0.65+i*0.46,0.74+i*0.46,mat='accent',off=0.03)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.1m/total 5.6m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

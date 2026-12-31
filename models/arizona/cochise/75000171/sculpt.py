#!/usr/bin/env python3
"""Stafford Cabin (75000171), 30 mi. SE of Willcox in Chiricahua National Monument, Willcox.
Evidence read/viewed: Log cabin chinked with adobe, stone fireplace/chimney at south end, asphalt-shingle gable roof, lean-to addition, front porch with cement floor extending length of log portion. Photos 1-2 viewed.
MATCH: Named exact 'Stafford Cabin', area 104.7m2, 57.1m from NRHP point (rural point offset); nearest other 267m. Identity flag: name-based. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.1m at -79.4deg, v depth 9.1m, modelled block offset (1.7,-0.2) within footprint; openings sit on modelled walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="75000171"; NAME='Stafford Cabin'; GERS="284755b3-9e4d-4578-80d1-32e9208993e2"
ANG=-79.4; EAVE=2.9; TOTAL=4.15; W=13.1; D=9.1; OX=1.7; OY=-0.2
WALL=[0.48, 0.36, 0.26, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.62, 0.58, 0.52, 1]; TEXTURE="wood"
ANCHOR=(-109.36861849,32.00872593)
FOOTPRINTS=[
 {'gersId': '284755b3-9e4d-4578-80d1-32e9208993e2', 'version': 2, 'outline': [[-109.3686244, 32.0087692], [-109.3686779, 32.0087608], [-109.3686524, 32.0086442], [-109.3685574, 32.0086592], [-109.3685757, 32.0087427], [-109.3686172, 32.0087362], [-109.3686244, 32.0087692]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000007da0cb8a97575bc0269b61591f01404082d0306b98575bc04fbeea121f014040e2653c0098575bc06926ce401b014040b9ecc67196575bc09e67a2be1b0140406b6688be96575bc0144a157b1e0140408faf986c97575bc04aa58e441e0140407da0cb8a97575bc0269b61591f014040",-109.36861849,32.00872593)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+OX,D2+OY),(W2+OX,D2+OY)); Bk=((W2+OX,-D2+OY),(-W2+OX,-D2+OY))
Lf=((-W2+OX,-D2+OY),(-W2+OX,D2+OY)); Rt=((W2+OX,D2+OY),(W2+OX,-D2+OY))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2+OX,W2+OX,-D2+OY+1.6,D2+OY,0,EAVE)
    s.roof_gable(-W2+OX,W2+OX,-D2+OY+1.6,D2+OY,EAVE,TOTAL,axis='u',over=0.28)  # stage 5: lower pitch/overhang
    s.walls(-W2+OX+1.5,W2+OX-1.5,-D2+OY,-D2+OY+1.6,0,2.3)  # rear lean-to
    s.roof_shed_v(-W2+OX+1.5,W2+OX-1.5,-D2+OY,-D2+OY+1.6,2.05,2.55,over=0.25)
    # Stage 2: openings/features on modelled walls
    s.win(F,0.42,1.05,0.15,2.25,'door')
    for t in (0.16,0.66,0.86): s.win(F,t,0.95,0.95,2.15)
    for t in (0.3,0.7): s.win(Bk,t,0.85,1.0,2.05); s.win(Lf,t,0.85,1.0,2.05)
    # Stage 3: materials/refinement (porches attached, documented features only)
    # attached front porch full length of log portion + stone end chimney
    s.box(-W2+OX,W2+OX,D2+OY,D2+OY+1.9,0,0.22,mat='trim')
    for u in (-5.8,-2.9,0,2.9,5.8): s.column(OX+u,D2+OY+1.65,0.22,2.55,0.11)
    s.roof_shed_v(-W2+OX-0.1,W2+OX+0.1,D2+OY,D2+OY+2.05,2.95,2.5,over=0.1)
    s.chimney(W2+OX+0.35,OY+0.8,0,TOTAL+0.7,1.15,mat='accent')
    for t in (0.3,0.7): s.win(((W2+OX,-D2+OY+1.6),(W2+OX,D2+OY)),t,0.85,1.0,2.05)  # east gable-end wall
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.9m/total 4.15m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

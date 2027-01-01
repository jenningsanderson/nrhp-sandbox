#!/usr/bin/env python3
"""Mouser Woodframe Grain Elevator/Collingwood Elevator (83002135), Off SR 136, Mouser.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-ok4-4). 1928 Mouser/Collingwood wood elevator, metal siding, stepped gable corrugated roof, horizontal support strips 3-4 ft apart; loft single windows east/west, south (rail) loading bay, south single ground door + loading spout; east lean-to storage/machinery shed; unloading east-west, west covered entry double swinging doors, east open. Photos: tall headhouse, lean-to shed, stepped roofs.
MATCH: named 'Mouser Woodframe Grain Elevator' score48.3 dist10.4 area130.6, 11.8x11.6m core+shed. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 11.8m at 0deg, v depth 11.6m, centre offset (0,0) from anchor; front facade as noted in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83002135"; NAME='Mouser Woodframe Grain Elevator/Collingwood Elevator'; GERS="4bc1bde0-96b1-413e-84d7-a18e961deb5d"
ANG=0; EAVE=13.5; TOTAL=20.0; W=11.8; D=11.6; CU=0; CV=0
WALL=[0.68, 0.64, 0.58, 1]; ROOF=[0.55, 0.52, 0.48, 1]; ACCENT=[0.4, 0.38, 0.34, 1]; TEXTURE="metal"
ANCHOR=(-101.41668705,36.87071437)
FOOTPRINTS=[
 {'gersId': '4bc1bde0-96b1-413e-84d7-a18e961deb5d', 'version': 1, 'outline': [[-101.4166213, 36.8707616], [-101.4167528, 36.870768], [-101.4167528, 36.870665], [-101.4166213, 36.8706629], [-101.4166213, 36.8707616]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004a9462eca95a59c06b4eb91d756f42400da1ef13ac5a59c0a0336953756f42400da1ef13ac5a59c0cc6262f3716f42404a9462eca95a59c096abc4e1716f42404a9462eca95a59c06b4eb91d756f4240",-101.41668705,36.87071437)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V0),(U1,V0)); Bk=((U1,V1),(U0,V1)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(-5.4,3.0,-4.2,4.2,0,13.5)
    s.roof_gable(-5.4,3.0,-4.2,4.2,13.5,15.1,axis='u',over=0.3)
    s.box(-4.7,2.3,-3.4000000000000004,3.4000000000000004,14.7,18.6,mat='wall')
    s.roof_gable(-4.7,2.3,-3.4000000000000004,3.4000000000000004,18.6,20.0,axis='v',over=0.25)
    # Stage 2
    s.win(((3.0,-4.2),(3.0,4.2)),0.5,0.85,11.0,12.5); s.win(((-5.4,4.2),(-5.4,-4.2)),0.5,0.85,11.0,12.5)
    s.win(((-5.4,-4.2),(3.0,-4.2)),0.5,1.2,15.2,16.9,'door'); s.win(((-5.4,-4.2),(3.0,-4.2)),0.35,1.0,0.05,2.3,'door')
    s.box(-1.7,-1.2,-6.0,-4.2,8.0,8.5,mat='accent')
    s.box(3.0,5.8,-3.2,2.8,0,3.4,mat='wall'); s.roof_shed_u(3.0,5.8,-3.2,2.8,3.9,3.1)
    s.box(-5.9,-5.4,-2.0,2.0,0,3.6,mat='wall'); s.win(((-5.9,2.0),(-5.9,-2.0)),0.5,2.2,0.05,2.8,'door')
    # Stage 3
    for h in (2.6,5.2,7.8,10.4): s.band(-5.4,3.0,-4.2,4.2,h,h+0.18,mat='accent',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.5m/total 20.0m from nomination dimensions/form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Hooker Woodframe Grain Elevator (83002133), Off Texas Ave., Hooker.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-ok4-4). 1926 Hooker wood-plank elevator, corrugated metal, stepped gable roof, single windows east/south/west loft; north loft loading bay, ground double door filled to single, metal loading spout; south lean-to unloading shed double doors east/west, SE metal shed swinging double doors. Photos viewed.
MATCH: score14.4 dist25.6 area122.5, 10.0x12.2m core+sheds, assumptive identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 10.0m at 0deg, v depth 12.2m, centre offset (0,0) from anchor; front facade as noted in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83002133"; NAME='Hooker Woodframe Grain Elevator'; GERS="c115013a-e847-41df-b806-91edc28d3cda"
ANG=0; EAVE=13.0; TOTAL=19.0; W=10.0; D=12.2; CU=0; CV=0
WALL=[0.54,0.49,0.42,1]; ROOF=[0.55, 0.52, 0.48, 1]; ACCENT=[0.4, 0.38, 0.34, 1]; TEXTURE="metal"
ANCHOR=(-101.21172590,36.86760785)
FOOTPRINTS=[
 {'gersId': 'c115013a-e847-41df-b806-91edc28d3cda', 'version': 2, 'outline': [[-101.2116697, 36.8676632], [-101.2117819, 36.8676634], [-101.2117821, 36.8675525], [-101.2116699, 36.8675523], [-101.2116697, 36.8676632]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000077c311ff8b4d59c0abf875960f6f4240a098abd58d4d59c0d47723980f6f4240345882d68d4d59c01288d7f50b6f42400c83e8ff8b4d59c0e8082af40b6f424077c311ff8b4d59c0abf875960f6f4240",-101.21172590,36.86760785)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V0),(U1,V0)); Bk=((U1,V1),(U0,V1)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(-4.2,4.2,-2.7,5.7,0,13.0)
    s.roof_gable(-4.2,4.2,-2.7,5.7,13.0,14.6,axis='u',over=0.3)
    s.box(-3.5,3.5,-1.9000000000000001,4.9,14.2,17.6,mat='wall')
    s.roof_gable(-3.5,3.5,-1.9000000000000001,4.9,17.6,19.0,axis='v',over=0.25)
    # Stage 2
    for seg in (((4.2,-2.7),(4.2,5.7)),((-4.2,-2.7),(4.2,-2.7)),((-4.2,5.7),(-4.2,-2.7))): s.win(seg,0.5,0.85,10.5,12.0)
    s.win(((4.2,5.7),(-4.2,5.7)),0.5,1.2,15.0,16.7,'door'); s.win(((4.2,5.7),(-4.2,5.7)),0.5,1.1,0.05,2.4,'door')
    s.box(-0.25,0.25,5.7,7.4,7.8,8.3,mat='accent')
    s.box(-4.6,4.6,-6.0,-2.7,0,3.4,mat='wall'); s.roof_shed_v(-4.6,4.6,-6.0,-2.7,3.0,3.9)
    s.win(((-4.6,-2.7),(-4.6,-6.0)),0.5,2.0,0.05,2.6,'door'); s.win(((4.6,-6.0),(4.6,-2.7)),0.5,2.0,0.05,2.6,'door')
    # Stage 3
    for h in (2.6,5.2,7.8,10.4): s.band(-4.2,4.2,-2.7,5.7,h,h+0.18,mat='accent',off=0.06)
# Stage 5 fix: spout/bay and shed doors simplified, metal pale (identity_held unchanged)
    for i in range(4): s.box(-0.42,0.42,5.7+i*0.55,6.4+i*0.55,7.9-i*0.75,8.55-i*0.75,mat='accent')
    s.win(((4.2,5.7),(-4.2,5.7)),0.5,2.4,0.05,3.4,'door')
    for seg in (((-4.6,-2.7),(-4.6,-6.0)),((4.6,-6.0),(4.6,-2.7))): s.win(seg,0.5,2.7,0.05,3.2,'door')
    for i in range(6): s.box(-3.9+i*1.55,-3.65+i*1.55,5.7,6.05,0,13.0,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.0m/total 19.0m from nomination dimensions/form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

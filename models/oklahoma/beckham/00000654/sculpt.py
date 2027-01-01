#!/usr/bin/env python3
"""Sayre Rock Island Depot (00000654), 106 E. Poplar, Sayre.
Evidence read/viewed: 1927 one-story Italian Renaissance depot, 83x24ft, red brick lower walls + stucco upper divided by stone stringcourse, red ceramic tile gable-on-hip roof, wide open eaves, oversize brackets with stone drops, 6/1 and 4/1 windows flat heads stone sills, three glass/wood pedestrian doors with 3-light transoms on south (track) side, bay window ticket office projecting S and N with gabled tile roof, false half-timbering and SAYRE sign, freight doors both sides at west baggage end, red brick chimney stone cap west end north side, west elevation two 6/1 windows + Rock Island logo + gabled projection. Photos 1-3 viewed (south, east, southeast).
MATCH: score 39.3, dist 0.7m, area 279.4m2, margin 27.7 over next; long E-W rectangle on north side of tracks fits depot; identity confident, footprint larger than documented walls (dock/eaves).
Frame: u at 0.49deg from east, u -14.13..14.13m, v -4.95..4.94m about footprint ring vertex-mean anchor; never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="00000654"; NAME="Sayre Rock Island Depot"; GERS="315a42c1-998b-4317-8349-cf39b9dfa631"
ANG=0.49; EAVE=3.9; TOTAL=6.4; U0=-14.13; U1=14.13; V0=-4.95; V1=4.94; W=U1-U0; D=V1-V0
WALL=[0.72, 0.62, 0.5, 1]; ROOF=[0.55, 0.22, 0.16, 1]; ACCENT=[0.45, 0.2, 0.15, 1]; TEXTURE="stucco"
ANCHOR=(-99.63910025,35.29314687)
FOOTPRINTS=[
 {'gersId': '315a42c1-998b-4317-8349-cf39b9dfa631', 'version': 2, 'outline': [[-99.6389452, 35.2931927], [-99.6392562, 35.2931905], [-99.6392553, 35.2931011], [-99.6389443, 35.2931032], [-99.6389452, 35.2931927]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ea7b687ae4e858c085f6a05687a54140fa30d692e9e858c0bb7f2c4487a54140dcd20f8fe9e858c0f8753b5684a54140cd1da276e4e858c02d2dd96784a54140ea7b687ae4e858c085f6a05687a54140",-99.63910025,35.29314687)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0+1.4,U1-1.4,V0+1.3,V1-1.3,0,EAVE)
    s.roof_hip(U0+0.6,U1-0.6,V0+0.5,V1-0.5,EAVE,TOTAL,4.2,over=0.7)
    # Stage 2: openings/features
    for t in (0.08,0.30,0.42,0.68): s.win(Bk,t,0.95,1.0,2.9)
    for t in (0.18,0.36,0.60): s.win(Bk,t,1.15,0.15,2.95,'door')
    s.win(Bk,0.90,2.6,0.15,3.1,'door')
    for t in (0.12,0.28,0.40,0.72,0.84,0.94): s.win(F,t,0.95,1.0,2.9)
    s.win(F,0.90,2.4,0.5,2.9,'door')
    for t in (0.32,0.68): s.win(Lf,t,0.95,1.0,2.9); s.win(Rt,t,0.95,1.0,2.9)
    # Stage 3: materials/refinement
    s.band(U0+1.4,U1-1.4,V0+1.3,V1-1.3,1.55,1.75,mat='trim',off=0.08)
    s.band(U0+1.4,U1-1.4,V0+1.3,V1-1.3,0,1.55,mat='accent',off=0.05)
    for vv,sgn in ((V0+0.55,-1),(V1-0.55,1)):
        s.box(-2.2,2.2,vv-0.75,vv+0.75,0,3.9,mat='wall')
        s.roof_gable(-2.2,2.2,vv-0.85,vv+0.85,3.9,5.6,axis='v',over=0.25)
        seg=((-2.2,vv+sgn*0.76),(2.2,vv+sgn*0.76))
        s.win(seg,0.5,2.4,1.0,2.9); s.win(seg,0.5,1.8,4.15,4.95)
        s.box(-1.1,1.1,vv+sgn*0.80,vv+sgn*0.86,5.0,5.45,mat='trim')
    s.chimney(U0+5.0,V1-1.8,4.2,6.3,0.8,mat='accent')
    s.brackets(Bk,3.85,n=12); s.brackets(F,3.85,n=12)
    s.box(U0+1.0,U0+5.2,V1-0.4,V1+0.9,0,0.85,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 6.4m from nomination dimensions/storeys + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-0)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

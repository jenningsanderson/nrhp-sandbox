#!/usr/bin/env python3
"""Masonic Temple (86001164), 212 N. Fourth St., Kingman.
Evidence: 1939 Masonic Temple, Federal Moderne (WPA Moderne), 2 stories 110x50ft, concrete, flat built-up roof flat parapet, steel casement 4-lite in row with 2-lite over front, recessed double doors center, circular windows at 2nd story over entry, concrete hoods over windows, pilasters at entry, carved door frames (inventory pp.1-2 + extra photo pages, photo NE). Text not digitized.
MATCH: score106.7 point-in-footprint named Masonic Lodge area383 rect13.8x27.9. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.8m at -97.5deg, v depth 27.9m, front facade at +v; openings only on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001164"; NAME='Masonic Temple'; GERS="eee08939-6b55-4531-8d1b-4097aa7c21ac"
ANG=-97.55; EAVE=7.4; TOTAL=8.0; W=13.8; D=33.5; CU=0.0; CV=0.0
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.23,0.25,0.27,1]; TEXTURE="stucco"
ANCHOR=(-114.05252704,35.19021822)
FOOTPRINTS=[
 {'gersId': 'eee08939-6b55-4531-8d1b-4097aa7c21ac', 'version': 1, 'outline': [[-114.0523976, 35.1902543], [-114.0527011, 35.1902874], [-114.0527212, 35.1901641], [-114.0524177, 35.190131], [-114.0523976, 35.1902543]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e498767b5a835cc03136be405a984140a53d6f745f835cc0a2eb67565b9841409373bdc85f835cc0c72f174c57984140d2cec4cf5a835cc0577a6d3656984140e498767b5a835cc03136be405a984140",-114.05252704,35.19021822)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (flat roof, 2 floor(s))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,EAVE-0.25,EAVE+0.15,mat='roof'); s.band(U0,U1,V0,V1,EAVE-0.55,EAVE-0.25,mat='trim',off=0.07)
    # Stage 2: openings/features on modelled walls (front bays [0.18, 0.82], door t=0.5, 6 side bays/floor)
    s.win(F,0.18,0.95,0.95,2.60,'rect')
    s.win(F,0.82,0.95,0.95,2.60,'rect')
    s.win(Lf,0.14,0.9,0.95,2.60,'rect')
    s.win(Lf,0.29,0.9,0.95,2.60,'rect')
    s.win(Lf,0.43,0.9,0.95,2.60,'rect')
    s.win(Lf,0.57,0.9,0.95,2.60,'rect')
    s.win(Lf,0.71,0.9,0.95,2.60,'rect')
    s.win(Lf,0.86,0.9,0.95,2.60,'rect')
    s.win(Rt,0.14,0.9,0.95,2.60,'rect')
    s.win(Rt,0.29,0.9,0.95,2.60,'rect')
    s.win(Rt,0.43,0.9,0.95,2.60,'rect')
    s.win(Rt,0.57,0.9,0.95,2.60,'rect')
    s.win(Rt,0.71,0.9,0.95,2.60,'rect')
    s.win(Rt,0.86,0.9,0.95,2.60,'rect')
    s.win(Bk,0.3,0.9,0.95,2.60,'rect'); s.win(Bk,0.7,0.9,0.95,2.60,'rect')
    s.win(F,0.18,0.95,4.65,6.30,'rect')
    s.win(F,0.82,0.95,4.65,6.30,'rect')
    s.win(Lf,0.14,0.9,4.65,6.30,'rect')
    s.win(Lf,0.29,0.9,4.65,6.30,'rect')
    s.win(Lf,0.43,0.9,4.65,6.30,'rect')
    s.win(Lf,0.57,0.9,4.65,6.30,'rect')
    s.win(Lf,0.71,0.9,4.65,6.30,'rect')
    s.win(Lf,0.86,0.9,4.65,6.30,'rect')
    s.win(Rt,0.14,0.9,4.65,6.30,'rect')
    s.win(Rt,0.29,0.9,4.65,6.30,'rect')
    s.win(Rt,0.43,0.9,4.65,6.30,'rect')
    s.win(Rt,0.57,0.9,4.65,6.30,'rect')
    s.win(Rt,0.71,0.9,4.65,6.30,'rect')
    s.win(Rt,0.86,0.9,4.65,6.30,'rect')
    s.win(Bk,0.3,0.9,4.65,6.30,'rect'); s.win(Bk,0.7,0.9,4.65,6.30,'rect')
    s.win(F,0.5,1.15,0.25,2.55,'door')
    s.win(Bk,0.5,1.05,0.25,2.45,'door')
    # Stage 3: porch/features/materials refinement
    s.win(F,0.5,1.1,5.2,6.3,'disc')  # circular window over entry
    s.band(U0,U1,V0,V1,7.15,7.4,mat='trim',off=0.09)
    s.box(CU-1.8,CU+1.8,V1,V1+0.35,0,3.4,mat='trim')  # recessed entry surround
    s.band(U0,U1,V0,V1,0.0,0.45,mat='trim',off=0.05)  # foundation band
    # Stage 5 fix (judge largest discrepancy): depth extended toward 110ft plan, front pilasters, concrete hoods over casement rows, paired circular windows, carved-frame recessed double doors
    for _u in (U0+0.3,-3.4,3.4,U1-0.3): s.box(_u-0.3,_u+0.3,V1-0.05,V1+0.34,0,EAVE,mat='trim')  # entry pilasters
    for _t in (0.16,0.34,0.66,0.84):
        s.win(F,_t,1.45,1.05,3.0,'rect'); s.win(F,_t,1.45,4.35,6.3,'rect')  # steel casement rows
        _u=U0+_t*W; s.box(_u-0.95,_u+0.95,V1-0.05,V1+0.6,3.04,3.3,mat='trim'); s.box(_u-0.95,_u+0.95,V1-0.05,V1+0.6,6.34,6.6,mat='trim')  # concrete hoods
    s.win(F,0.38,0.95,5.15,6.25,'disc'); s.win(F,0.62,0.95,5.15,6.25,'disc')  # circular windows over entry
    s.box(CU-1.55,CU-1.15,V1,V1+0.42,0,3.6,mat='accent'); s.box(CU+1.15,CU+1.55,V1,V1+0.42,0,3.6,mat='accent')  # carved door frame
    s.box(CU-1.55,CU+1.55,V1,V1+0.42,3.35,3.75,mat='accent')
    s.win(F,0.5,2.1,0.2,3.35,'door')  # recessed double doors
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 8.0m from inventory stories/form and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Photos PDF (Arizona inventory form)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

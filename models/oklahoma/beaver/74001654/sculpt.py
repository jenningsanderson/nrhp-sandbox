#!/usr/bin/env python3
"""Lane Cabin (74001654), Main St. and Ave. C, Beaver City.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-ok1-2). 1880 sod house, original outside 20 ft E-W x 30 ft N-S, side walls 7 ft, gable comb 14 ft; two frame rooms added east, roof extended over original, cement stucco inside/out, darker stucco over sod north gable; photo: long stucco gabled block, door + two windows long side, exposed log-like corner stacks.
MATCH: nearest 21.7 m2 (3.9x5.7) rejected as shed/outbuilding; chosen 64.5 m2 5.8x11.2 m score 35.5 dist 4.5 fits 20 ft width + 30 ft sod house + east addition length; identity_held reassigned by size. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 5.8m, v north depth 11.2m, centre offset (0.0,0.0) from anchor; front facade at -v (south) unless noted in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="74001654"; NAME="Lane Cabin"; GERS="9fadb70c-af4c-4438-b01a-2979ecb1b1a2"
ANG=0.0; EAVE=2.4; TOTAL=4.3; W=5.8; D=11.2; CU=0.0; CV=0.0
WALL=[0.62, 0.55, 0.45, 1]; ROOF=[0.45, 0.4, 0.34, 1]; ACCENT=[0.3, 0.24, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-100.51801022,36.81751700)
FOOTPRINTS=[
 {'gersId': '9fadb70c-af4c-4438-b01a-2979ecb1b1a2', 'version': 2, 'outline': [[-100.5179776, 36.8175675], [-100.5180423, 36.8175677], [-100.5180428, 36.8174665], [-100.5179782, 36.8174663], [-100.5179776, 36.8175675]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e003858b262159c0e162450da6684240751ce49a272159c00ae2f20ea668424069fbfc9c272159c0ad8905bea26842409f42098e262159c0830a58bca2684240e003858b262159c0e162450da6684240",-100.51801022,36.81751700)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V0),(U1,V0)); Bk=((U1,V1),(U0,V1)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.35)
    for t in (0.14,0.66,0.88): s.win(Rt,t,0.95,0.75,2.05)
    s.win(Rt,0.40,1.05,0.05,2.1,'door')
    for t in (0.3,0.7): s.win(Lf,t,0.9,0.8,2.0)
    s.win(F,0.5,0.9,0.8,2.0); s.win(Bk,0.5,1.0,0.05,2.1,'door')
    s.band(U0,U1,V0,V1,0,0.35,mat='accent',off=0.04)
    # exposed log-like corner stacks from photo; no chimney (undocumented)
    for uu in (U0,U1):
     for vv in (V0,V1):
      for i in range(6):
       w=0.34 if i%2==0 else 0.26
       s.box(uu-w/2,uu+w/2,vv-w/2,vv+w/2,i*0.4,i*0.4+0.34,mat='accent')
    # darker stucco over sod portion / north gable end
    s.box(U0+0.05,U1-0.05,V1-0.07,V1+0.02,0.35,EAVE,mat='accent')
    s.box(U0+0.7,U1-0.7,V1-0.05,V1+0.02,EAVE,TOTAL-0.55,mat='accent')
    s.steps(Rt,0.40,w=1.5,top=0.25,n=1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.4m/total 4.3m from nomination dimensions/form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Gate School (99001087), Jct. of 4th and Texas, Gate.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-ok1-2). 1937-38 WPA single-story yellow-brick school, L footprint, gymnasium base with barrel-arch roof, flat roof behind parapet concrete cap, darker brick base courses, south central recessed paired doors transom + bronze WPA shield, large paired 1/1 windows south, tiered six-part classroom/gym windows, rear original red-brick body parget-coated with corbelled cap + 3 square piers, 1959 concrete-block north addition lower, 1947 clay-tile/stucco shop east, two 7 ft yellow-brick entrance piers; photo viewed.
MATCH: score 61.9 dist 3.1 exact name 'Gate School', multipolygon 2550 m2 in 3 parts (main L, gym west, shop east) modelled as three masses; identity confident, footprint complex/multipolygon. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 38.0m, v north depth 49.0m, centre offset (7.800000000000001,8.399999999999999) from anchor; front facade at -v (south) unless noted in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="99001087"; NAME="Gate School"; GERS="d126bab6-779e-4d2b-affc-4b2698a2ed87"
ANG=0.0; EAVE=4.8; TOTAL=7.6; W=38.0; D=49.0; CU=7.800000000000001; CV=8.399999999999999
WALL=[0.76, 0.64, 0.42, 1]; ROOF=[0.62, 0.6, 0.56, 1]; ACCENT=[0.55, 0.3, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-100.05717800,36.85484803)
FOOTPRINTS=[
 {'gersId': 'd126bab6-779e-4d2b-affc-4b2698a2ed87', 'version': 2, 'outline': [[-100.0570761, 36.8548768], [-100.0570741, 36.8550554], [-100.0570821, 36.8550555], [-100.0570811, 36.8551424], [-100.0573017, 36.855144], [-100.0573067, 36.8547046], [-100.0570822, 36.854703], [-100.0570818, 36.8547434], [-100.0568732, 36.8547419], [-100.0568717, 36.8548753], [-100.0570761, 36.8548768]]},
]
MU0,MU1,MV0,MV1=[-11.2, 26.8, -16.1, 32.9]
GU0,GU1,GV0,GV1=[-43.2, -15.2, -32.1, 14.9]
SU0,SU1,SV0,SV1=[31.8, 41.8, 10.9, 20.9]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010600000003000000010300000001000000090000007940d994ab0359c0f6549808656d424096fac3e0ab0359c0f6549808656d4240eaf81ee4ab0359c0f68b2320706d42402375f16db00359c0a38dc81c706d4240cf76966ab00359c0dee4b7e8646d42404634cbafb00359c0dee4b7e8646d4240b274f4aeb00359c0bcd28d0b626d424019219793ab0359c0a490bf0f626d42407940d994ab0359c0f6549808656d42400103000000010000000b00000087b88322a70359c0f80d5d9a6c6d4240b63c201aa70359c054a29174726d4240f82bae3ba70359c0e9616875726d4240106e7c37a70359c023b6604e756d424055e0bfd4aa0359c071afcc5b756d4240de95b8e9aa0359c0d15ed8f5666d4240c28b193ca70359c084656ce8666d4240990c6c3aa70359c065bc523b686d424035817dcfa30359c0ad82bd2e686d424059e432c9a30359c040d4c78d6c6d424087b88322a70359c0f80d5d9a6c6d424001030000000100000005000000139d6516a10359c0622ea9da6e6d42403c1c1318a10359c0e4761ecb716d4240ee8f9cf1a20359c025389ac8716d4240c410efefa20359c0a4ef24d86e6d4240139d6516a10359c0622ea9da6e6d4240",-100.05717800,36.85484803)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V0),(U1,V0)); Bk=((U1,V1),(U0,V1)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # offsets set in build() from multipolygon parts relative anchor (see CU/CV overrides below)
    s.walls(MU0,MU1,MV0,MV1,0,EAVE)
    s.box(MU0,MU1,MV0,MV1,EAVE,5.15,mat='wall')
    s.walls(GU0,GU1,GV0,GV1,0,5.4)
    s.roof_hip(GU0,GU1,GV0,GV1,5.4,TOTAL,5.0,over=0.25)
    s.walls(SU0,SU1,SV0,SV1,0,3.8)
    s.roof_gable(SU0,SU1,SV0,SV1,3.8,5.2,axis='u',over=0.3)
    MF=((MU0,MV0),(MU1,MV0)); MB=((MU1,MV1),(MU0,MV1)); ML=((MU0,MV1),(MU0,MV0)); MR=((MU1,MV0),(MU1,MV1))
    s.win(MF,0.5,2.2,0.1,3.2,'door')
    for t in (0.18,0.34,0.70,0.86): s.win(MF,t,2.4,1.2,3.9)
    for t in (0.2,0.4,0.6,0.8): s.win(ML,t,1.6,1.1,4.1); s.win(MR,t,1.6,1.1,4.1)
    GF=((GU0,GV0),(GU1,GV0)); GB=((GU1,GV1),(GU0,GV1))
    for t in (0.16,0.32,0.48,0.64,0.80,0.92): s.win(GF,t,1.5,2.0,4.8); s.win(GB,t,1.5,2.0,4.8)
    s.band(MU0,MU1,MV0,MV1,0,0.9,mat='accent',off=0.05)
    s.band(MU0,MU1,MV0,MV1,4.55,4.8,mat='trim',off=0.08)
    s.box((MU0+MU1)/2-0.45,(MU0+MU1)/2+0.45,MV0-0.12,MV0+0.02,3.55,4.25,mat='accent')
    s.steps(MF,0.5,w=2.8,top=0.3,n=2)
    for du in (-3.2,3.2): s.box((MU0+MU1)/2+du-0.3,(MU0+MU1)/2+du+0.3,MV0-4.3,MV0-3.7,0,2.15,mat='wall')
    s.chimney(MU0+4,MV1-4,4.8,6.4,0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8m/total 7.6m from nomination dimensions/form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

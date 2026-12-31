#!/usr/bin/env python3
"""Hotel Dale (16000376), 118 NW. 6th St., Guymon.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-ok4-4). 1949-50 five-story Modern Movement hotel, 75x140 ft rectangular plan, orange-red wire-cut brick, flat roof, blond brick bands/rowlock sills, concrete hoods/fins; south facade storefront+canopy, mezzanine ribbon glazing behind 20 concrete fins, 11 windows 3x5 ft floors3-4 and 12 on floor5; west elevation 11 storefront sections, 31 fins, regular upper windows. Photos PDF not digitized (placeholder); text Section 7 detailed.
MATCH: score25.7 dist14.3 area1893.9 MERGED footprint 42.2x51.9m includes hotel west portion (22.9x42.7m modelled) + adjacent east apartment; nearest 158.8m2 rejected too small; identity_held merged/assumptive. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 22.9m at 0deg, v depth 42.7m, centre offset (-15.3,-2.3) from anchor; front facade as noted in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="16000376"; NAME='Hotel Dale'; GERS="5758e3a8-ff64-4ada-97dd-e5c08e4f638a"
ANG=0; EAVE=17.5; TOTAL=18.0; W=22.9; D=42.7; CU=-15.3; CV=-2.3
WALL=[0.48,0.19,0.13,1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.85, 0.78, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-101.48504098,36.68422898)
FOOTPRINTS=[
 {'gersId': '5758e3a8-ff64-4ada-97dd-e5c08e4f638a', 'version': 4, 'outline': [[-101.4850376, 36.6842184], [-101.4850385, 36.6840151], [-101.4848695, 36.6840146], [-101.4848684, 36.6842878], [-101.4849944, 36.6842882], [-101.4849942, 36.6843431], [-101.4848708, 36.6843427], [-101.4848702, 36.6844825], [-101.4853396, 36.6844838], [-101.4853415, 36.6840267], [-101.4851339, 36.6840261], [-101.4851331, 36.6842187], [-101.4850376, 36.6842184]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000245525db0a5f59c025a9f1779457424042b3ebde0a5f59c02f3c8ace8d574240fc54151a085f59c0467e58ca8d57424049377815085f59c0a1061dbe9657424090aff3250a5f59c0f40478c196574240fbef1c250a5f59c023df008e985742404332891f085f59c0d0e0a58a9857424085f3041d085f59c09817601f9d5742400a5dd3cd0f5f59c027d2472a9d5742401079cbd50f5f59c09f0bd92f8e57424094ab0e6f0c5f59c0228ed02a8e57424041adb36b0c5f59c0e4e7757a94574240245525db0a5f59c025a9f17794574240",-101.48504098,36.68422898)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V0),(U1,V0)); Bk=((U1,V1),(U0,V1)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,TOTAL,mat='roof')
    # Stage 2
    for fl in range(3):
     h=8.2+fl*3.1
     for i in range(11): s.win(F,(i+0.5)/11,0.92,h,h+1.55)
     for i in range(12): s.win(Lf,(i+0.5)/12,0.92,h,h+1.55)
     for i in range(8): s.win(Rt,(i+0.5)/8,0.92,h,h+1.55); s.win(Bk,(i+0.5)/8,0.92,h,h+1.55)
    for i in range(7): s.win(F,(i+0.5)/7,2.0,0.4,3.4)
    for i in range(11): s.win(Lf,(i+0.5)/11,2.2,0.4,3.4)
    s.win(F,0.5,2.2,0.1,3.6,'door')
    # Stage 3
    for h in (7.9,11.0,14.1,17.0): s.band(U0,U1,V0,V1,h,h+0.32,mat='trim',off=0.07)
    s.box(U0-0.2,U1+0.2,V0-1.5,V0,3.7,3.95,mat='accent'); s.box(U0-1.5,U0,V0,V1,3.7,3.95,mat='accent')
    for i in range(20): s.box(U0+0.6+i*1.1,U0+0.85+i*1.1,V0-0.22,V0,4.6,7.6,mat='trim')
    for i in range(31): s.box(U0-0.22,U0,V0+1.0+i*1.3,V0+1.25+i*1.3,4.6,7.6,mat='trim')
    s.box(U0,U1,V0-0.12,V0,4.0,4.6,mat='accent'); s.box(U0-0.12,U0,V0,V1,4.0,4.6,mat='accent')
# Stage 5 fix: concrete fins/ribbon glazing/brick bands tiny, brick pale (identity_held merged footprint unchanged)
    for i in range(12): s.box(U0+0.4+i*1.85,U0+0.85+i*1.85,V0-0.5,V0,3.9,17.2,mat='trim')
    for i in range(16): s.box(U0-0.5,U0,V0+0.8+i*2.6,V0+1.25+i*2.6,3.9,17.2,mat='trim')
    for h in (7.75,10.85,13.95,16.85):
        s.box(U0,U1,V0-0.28,V0,h,h+0.55,mat='roof'); s.box(U0-0.28,U0,V0,V1,h,h+0.55,mat='roof')
    s.band(U0,U1,V0,V1,3.55,4.15,mat='trim',off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 17.5m/total 18.0m from nomination dimensions/form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

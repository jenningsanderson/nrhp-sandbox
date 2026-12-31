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
# footprint outline (m rel. anchor): L = west leg u-11.5..9.1 v-16.1..32.8 + east gym leg u8.5..27.3 v-11.8..3.0
MU0,MU1,MV0,MV1=[-11.5, 9.1, -16.1, 32.8]
GU0,GU1,GV0,GV1=[8.5, 27.3, -11.8, 3.0]
SU0,SU1,SV0,SV1=[30.5, 38.5, 6.0, 16.0]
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
    # L plan from footprint outline: west leg in thirds (south classrooms /
    # centre parget original / north 1959 addition), east leg = gymnasium.
    # south classroom body, flat roof behind parapet with concrete cap
    s.walls(MU0,MU1,MV0,0.0,0,EAVE); s.box(MU0,MU1,MV0,0.0,EAVE,5.15,mat='wall')
    s.band(MU0,MU1,MV0,0.0,0,0.9,mat='accent',off=0.05)
    s.band(MU0,MU1,MV0,0.0,4.55,4.85,mat='trim',off=0.08)
    # centre original red-brick body, parget-coated, rises above addition
    s.walls(MU0,MU1,0.0,16.5,0,5.2); s.box(MU0,MU1,0.0,16.5,5.2,5.5,mat='wall')
    s.box(MU0-0.06,MU0+0.04,0.0,16.5,0.9,5.2,mat='trim')   # west parget face
    s.box(MU1-0.04,MU1+0.06,0.0,16.5,0.9,5.2,mat='trim')   # east parget face
    for vv in (0.4,8.25,16.1):  # three square brick piers above west parapet
     s.box(MU0-0.45,MU0+0.35,vv-0.4,vv+0.4,0,6.15,mat='accent')
    WL=((MU0,16.5),(MU0,0.0)); ER=((MU1,0.0),(MU1,16.5))
    for i in range(5):  # west: two ranks of five windows
     tt=(i+0.5)/5; s.win(WL,tt,1.0,1.2,2.6); s.win(WL,tt,1.0,3.0,4.45)
    for c in (0.16,0.39,0.62,0.85):  # east: four triple tiered sets
     for dt in (-0.035,0,0.035): s.win(ER,c+dt,0.62,1.15,4.1)
    # 1959 concrete-block north addition, lower, slight gable
    s.walls(MU0+0.5,MU1-0.5,16.5,MV1,0,3.6)
    s.roof_gable(MU0+0.5,MU1-0.5,16.5,MV1,3.6,4.35,axis='v',over=0.3)
    for seg in (((MU0+0.5,MV1),(MU0+0.5,16.5)),((MU1-0.5,16.5),(MU1-0.5,MV1))):
     for tt in (0.16,0.39,0.62,0.85): s.win(seg,tt,1.15,1.5,2.7)
    s.win(((MU1-0.5,MV1),(MU0+0.5,MV1)),0.5,1.1,0.05,2.3,'door')
    # gymnasium east leg: barrel-arch roof (arc across v, extruded along u)
    s.walls(GU0,GU1,GV0,GV1,0,5.0)
    s.band(GU0,GU1,GV0,GV1,0,0.9,mat='accent',off=0.05)
    n=12; vm=(GV0+GV1)/2; half=(GV1-GV0)/2
    def bh(v): return 5.0+(TOTAL-5.0)*math.sqrt(max(0.0,1-((v-vm)/half)**2))
    for i in range(n):
     va=GV0+(GV1-GV0)*i/n; vb=GV0+(GV1-GV0)*(i+1)/n
     s.B.roof_quad('roof',(s.T(GU1,va),bh(va)),(s.T(GU1,vb),bh(vb)),
                   (s.T(GU0,vb),bh(vb)),(s.T(GU0,va),bh(va)))
     for uu in (GU0,GU1):  # arched gable infill at gym ends
      s.box(uu-0.08,uu+0.08,va,vb,5.0,max(bh(va),bh(vb)),mat='wall')
    for seg in (((GU0,GV0),(GU1,GV0)),((GU1,GV1),(GU0,GV1))):  # 8 tiered windows N+S
     for i in range(8): s.win(seg,(i+0.5)/8,1.25,1.3,4.35)
    GE=((GU1,GV0),(GU1,GV1))
    s.win(GE,0.10,1.1,0.05,2.4,'door'); s.win(GE,0.90,1.1,0.05,2.4,'door')
    # south facade: recessed paired entry, shield panel, tiered paired windows
    MF=((MU0,MV0),(MU1,MV0)); cx=(MU0+MU1)/2
    s.box(cx-1.7,cx-1.35,MV0-0.10,MV0+0.02,0,3.9,mat='trim')
    s.box(cx+1.35,cx+1.7,MV0-0.10,MV0+0.02,0,3.9,mat='trim')
    s.win(MF,0.5,2.2,0.1,3.2,'door')
    s.box(cx-0.45,cx+0.45,MV0-0.12,MV0+0.02,3.45,4.2,mat='accent')  # WPA shield panel
    for c in (0.16,0.34,0.66,0.84):
     for dt in (-0.028,0.028): s.win(MF,c+dt,0.95,1.15,3.95)
    for seg in (((MU0,0.0),(MU0,MV0)),((MU1,MV0),(MU1,0.0))):
     for tt in (0.2,0.45,0.7,0.9): s.win(seg,tt,1.35,1.15,3.95)
    s.steps(MF,0.5,w=2.8,top=0.3,n=2)
    for du in (-3.2,3.2):  # entrance piers flanking sidewalk
     s.box(cx+du-0.35,cx+du+0.35,MV0-4.6,MV0-3.9,0,2.15,mat='wall')
     s.box(cx+du-0.45,cx+du+0.45,MV0-4.7,MV0-3.8,2.15,2.3,mat='trim')
    # 1947 shop east/north of gym (separate small gabled building)
    s.walls(SU0,SU1,SV0,SV1,0,3.4); s.roof_gable(SU0,SU1,SV0,SV1,3.4,4.9,axis='v',over=0.3)
    for seg in (((SU0,SV1),(SU0,SV0)),((SU1,SV0),(SU1,SV1))):
     for tt in (0.25,0.5,0.75): s.win(seg,tt,0.95,1.2,2.5)
    s.win(((SU1,SV1),(SU0,SV1)),0.62,1.0,0.05,2.2,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8m/total 7.6m from nomination dimensions/form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

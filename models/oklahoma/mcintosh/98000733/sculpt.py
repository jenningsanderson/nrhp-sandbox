#!/usr/bin/env python3
"""Checotah City Hall (98000733), 201 N. Broadway, Checotah.
Evidence read/viewed: 1916 two-story flat-roof red-brick Commercial Style Checotah City Hall, west facade 43 ft symmetrical, south elevation 68 ft, brown vitrified brick decorative vertical bay divisions/corner piers/parapet panels, concrete sills, CITY HALL stone nameplate, paired sash windows continuous lintels, two west entries, south four bays with former fire-truck opening, stone-capped parapet piers; 1960s one-story garage east not modelled; photos show corner brick block + lower garage.
MATCH: point-in-footprint score 90.0 area 249.1 m2 12.7x20.5 m = nomination 43x68 ft; frame swapped front west short end. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 12.7m at 254.1deg, v depth 20.5m, centre offset (1.83,0.26) from anchor; front facade at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="98000733"; NAME="Checotah City Hall"; GERS="e0201e38-73d4-42b4-8546-bf5466252bbc"
ANG=254.1; EAVE=7.3; TOTAL=8.1; W=12.7; D=20.5; CU=1.83; CV=0.26
WALL=[0.42, 0.16, 0.11, 1]; ROOF=[0.34, 0.32, 0.31, 1]; ACCENT=[0.42, 0.3, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-95.52244427,35.47113923)
FOOTPRINTS=[
 {'gersId': 'e0201e38-73d4-42b4-8546-bf5466252bbc', 'version': 1, 'outline': [[-95.5223582, 35.4710424], [-95.522322, 35.4711451], [-95.5224387, 35.4711723], [-95.5224361, 35.4711797], [-95.5225359, 35.471203], [-95.5225747, 35.4710929], [-95.5223582, 35.4710424]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000097316516ee157c0c2830b1e4bbc4140cefe40b96de157c0d8158e7b4ebc41408baabaa26fe157c0fba3b95f4fbc4140fcefd2976fe157c00105cd9d4fbc4140195f6a3a71e157c07863416150bc4140e48d27dd71e157c05c70abc54cbc4140097316516ee157c0c2830b1e4bbc4140",-95.52244427,35.47113923)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+.3,mat='roof')
    for t in [.18,.38,.62,.82]: s.win(F,t,1.15,4.3,6.5)
    for t in (.38,.62): s.win(F,t,1.2,.95,3.2)
    for t in (.14,.86): s.win(F,t,1.35,.15,3.25,'door')
    for t in [.14,.38,.62,.86]: s.win(Rt,t,1.2,4.3,6.5); s.win(Rt,t,1.15,.95,3.2)
    s.win(Rt,.5,2.6,.15,3.4,'door')
    for t in (.3,.7): s.win(Lf,t,1.0,4.3,6.4); s.win(Bk,t,1.0,4.3,6.4)
    s.band(U0,U1,V0,V1,6.9,7.3,mat='accent',off=.09)
    s.band(U0,U1,V0,V1,3.45,3.8,mat='accent',off=.07)
    for u in (U0+.45,U1-.45): s.box(u-.4,u+.4,V1,V1+.22,0,EAVE+.55,mat='wall')
    s.box(CU-1.35,CU+1.35,V1,V1+.16,6.15,6.85,mat='trim')
    # stage-5 fix: flat parapet panels, CITY HALL nameplate, brown-brick piers/bay divisions, deeper brick
    s.box(U0-.15,U1+.15,V0-.15,V1+.15,EAVE+.25,EAVE+.7,mat='wall')
    s.box(U0+1,U1-1,V0+1,V1-1,EAVE+.65,EAVE+.82,mat='roof')
    for u in [U0+.5+i*(W-1)/4 for i in range(5)]:
     s.box(u-.4,u+.4,V1,V1+.26,0,EAVE+.65,mat='accent'); s.box(u-.52,u+.52,V1,V1+.34,EAVE+.6,EAVE+.95,mat='trim')
    s.box(CU-2.0,CU+2.0,V1+.05,V1+.3,6.05,6.95,mat='trim')
    for i in range(4):
     u=CU-1.35+i*.9; s.box(u-.28,u+.28,V1+.3,V1+.42,6.3,6.7,mat='accent')
    for v in [V0+2+i*(D-4)/4 for i in range(5)]: s.box(U1,V1+.26,v-.4,v+.4,0,EAVE+.6,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.3m/total 8.1m from nomination form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

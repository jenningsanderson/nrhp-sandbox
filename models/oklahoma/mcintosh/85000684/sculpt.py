#!/usr/bin/env python3
"""Cooper, C. L., Building (85000684), 5B and Harrison, Eufaula.
Evidence read/viewed: C.L. Cooper Building: two-story detached 20x60 ft common-bond red-brick commercial, sloping roof stepped parapet two sides, one-bay west facade framed by two-story pilasters, pair panelled doors + pair 2/2 sash first floor (weatherboard infill), pair 3/2 metal windows second with segmental arches/bricked transoms, south side five second-floor 2/2 windows, rear door + bricked windows, toothed cornice; photos show narrow front, long blank-ish side.
MATCH: score 38.7 dist 1.3 m, footprint 6.0 m wide = 20 ft facade, 15.3 m deep vs 60 ft; frame swapped front short end. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 6.0m at 88.2deg, v depth 15.3m, centre offset (0.0,-0.0) from anchor; front facade at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85000684"; NAME="Cooper, C. L., Building"; GERS="8ce44e90-3aaa-4721-be82-019a8c5df258"
ANG=88.2; EAVE=7.0; TOTAL=7.9; W=6.0; D=15.3; CU=0.0; CV=-0.0
WALL=[0.42, 0.16, 0.11, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.8, 0.74, 0.64, 1]; TEXTURE="brick"
ANCHOR=(-95.58000045,35.28438645)
FOOTPRINTS=[
 {'gersId': '8ce44e90-3aaa-4721-be82-019a8c5df258', 'version': 2, 'outline': [[-95.5800838, 35.284416], [-95.5800859, 35.2843613], [-95.5799171, 35.2843569], [-95.579915, 35.2844116], [-95.5800838, 35.284416]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001f7ccd1720e557c0c53a55be67a44140ba579c2020e557c0c0df79f365a4414009b99c5c1de557c02bf290ce65a441406eddcd531de557c0304d6c9967a441401f7ccd1720e557c0c53a55be67a44140",-95.58000045,35.28438645)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+.3,mat='roof')
    s.box(U0-.1,U1+.1,V1-.25,V1+.12,EAVE,EAVE+.85,mat='wall')
    for t in (.3,.7): s.win(F,t,.95,.35,3.0,'door'); s.win(F,t,.95,4.3,6.4,'arch')
    for t in [.16,.34,.52,.70,.88]: s.win(Rt,t,.9,4.3,6.3,'arch')
    s.win(Bk,.5,1.05,.15,2.7,'door'); s.win(Bk,.72,.7,3.2,4.1,'arch')
    for u in (U0+.3,U1-.3): s.box(u-.26,u+.26,V1,V1+.16,0,EAVE+.8,mat='wall')
    s.band(U0,U1,V0,V1,6.65,6.95,mat='accent',off=.07)
    # stage-5 fix: stepped parapet, toothed cornice, pilaster west front, south windows, deeper brick
    for i,hh in enumerate((7.75,8.25,8.7)):
     ww=1.5-i*.4; s.box(CU-ww,CU+ww,V1-.28,V1+.16,EAVE,hh,mat='wall')
    for u in [U0+.45+i*(W-.9)/7 for i in range(8)]: s.box(u-.17,u+.17,V1,V1+.22,6.55,6.95,mat='accent')
    for u in (U0+.32,U1-.32):
     s.box(u-.34,u+.34,V1,V1+.24,0,EAVE+.75,mat='wall'); s.box(u-.45,u+.45,V1,V1+.3,6.8,7.15,mat='accent')
    for t in [.16,.34,.52,.70,.88]: s.win(Rt,t,1.15,4.15,6.5,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 7.9m from nomination form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

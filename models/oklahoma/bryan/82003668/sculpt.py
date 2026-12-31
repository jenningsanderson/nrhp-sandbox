#!/usr/bin/env python3
"""Wilson, J. L., Building (82003668), 202 W. Evergreen St., Durant.
Evidence read/viewed: 1901 J.L. Wilson Building two-story rusticated ashlar masonry approx 54 ft wide x 90 ft long faces south painted grey, first-floor display glass + recessed entry, wood awning full front with clerestory above, second floor/corner/cornice pressed tin, tin pilasters between single-sash windows wooden casements, ornate cornice; photos show corner stone/tin commercial block, sign band, paired colonnettes.
MATCH: REJECTED top candidate 7e023bd6 (492 m2 40.9 m long merged, dist 13.7) and east strip; chose b6be3cc9 dist 14.6 m area 412 m2 vs nomination approx 452 m2; score 25.4; identity_held reassigned. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 28.5m at 165.9deg, v depth 24.9m, centre offset (-3.28,-0.44) from anchor; front facade at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82003668"; NAME="Wilson, J. L., Building"; GERS="b6be3cc9-6f3d-44a7-8a03-9d7c5f92806f"
ANG=165.9; EAVE=7.6; TOTAL=8.7; W=28.5; D=24.9; CU=-3.28; CV=-0.44
WALL=[0.66, 0.62, 0.56, 1]; ROOF=[0.38, 0.35, 0.32, 1]; ACCENT=[0.84, 0.8, 0.72, 1]; TEXTURE="stone"
ANCHOR=(-96.38032054,33.99097657)
FOOTPRINTS=[
 {'gersId': 'b6be3cc9-6f3d-44a7-8a03-9d7c5f92806f', 'version': 4, 'outline': [[-96.3803148, 33.9909611], [-96.3801409, 33.9909245], [-96.3801022, 33.9910511], [-96.380271, 33.9910866], [-96.380294, 33.9910113], [-96.380424, 33.9910387], [-96.3804455, 33.9909685], [-96.3804239, 33.990964], [-96.3804462, 33.9908908], [-96.3803429, 33.9908691], [-96.3803148, 33.9909611]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000d30be313571858c0d90d36d0d7fe4040cf577f3a541858c00f27309dd6fe4040cf882d98531858c019952fc3dafe404080272d5c561858c07e40fbecdbfe40405d37a5bc561858c0b4bb5175d9fe404044a7e7dd581858c001c92a5bdafe4040431a1538591858c0df6e490ed8fe404079477cdd581858c0b5c189e8d7fe4040ccb8043b591858c022f47d82d5fe40400331bf89571858c0f88e75ccd4fe4040d30be313571858c0d90d36d0d7fe4040",-96.38032054,33.99097657)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+.3,mat='roof')
    for t in [.12,.28,.44,.60,.76,.90]: s.win(F,t,1.15,4.5,6.9)
    for t in [.16,.38,.68,.88]: s.win(F,t,2.3,.3,3.15)
    s.win(F,.53,1.6,.15,3.15,'door')
    for seg in (Lf,Rt):
     for t in [.2,.45,.7,.9]: s.win(seg,t,1.05,4.5,6.8)
    for t in (.3,.6,.85): s.win(Bk,t,1.05,4.5,6.8)
    s.box(U0+.3,U1-.3,V1,V1+1.35,3.35,3.55,mat='accent')
    s.box(U0,U1,V1,V1+.16,3.55,4.25,mat='trim')
    s.band(U0,U1,V0,V1,7.15,7.65,mat='trim',off=.12)
    for u in [U0+1.4+i*(W-2.8)/6 for i in range(7)]: s.column(u,V1+.16,4.25,7.15,.13)
    # stage-5 fix: display glass, wood awning/clerestory, pressed-tin pilasters/cornice, sign band
    for t in [.14,.34,.68,.88]: s.win(F,t,3.1,.25,3.25)
    s.box(U0+.2,U1-.2,V1,V1+1.85,3.3,3.62,mat='accent')
    s.box(U0+.4,U1-.4,V1+.1,V1+.34,3.62,4.45,mat='trim')
    s.box(U0,U1,V1+.05,V1+.34,6.85,7.45,mat='accent')
    for u in [U0+1.2+i*(W-2.4)/7 for i in range(8)]:
     s.column(u,V1+.28,4.3,7.2,.24); s.box(u-.36,u+.36,V1+.05,V1+.42,7.05,7.45,mat='trim')
    s.band(U0,U1,V0,V1,7.35,7.85,mat='trim',off=.18)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.7m from nomination form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

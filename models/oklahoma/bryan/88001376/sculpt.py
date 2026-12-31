#!/usr/bin/env python3
"""Caddo Community Building (88001376), E. Buffalo St., Caddo.
Evidence read/viewed: 1936 WPA Caddo Community Building single-story essentially rectangular 58x71 ft with offsets, rusticated coursed native sandstone, intersecting gable roofs with valleys, wood sash windows by twos concrete sills/lintels, front entry covered by roof extension, ramp; photos show stone gabled front, paired windows, cross-gable wing.
MATCH: nearest 10.5 m score 29.5, footprint 20.5x23.5 m area 428 m2 vs nomination 17.7x21.6 m 382 m2 - best size convergence among three near-ties (862/666 m2 rejected); assumptive identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 20.5m at 67.5deg, v depth 23.5m, centre offset (2.79,1.54) from anchor; front facade at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88001376"; NAME="Caddo Community Building"; GERS="b38f1da2-d31d-4ce1-92b8-c5c070c6aea6"
ANG=67.5; EAVE=4.2; TOTAL=6.6; W=20.5; D=23.5; CU=2.79; CV=1.54
WALL=[0.5, 0.38, 0.27, 1]; ROOF=[0.36, 0.32, 0.28, 1]; ACCENT=[0.84, 0.78, 0.66, 1]; TEXTURE="stone"
ANCHOR=(-96.26216999,34.1259333)
FOOTPRINTS=[
 {'gersId': 'b38f1da2-d31d-4ce1-92b8-c5c070c6aea6', 'version': 4, 'outline': [[-96.2620134, 34.1260068], [-96.2622495, 34.1260873], [-96.2623267, 34.1259324], [-96.262196, 34.1258878], [-96.2621727, 34.1259346], [-96.262136, 34.1259221], [-96.2621672, 34.1258594], [-96.2620984, 34.125836], [-96.2620134, 34.1260068]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000004807dad3c41058c06c89a6fd201041401c7920b2c81058c071f8eea0231041408757edf5c91058c0dfc0898d1e1041401749bbd1c71058c092fb67171d104140db190170c71058c0a937fe9f1e104140acc612d6c61058c0fcab22371e1041405e85ef58c71058c075722b291c1041405f155e38c61058c06954e0641b1041404807dad3c41058c06c89a6fd20104140",-96.26216999,34.1259333)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=.35)
    s.box(CU-3.4,CU+3.4,V1-5.5,V1+.4,0,EAVE,mat='wall')
    s.roof_gable(CU-3.4,CU+3.4,V1-5.5,V1+.4,EAVE,TOTAL-.3,axis='v',over=.3)
    for t in [.14,.30,.70,.86]: s.win(F,t,1.35,1.15,3.35); s.win(Bk,t,1.35,1.15,3.35)
    s.win(((CU-3.4,V1+.4),(CU+3.4,V1+.4)),.5,1.5,.15,3.3,'door')
    for seg in (Lf,Rt):
     for t in (.3,.65): s.win(seg,t,1.3,1.15,3.35)
    s.box(CU-2.6,CU+2.6,V1+.4,V1+2.3,3.35,3.6,mat='roof')
    for u in (CU-2.3,CU+2.3): s.column(u,V1+2.0,0,3.35,.12)
    s.chimney(CU+6,CV,5.6,7.1,.65)
    s.steps(((CU-3.4,V1+.4),(CU+3.4,V1+.4)),.5,w=2.6,top=.4,n=3)
    # stage-5 fix: darker rusticated sandstone, entry roof extension, ramp
    s.box(CU-3.1,CU+3.1,V1+.35,V1+2.85,3.3,3.72,mat='roof')
    s.roof_gable(CU-3.1,CU+3.1,V1+.35,V1+2.85,3.72,4.55,axis='v',over=.18)
    for u in (CU-2.75,CU+2.75): s.column(u,V1+2.55,0,3.4,.2)
    for i in range(6):
     s.box(CU+1.55,CU+3.05,V1+2.6+i*.85,V1+3.45+i*.85,0,.48-i*.07,mat='accent')
    s.band(U0,U1,V0,V1,.45,.8,mat='accent',off=.1)
    for t in [.14,.30,.70,.86]: s.win(F,t,1.65,1.05,3.45)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 6.6m from nomination form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

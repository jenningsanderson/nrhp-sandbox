#!/usr/bin/env python3
"""Bingham, Richard, House (87002556), 1208 Ninth Ave., Safford.
Evidence: 1910 Western Colonial Revival, wood frame/clapboard, 1 story 30x20ft, gable roof wood shingle central brick chimney, plain box cornice, 1/1 double-hung, central entry, gable porch awning on triangular brackets; Historic Building Form+photo in Photos PDF (Text not digitized).
MATCH: chosen GERS dbb1e8e5-dcb6-409d-81b1-cbf8b4189418 score 37.0 dist 18.5m area 149.9m2 name 'Richard Bingham House'. named footprint chosen over nearer unnamed; NRHP point offset
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=15.4m at -71.9deg, v=14.9m, front +v long side (street side inferred).
Stage-5 fix: shrunk to 30x20 ft; gable awning on brackets over central entry (no floating posts), central chimney, side screened addition. Modelled block 9.1x6.1 m centred on footprint bbox centre (CU,CV); openings/porch on modelled walls, not footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="87002556"; NAME='Bingham, Richard, House'; GERS="dbb1e8e5-dcb6-409d-81b1-cbf8b4189418"
ANG=-71.9; EAVE=3.2; TOTAL=5.4; W=9.14; D=6.10  # modelled dims (stage-5), footprint bbox 15.4x14.9 m
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.45, 0.38, 0.32, 1]; ACCENT=[0.25,0.27,0.3,1]; TEXTURE="wood"
ANCHOR=(-109.71812466,32.82621584)
FOOTPRINTS=[{'gersId': 'dbb1e8e5-dcb6-409d-81b1-cbf8b4189418', 'version': 2, 'outline': [[-109.7180945, 32.8262551], [-109.7182163, 32.8262545], [-109.7182156, 32.8261457], [-109.7180784, 32.8261463], [-109.718079, 32.8262271], [-109.7180943, 32.8262271], [-109.7180945, 32.8262551]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000003ca242f56d5bc09c5324bac269404010fd7f41f76d5bc01fd61bb5c2694040875e903ef76d5bc0929d6d24bf694040b2fd1afff46d5bc00f1b7629bf694040713c9f01f56d5bc0d2c842cfc16940406b7ccb41f56d5bc0d2c842cfc1694040003ca242f56d5bc09c5324bac2694040",-109.71812466,32.82621584)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; CU=0.96; CV=-3.02  # footprint bbox centre in uv frame
U0,U1,V0,V1=CU-W2,CU+W2,CV-D2,CV+D2  # modelled walls
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.45)
    s.win(F,0.180,1.0,0.9,2.7)
    s.win(F,0.820,1.0,0.9,2.7)
    s.win(Lf,0.333,0.95,0.9,2.7)
    s.win(Lf,0.667,0.95,0.9,2.7)
    s.win(Rt,0.333,0.95,0.9,2.7)
    s.win(Rt,0.667,0.95,0.9,2.7)
    s.win(Bk,0.250,0.95,0.9,2.7)
    s.win(Bk,0.500,0.95,0.9,2.7)
    s.win(Bk,0.750,0.95,0.9,2.7)
    s.win(F,0.500,1.15,0.1,2.3,'door')
    s.roof_gable(CU-1.25,CU+1.25,V1-0.05,V1+1.35,2.62,3.28,axis='v',over=0.18)  # gable porch awning attached to front wall
    s.box(CU-1.05,CU-0.88,V1,V1+0.85,2.18,2.62,mat='trim')  # triangular-bracket substitute, wall-attached
    s.box(CU+0.88,CU+1.05,V1,V1+0.85,2.18,2.62,mat='trim')
    s.steps(F,0.5,w=1.8,top=0.32,n=2)
    s.box(U0-1.8,U0,CV-1.8,CV+1.8,0,2.5,mat='wall')  # side screened addition in photo
    s.roof_shed_u(U0-1.8,U0,CV-1.8,CV+1.8,2.45,2.85)
    s.chimney(CU+0,CV+0,2.60,6.1,0.6)  # documented chimney
    s.band(U0,U1,V0,V1,EAVE-0.28,EAVE,mat='trim',off=0.07)  # cornice/eaves band on modelled walls
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 5.6m from form stories + photo proportion.",photo_credit="NRHP nomination Photos PDF / Historic Building Form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Talley, Hugh, House (87002580), 1114 Third Ave., Safford.
Evidence: 1920 Bungalow/Period Revival wood frame stucco 30x25ft, gable with cross gables asphalt, flush flared cornice, focal 9/1 windows, recessed center portion; form+photo viewed (Text not digitized).
MATCH: chosen GERS a0c3bda8-f4ce-40ab-bd12-9c82b4dca970 score 34.3 dist 23.3m area 130.0m2 name 'Hugh Talley House'. point-in unnamed neighbour explicitly rejected; named footprint 23m south chosen, identity_held
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=12.1m at 89.1deg, v=10.8m, front +v long side (street side inferred).
Stage-5 fix: shrunk to 30x25 ft; twin front cross gables with recessed centre, focal window groups; undocumented porch slab/posts removed. Modelled block 9.1x7.6 m centred on footprint bbox centre (CU,CV); openings/porch on modelled walls, not footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="87002580"; NAME='Talley, Hugh, House'; GERS="a0c3bda8-f4ce-40ab-bd12-9c82b4dca970"
ANG=89.1; EAVE=3.4; TOTAL=6.4; W=9.14; D=7.62  # modelled dims (stage-5), footprint bbox 12.1x10.8 m
WALL=[0.8, 0.74, 0.64, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.25,0.27,0.3,1]; TEXTURE="stucco"
ANCHOR=(-109.71029482,32.82684400)
FOOTPRINTS=[{'gersId': 'a0c3bda8-f4ce-40ab-bd12-9c82b4dca970', 'version': 2, 'outline': [[-109.7102479, 32.826887], [-109.7103633, 32.8268884], [-109.7103652, 32.8267795], [-109.7102498, 32.8267781], [-109.7102479, 32.826887]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005fa39bb3746d5bc0683ee76ed7694040d571a197766d5bc08cb8a57ad7694040db8d999f766d5bc06ac020e9d369404065bf93bb746d5bc0464662ddd36940405fa39bb3746d5bc0683ee76ed7694040",-109.71029482,32.82684400)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; CU=-1.21; CV=1.08  # footprint bbox centre in uv frame
U0,U1,V0,V1=CU-W2,CU+W2,CV-D2,CV+D2  # modelled walls
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.45)
    s.roof_gable(CU+-2.6-1.7,CU+-2.6+1.7,V0,V1,EAVE,6.15,axis='v',over=0.35)  # cross gable, perpendicular axis
    s.roof_gable(CU+2.6-1.7,CU+2.6+1.7,V0,V1,EAVE,6.15,axis='v',over=0.35)  # cross gable, perpendicular axis
    s.win(F,0.152,0.82,0.9,2.7)
    s.win(F,0.288,0.82,0.9,2.7)
    s.win(F,0.712,0.82,0.9,2.7)
    s.win(F,0.848,0.82,0.9,2.7)
    s.win(Lf,0.333,0.95,0.9,2.7)
    s.win(Lf,0.667,0.95,0.9,2.7)
    s.win(Rt,0.333,0.95,0.9,2.7)
    s.win(Rt,0.667,0.95,0.9,2.7)
    s.win(Bk,0.250,0.95,0.9,2.7)
    s.win(Bk,0.500,0.95,0.9,2.7)
    s.win(Bk,0.750,0.95,0.9,2.7)
    s.win(F,0.500,1.15,0.1,2.3,'door')
    s.steps(F,0.5,w=1.9,top=0.32,n=2)
    s.chimney(CU+0,CV+-1.0,2.80,7.0,0.6)  # documented chimney
    s.band(U0,U1,V0,V1,EAVE-0.28,EAVE,mat='trim',off=0.07)  # cornice/eaves band on modelled walls
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.2m from form stories + photo proportion.",photo_credit="NRHP nomination Photos PDF / Historic Building Form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""O'Brien, Mathew, House (87002570), 615 First Ave., Safford.
Evidence: 1920s Western Colonial Revival wood frame stucco 30x55ft, hip with cross gable asphalt, projecting eaves exposed rafters, 9/1 windows in groups of three, four-light central door, full-front gable porch on heavy square stucco columns with triangular knee braces, central gable wood vent, stucco-covered exterior brick chimneys; form+photo viewed (Text not digitized).
MATCH: chosen GERS eb4c3c4c-c451-4028-ae64-de0dd3946d30 score 21.6 dist 34.6m area 285.3m2 name "Mathew O'Brien House". named footprint 34.6m south chosen over nearer unnamed; identity_held
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=23.2m at -0.1deg, v=13.7m, front +v long side (street side inferred).
Stage-5 fix: shrunk to 55x30 ft; full-front gable porch on heavy square stucco piers with knee braces attached, triple 9/1 window groups, pediment vent, exterior stucco chimneys. Modelled block 16.8x9.1 m centred on footprint bbox centre (CU,CV); openings/porch on modelled walls, not footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="87002570"; NAME="O'Brien, Mathew, House"; GERS="eb4c3c4c-c451-4028-ae64-de0dd3946d30"
ANG=-0.1; EAVE=3.6; TOTAL=6.2; W=16.76; D=9.14  # modelled dims (stage-5), footprint bbox 23.2x13.7 m
WALL=[0.82, 0.76, 0.66, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.25,0.27,0.3,1]; TEXTURE="stucco"
ANCHOR=(-109.70733633,32.83248930)
FOOTPRINTS=[{'gersId': 'eb4c3c4c-c451-4028-ae64-de0dd3946d30', 'version': 2, 'outline': [[-109.7073788, 32.8325289], [-109.7074543, 32.8325292], [-109.7074548, 32.8324451], [-109.707424, 32.832445], [-109.7074241, 32.8324143], [-109.7072264, 32.8324136], [-109.7072262, 32.8324587], [-109.7072066, 32.8324586], [-109.7072063, 32.8325313], [-109.7073066, 32.8325317], [-109.7073066, 32.8325377], [-109.7073788, 32.8325379], [-109.7073788, 32.8325289]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000008ff8bab1456d5bc0c83c974e906a4040887a66ee466d5bc0877b1b51906a40407c597ff0466d5bc0941ba08f8d6a4040f419506f466d5bc0ff5bc98e8d6a4040be79bb6f466d5bc0839c418d8c6a40408ab78432436d5bc0715f62878c6a4040f5f7ad31436d5bc0a5e2b5018e6a4040fca078df426d5bc01123df008e6a40409c8136de426d5bc0bc32b962906a4040adcfe682446d5bc00f311466906a4040adcfe682446d5bc0f2176998906a40408ff8bab1456d5bc01b97169a906a40408ff8bab1456d5bc0c83c974e906a4040",-109.70733633,32.83248930)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; CU=0.54; CV=-1.49  # footprint bbox centre in uv frame
U0,U1,V0,V1=CU-W2,CU+W2,CV-D2,CV+D2  # modelled walls
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,4.22,over=0.45)
    s.win(F,0.113,0.68,0.9,2.7)
    s.win(F,0.160,0.68,0.9,2.7)
    s.win(F,0.207,0.68,0.9,2.7)
    s.win(F,0.793,0.68,0.9,2.7)
    s.win(F,0.840,0.68,0.9,2.7)
    s.win(F,0.887,0.68,0.9,2.7)
    s.win(Lf,0.250,0.95,0.9,2.7)
    s.win(Lf,0.500,0.95,0.9,2.7)
    s.win(Lf,0.750,0.95,0.9,2.7)
    s.win(Rt,0.250,0.95,0.9,2.7)
    s.win(Rt,0.500,0.95,0.9,2.7)
    s.win(Rt,0.750,0.95,0.9,2.7)
    s.win(Bk,0.167,0.95,0.9,2.7)
    s.win(Bk,0.333,0.95,0.9,2.7)
    s.win(Bk,0.500,0.95,0.9,2.7)
    s.win(Bk,0.667,0.95,0.9,2.7)
    s.win(Bk,0.833,0.95,0.9,2.7)
    s.win(F,0.500,1.15,0.1,2.3,'door')
    s.box(-7.51,8.59,V1,V1+1.85,0,0.18,mat='trim')  # porch deck attached to front wall
    s.roof_gable(-7.51,8.59,V1-0.05,V1+1.85,2.86,4.05,axis='v',over=0.22)  # porch gable roof attached to front wall
    s.win(((-7.51,V1+1.85),(8.59,V1+1.85)),0.5,0.66,3.05,3.78,'disc')  # gable ventilator in porch pediment plane
    s.box(-7.45,-6.97,V1+1.37,V1+1.83,0.18,2.88,mat='wall')  # heavy square stucco porch pier
    s.box(-7.63,-6.79,V1+1.30,V1+1.75,2.33,2.54,mat='trim')  # knee brace
    s.box(-3.57,-3.09,V1+1.37,V1+1.83,0.18,2.88,mat='wall')  # heavy square stucco porch pier
    s.box(-3.75,-2.91,V1+1.30,V1+1.75,2.33,2.54,mat='trim')  # knee brace
    s.box(0.30,0.78,V1+1.37,V1+1.83,0.18,2.88,mat='wall')  # heavy square stucco porch pier
    s.box(0.12,0.96,V1+1.30,V1+1.75,2.33,2.54,mat='trim')  # knee brace
    s.box(4.17,4.65,V1+1.37,V1+1.83,0.18,2.88,mat='wall')  # heavy square stucco porch pier
    s.box(3.99,4.83,V1+1.30,V1+1.75,2.33,2.54,mat='trim')  # knee brace
    s.box(8.05,8.53,V1+1.37,V1+1.83,0.18,2.88,mat='wall')  # heavy square stucco porch pier
    s.box(7.87,8.71,V1+1.30,V1+1.75,2.33,2.54,mat='trim')  # knee brace
    s.steps(((-7.51,V1+1.85),(8.59,V1+1.85)),0.5,w=2.0,top=0.3,n=2)
    s.chimney(U0-0.18,CV,0,6.5,0.72)  # exterior stucco chimney
    s.chimney(U1+0.18,CV,0,6.5,0.72)  # exterior stucco chimney
    s.band(U0,U1,V0,V1,EAVE-0.28,EAVE,mat='trim',off=0.07)  # cornice/eaves band on modelled walls
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.2m from form stories + photo proportion.",photo_credit="NRHP nomination Photos PDF / Historic Building Form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

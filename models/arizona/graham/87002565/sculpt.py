#!/usr/bin/env python3
"""Davis, William Charles, House (87002565), 301 Eleventh St., Safford.
Evidence: 1915 Queen Anne wood frame clapboard 40x25ft, gabled hip with gable, hexagonal asphalt shingle, projecting eaves curved rafters, two three-bay 1/1 windows, recessed corner porch single Tuscan column, diamond/round patterned shingles in pediment; form+photo viewed (Text not digitized).
MATCH: chosen GERS 73405449-c1f7-4384-9bd3-7beaaad812b4 score 24.8 dist 34.7m area 199.6m2 name 'William Charles Davis House'. named footprint 34.7m south of NRHP point chosen over nearer unnamed houses; identity_held name convergence
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=18.0m at -89.5deg, v=12.2m, front +v long side (street side inferred).
Stage-5 fix: shrunk to 40x25 ft; front pediment with patterned-shingle disc, two three-bay window groups, recessed corner porch on single Tuscan column; unevidenced chimney removed. Modelled block 12.2x7.6 m centred on footprint bbox centre (CU,CV); openings/porch on modelled walls, not footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="87002565"; NAME='Davis, William Charles, House'; GERS="73405449-c1f7-4384-9bd3-7beaaad812b4"
ANG=-89.5; EAVE=3.4; TOTAL=6.2; W=12.19; D=7.62  # modelled dims (stage-5), footprint bbox 18.0x12.2 m
WALL=[0.8, 0.74, 0.62, 1]; ROOF=[0.45, 0.4, 0.35, 1]; ACCENT=[0.25,0.27,0.3,1]; TEXTURE="wood"
ANCHOR=(-109.71031759,32.82729046)
FOOTPRINTS=[{'gersId': '73405449-c1f7-4384-9bd3-7beaaad812b4', 'version': 2, 'outline': [[-109.7102559, 32.8273725], [-109.7103846, 32.8273729], [-109.7103851, 32.827247], [-109.7103425, 32.8272468], [-109.7103426, 32.8272109], [-109.7102565, 32.8272106], [-109.7102559, 32.8273725]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000a19229d5746d5bc00d8e9257e76940404025f8f0766d5bc0608ced5ae7694040340411f3766d5bc0685bcd3ae36940405e9d6340766d5bc03edc1f39e369404029fdce40766d5bc08632f90be26940405fd1add7746d5bc0c8f37409e2694040a19229d5746d5bc00d8e9257e7694040",-109.71031759,32.82729046)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; CU=-0.15; CV=-0.25  # footprint bbox centre in uv frame
U0,U1,V0,V1=CU-W2,CU+W2,CV-D2,CV+D2  # modelled walls
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,3.46,over=0.45)
    s.roof_gable(CU-2.1,CU+2.1,V1-2.3,V1+0.3,EAVE-0.15,EAVE+1.55,axis='v',over=0.25)  # front pediment/cross gable
    s.win(((CU-2.1,V1+0.3),(CU+2.1,V1+0.3)),0.5,0.62,EAVE+0.35,EAVE+1.05,'disc')  # pediment vent, in pediment plane
    s.win(F,0.116,0.68,0.9,2.7)
    s.win(F,0.180,0.68,0.9,2.7)
    s.win(F,0.244,0.68,0.9,2.7)
    s.win(F,0.456,0.68,0.9,2.7)
    s.win(F,0.520,0.68,0.9,2.7)
    s.win(F,0.584,0.68,0.9,2.7)
    s.win(Lf,0.333,0.95,0.9,2.7)
    s.win(Lf,0.667,0.95,0.9,2.7)
    s.win(Rt,0.333,0.95,0.9,2.7)
    s.win(Rt,0.667,0.95,0.9,2.7)
    s.win(Bk,0.250,0.95,0.9,2.7)
    s.win(Bk,0.500,0.95,0.9,2.7)
    s.win(Bk,0.750,0.95,0.9,2.7)
    s.win(F,0.860,1.15,0.1,2.3,'door')
    s.box(0.65,5.95,V1,V1+1.7,0,0.18,mat='trim')  # recessed corner porch deck
    s.roof_hip(0.65,5.95,V1-0.05,V1+1.7,2.78,3.35,1.15,over=0.2)  # corner porch roof attached to modelled walls
    s.column(5.70,V1+1.45,0.18,2.8,0.13)  # porch column under porch roof edge
    s.steps((( 0.65,V1+1.7),(5.95,V1+1.7)),0.72,w=1.6,top=0.3,n=2)
    s.band(U0,U1,V0,V1,EAVE-0.28,EAVE,mat='trim',off=0.07)  # cornice/eaves band on modelled walls
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.0m from form stories + photo proportion.",photo_credit="NRHP nomination Photos PDF / Historic Building Form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

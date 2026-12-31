#!/usr/bin/env python3
"""Roberta School Campus (88001377), Off OK E70, Durant.
Evidence read/viewed: Roberta School Campus two buildings: classroom 66x42 ft wood frame clapboard hipped roof gable dormer over archway recessed doors, windows to eaves; gymnasium/auditorium 80 ft south 74x66 ft wood clapboard sheet-metal gabled roof, small windows by twos to eaves, recessed front doors through archway, south end opened for vehicles. Point-in footprint is gym-sized; model gymnasium, classroom not modelled; photos show both white frame buildings.
MATCH: point-in-footprint score 90.0 area 560 m2 22.5x24.9 m approx gym 22.6x20.1 m; campus complex, classroom second building not modelled. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 22.5m at 179.4deg, v depth 24.9m, centre offset (0.0,0.0) from anchor; front facade at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88001377"; NAME="Roberta School Campus"; GERS="331ee824-4634-4dc4-9960-9577a33c2ceb"
ANG=179.4; EAVE=4.4; TOTAL=6.8; W=22.5; D=24.9; CU=0.0; CV=0.0
WALL=[0.9, 0.86, 0.78, 1]; ROOF=[0.52, 0.5, 0.46, 1]; ACCENT=[0.45, 0.4, 0.34, 1]; TEXTURE="clapboard"
ANCHOR=(-96.30395505,33.92760612)
FOOTPRINTS=[
 {'gersId': '331ee824-4634-4dc4-9960-9577a33c2ceb', 'version': 4, 'outline': [[-96.3038317, 33.9277175], [-96.3040757, 33.9277195], [-96.3040784, 33.9274948], [-96.3038344, 33.9274927], [-96.3038317, 33.9277175]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003dbf83fa711358c0a4367172bff6404088c0ecf9751358c0452e3883bff64040e1da3f05761358c0e39a4c26b8f6404096d9d605721358c0aee3ae14b8f640403dbf83fa711358c0a4367172bff64040",-96.30395505,33.92760612)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=.35)
    for t in [.16,.34,.66,.84]: s.win(F,t,1.25,1.5,4.05); s.win(Bk,t,1.25,1.5,4.05)
    s.win(F,.5,1.7,.15,3.3,'arch')
    for seg in (Lf,Rt):
     for t in [.2,.42,.64,.86]: s.win(seg,t,1.2,1.5,4.05)
    s.box(CU-1.9,CU+1.9,V1,V1+1.15,3.45,3.7,mat='roof')
    for u in (CU-1.65,CU+1.65): s.column(u,V1+.9,0,3.45,.11)
    s.steps(F,.5,w=2.8,top=.4,n=3)
    # stage-5 fix: gym gable emphasis, archway recessed doors, windows to eaves; classroom absent flagged
    s.roof_gable(U0,U1,V0,V1,EAVE+.12,TOTAL+.25,axis='v',over=.5)
    s.box(CU-2.5,CU+2.5,V1,V1+1.55,0,4.05,mat='wall')
    s.win(((CU-2.5,V1+1.58),(CU+2.5,V1+1.58)),.5,2.3,.12,3.75,'arch')
    for t in [.13,.27,.73,.87]: s.win(F,t,1.45,1.35,4.3)
    for seg in (Lf,Rt):
     for t in [.16,.36,.64,.84]: s.win(seg,t,1.4,1.35,4.3)
    s.box(CU-2.0,CU+2.0,V0-.18,V0,0,3.4,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 6.8m from nomination form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Horowitz, Joe, House (87002566), 118 Main, Safford.
Evidence: 1928 Western Colonial Revival brick 50x40ft, hip roof wood shingle exposed rafters, 1/1 windows, central wood door, open porch no rail posts/pilasters under gable roof, arched ventilator in gable; form+photo viewed (Text not digitized).
MATCH: chosen GERS c17e8d68-e510-4245-80cd-4e6df733acb8 score 53.3 dist 6.1m area 184.3m2 name 'Joe Horowitz House'. 2 contributing buildings; garage not modelled
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=17.9m at 89.7deg, v=10.3m, front +v long side (street side inferred).
Stage-5 fix: attached gable-roof open porch on posts/pilasters; arched ventilator moved into porch pediment; unevidenced chimney removed. Modelled block 17.9x10.3 m centred on footprint bbox centre (CU,CV); openings/porch on modelled walls, not footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="87002566"; NAME='Horowitz, Joe, House'; GERS="c17e8d68-e510-4245-80cd-4e6df733acb8"
ANG=89.7; EAVE=3.4; TOTAL=5.8; W=17.90; D=10.30  # modelled dims (stage-5), footprint bbox 17.9x10.3 m
WALL=[0.58, 0.34, 0.27, 1]; ROOF=[0.4, 0.34, 0.29, 1]; ACCENT=[0.25,0.27,0.3,1]; TEXTURE="brick"
ANCHOR=(-109.70857582,32.83350014)
FOOTPRINTS=[{'gersId': 'c17e8d68-e510-4245-80cd-4e6df733acb8', 'version': 2, 'outline': [[-109.7085314, 32.8335647], [-109.7086415, 32.8335651], [-109.7086425, 32.8334033], [-109.7085323, 32.8334029], [-109.7085314, 32.8335647]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001acc1594586d5bc0cecc823fb26a4040a8c5e0615a6d5bc022cbdd42b26a4040908312665a6d5bc072f096f5ac6a4040382adc97586d5bc01ff23bf2ac6a40401acc1594586d5bc0cecc823fb26a4040",-109.70857582,32.83350014)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; CU=-1.79; CV=1.03  # footprint bbox centre in uv frame
U0,U1,V0,V1=CU-W2,CU+W2,CV-D2,CV+D2  # modelled walls
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,4.80,over=0.45)
    s.win(F,0.120,1.0,0.9,2.7)
    s.win(F,0.300,1.0,0.9,2.7)
    s.win(F,0.700,1.0,0.9,2.7)
    s.win(F,0.880,1.0,0.9,2.7)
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
    s.box(-8.23,4.65,V1,V1+1.85,0,0.18,mat='trim')  # porch deck attached to front wall
    s.roof_gable(-8.23,4.65,V1-0.05,V1+1.85,2.86,4.05,axis='v',over=0.22)  # porch gable roof attached to front wall
    s.win(((-8.23,V1+1.85),(4.65,V1+1.85)),0.5,0.66,3.05,3.78,'arch')  # gable ventilator in porch pediment plane
    s.column(-7.93,V1+1.57,0.18,2.88,0.13)  # porch column under porch roof edge
    s.column(-3.84,V1+1.57,0.18,2.88,0.13)  # porch column under porch roof edge
    s.column(0.26,V1+1.57,0.18,2.88,0.13)  # porch column under porch roof edge
    s.column(4.35,V1+1.57,0.18,2.88,0.13)  # porch column under porch roof edge
    s.steps(((-8.23,V1+1.85),(4.65,V1+1.85)),0.5,w=2.0,top=0.3,n=2)
    s.band(U0,U1,V0,V1,EAVE-0.28,EAVE,mat='trim',off=0.07)  # cornice/eaves band on modelled walls
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.8m from form stories + photo proportion.",photo_credit="NRHP nomination Photos PDF / Historic Building Form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Adams County Courthouse (06000916), 22 S 4th Ave., Brighton, Colorado.
Evidence: Section7: Classical Revival 2-story flat roof rectangular E-W, red pressed brick upper green glazed brick raised basement, sandstone base, white frieze/cornice, west pedimented portico 4 massive Tuscan columns 10 steps, pilasters, 1/1 sash transoms stone lintels.
MATCH: score90 point-in+name former Brighton City Hall; 44.3x26.7m.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -0.9deg, W=44.3m D=26.7m centred CU=6.63 CV=1.68 (footprint extents); front facade W side.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="06000916"; NAME='Adams County Courthouse'; GERS="69b7ce8c-b8b6-4d03-8b4a-1db134cb9d69"
ANG=-0.9; EAVE=9.2; TOTAL=10.2; W=44.3; D=26.7; CU=6.63; CV=1.68
WALL=[0.58, 0.32, 0.27, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.3, 0.45, 0.38, 1]; TEXTURE="brick"
ANCHOR=(-104.81772153333333,39.986400655555556)
FOOTPRINTS=[
 {'gersId': '69b7ce8c-b8b6-4d03-8b4a-1db134cb9d69', 'version': 2, 'outline': [[-104.8173814, 39.9865327], [-104.8178814, 39.9865385], [-104.817883, 39.9864572], [-104.8179026, 39.9864574], [-104.8179043, 39.9863706], [-104.8178802, 39.9863703], [-104.8178817, 39.9862969], [-104.817393, 39.9862912], [-104.8173862, 39.9862911], [-104.8173814, 39.9865327]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a000000f55613fa4f345ac0a07719b446fe43406e403a2b58345ac059dfc0e446fe4340143df03158345ac0ad73c23a44fe43400e94258458345ac0d7f26f3c44fe43407ff0468b58345ac0325e4e6441fe4340f1c2312658345ac0731fca6141fe4340cd5f7c2c58345ac0b6d210fa3efe4340adbeba2a50345ac0922a40ca3efe4340e94c350e50345ac0fe6a69c93efe4340f55613fa4f345ac0a07719b446fe4340",-104.81772153333333,39.986400655555556)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+CU,D2+CV),(-W2+CU,-D2+CV)); Bk=((W2+CU,-D2+CV),(W2+CU,D2+CV)); Lf=((W2+CU,D2+CV),(-W2+CU,D2+CV)); Rt=((-W2+CU,-D2+CV),(W2+CU,-D2+CV))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.box(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.15,EAVE,mat='roof')
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.55,EAVE,mat='trim',off=0.12)
    s.box(CU-W2-4.2,CU-W2,CV-7.5,CV+7.5,8.7,9.15,mat='trim')
    s.pyramid(CU-W2-2.1,CV,2.2,7.8,9.15,10.6,mat='trim')
    # STAGE2 openings/features
    s.win(F,0.5,2.6,1.6,5.2,'door'); s.win(F,0.5,2.4,5.8,8.4)
    for t in (0.16,0.32,0.68,0.84):
        s.win(F,t,1.5,2.0,4.8); s.win(F,t,1.5,5.6,8.3)
    for seg in (Lf,Rt):
        for i in range(7):
            t=0.1+i*0.133
            s.win(seg,t,1.45,2.0,4.8); s.win(seg,t,1.45,5.6,8.3)
    for t in (0.25,0.5,0.75):
        s.win(Bk,t,1.5,2.0,4.8); s.win(Bk,t,1.5,5.6,8.3)
    s.win(Bk,0.5,2.2,1.2,4.6,'door')
    # STAGE3 materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,1.7,mat='accent',off=0.1)
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,8.55,9.2,mat='trim',off=0.14)
    for v in (CV-6.3,CV-2.1,CV+2.1,CV+6.3):
        s.column(CU-W2-3.7,v,1.5,8.7,0.42)
    s.steps(F,0.5,w=5.0,top=1.5,n=6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.2m/total 10.2m; Overture 8.60m corroborates.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""Townsend, Thomas B., House (80000916), 222 S. 5th St., Montrose, Colorado.
Evidence: Nomination + Photo 1 viewed: c.1888 American Victorian two-story house steep cross gables dormers bay windows, front porch turned posts, stained glass doors, decorative shingles, chimneys.
MATCH: score37 dist3m margin10; 208m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -47.7deg, W=16.1m D=13.0m centred CU=0.0 CV=-0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80000916"; NAME='Townsend, Thomas B., House'; GERS="8583a91a-43f2-40b7-8a13-87ac0dd7ea5a"
ANG=-47.7; EAVE=6.8; TOTAL=10.4; W=16.1; D=13.0; CU=0.0; CV=-0.0
WALL=[0.86, 0.8, 0.7, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='wood'
ANCHOR=(-107.87348987499999,38.4744709)
FOOTPRINTS=[
 {'gersId': '8583a91a-43f2-40b7-8a13-87ac0dd7ea5a', 'version': 4, 'outline': [[-107.8736069, 38.4744852], [-107.8734837, 38.4743783], [-107.8733728, 38.4744566], [-107.8734961, 38.4745635], [-107.8736069, 38.4744852]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000D643EA2CE9F75AC0CF3758EEBB3C4340B3452D28E7F75AC04E379A6DB83C4340D24D0757E5F75AC0892F6EFEBA3C4340BFAB2F5CE7F75AC00A302C7FBE3C4340D643EA2CE9F75AC0CF3758EEBB3C4340",-107.87348987499999,38.4744709)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=3
    for i,(h0,h1) in enumerate([(0.9, 2.85), (4.4, 6.25)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'rect')
            s.win(Bk,t,1.05,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'rect')
            s.win(Rt,t,1.05,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.box(CU-W2+1,CU+1,CV+D2,CV+D2+2.4,3.1,3.35,mat='roof')
    for u in (CU-W2+1.5,CU-2,CU+0.6): s.column(u,CV+D2+2.1,0.6,3.1,0.12)
    s.dormer(CU+3,CV+D2-2.4,'S',7.3,w=1.6,h=1.5,depth=1.6)
    s.chimney(CU-W2+2,CV,8.6,11.0,0.7); s.chimney(CU+W2-2,CV,8.6,11.0,0.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 6.01m ~eave; ridge form.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

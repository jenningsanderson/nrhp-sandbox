#!/usr/bin/env python3
"""Mathews House (04001110), 40647 Matthews Ln., Paonia, Colorado.
Evidence: Section7+Photos: 1897-1901 two-story brick Queen Anne irregular plan sandstone foundation, cross-gabled wood shingle finials, east polygonal porch conical turret in L junction, stone lintels/sills, north 2-story gabled bay ocular windows AD1901, wraparound porch N/W/S.
MATCH: assumptive house-size candidate1 15.1x12.0 dist23.6; diagonal strip candidate0 rejected.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.0deg, W=15.0m D=12.0m centred CU=0.0 CV=0.0 (footprint extents); front facade E side.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="04001110"; NAME='Mathews House'; GERS="d16ba4d7-8676-4065-8955-bff2c535e353"
ANG=0.0; EAVE=6.0; TOTAL=9.8; W=15.0; D=12.0; CU=0.0; CV=0.0
WALL=[0.62, 0.44, 0.36, 1]; ROOF=[0.4, 0.35, 0.32, 1]; ACCENT=[0.82, 0.74, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-107.602264675,38.864942400000004)
FOOTPRINTS=[
 {'gersId': 'd16ba4d7-8676-4065-8955-bff2c535e353', 'version': 4, 'outline': [[-107.6021596, 38.864914], [-107.6022532, 38.8650285], [-107.6023697, 38.8649708], [-107.6022762, 38.8648563], [-107.6021596, 38.864914]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003c3e6bc889e65ac020ed7f80b56e4340547a01518be65ac0d1cdfe40b96e43407c66a4398de65ac05bfff85cb76e4340308a79b18be65ac0aa1e7a9cb36e43403c3e6bc889e65ac020ed7f80b56e4340",-107.602264675,38.864942400000004)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2+CU,-D2+CV),(W2+CU,D2+CV)); Bk=((-W2+CU,D2+CV),(-W2+CU,-D2+CV)); Lf=((-W2+CU,-D2+CV),(W2+CU,-D2+CV)); Rt=((W2+CU,D2+CV),(-W2+CU,D2+CV))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.4)
    s.roof_gable(CU-W2+1.5,CU+W2-1.5,CV-3.0,CV+3.0,6.0,9.2,axis='v',over=0.35)
    s.cyl(CU+W2+0.8,CV+2.5,2.1,0,3.4,mat='wall',seg=8)
    s.cone(CU+W2+0.8,CV+2.5,2.5,3.4,5.6,seg=8)
    # STAGE2 openings/features
    s.win(F,0.62,1.4,0.5,3.3,'door'); s.win(F,0.28,2.2,1.2,3.5)
    for t in (0.25,0.55,0.82):
        s.win(F,t,1.1,4.3,6.0)
    for seg in (Lf,Rt,Bk):
        for t in (0.3,0.7):
            s.win(seg,t,1.1,1.3,3.5); s.win(seg,t,1.1,4.3,6.0)
    # STAGE3 materials/refinement
    s.box(CU-W2,CU+W2,CV+D2,CV+D2+1.9,3.15,3.4,mat='roof')
    for u in [CU-W2+1+i*3.2 for i in range(5)]:
        s.column(u,CV+D2+1.7,0.45,3.15,0.1)
    s.rail(((CU-W2+0.3,CV+D2+1.8),(CU+W2-0.3,CV+D2+1.8)),0.5,1.4,n=18)
    s.chimney(CU-3,CV-2,8.2,10.6,0.85)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.0m/total 9.8m photo; Overture 3.89m low.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

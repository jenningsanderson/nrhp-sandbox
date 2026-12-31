#!/usr/bin/env python3
"""Hotchkiss Methodist Episcopal Church (09000853), 285 N. 2nd St., Hotchkiss, Colorado.
Evidence: Section7 (Photos embedded): 1928-29 west-facing basalt rubble stone church 84x50ft cross-gabled raised basement+tall main floor, concrete quoins, 2.5-story bell tower over narthex round-arch entry louvered vents parapet corners, concrete stringcourse.
MATCH: score39.8 dist0.2; 26.7x17.2 footprint vs text 25.6x15.2, rivals are sub-parts.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 89.1deg, W=25.6m D=15.2m centred CU=1.87 CV=0.15 (footprint extents); front facade N side.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="09000853"; NAME='Hotchkiss Methodist Episcopal Church'; GERS="c43de600-0247-4563-8740-19698d91e05e"
ANG=89.1; EAVE=7.4; TOTAL=11.2; W=25.6; D=15.2; CU=1.87; CV=0.15
WALL=[0.4, 0.38, 0.36, 1]; ROOF=[0.36, 0.33, 0.31, 1]; ACCENT=[0.8, 0.76, 0.68, 1]; TEXTURE="stone"
ANCHOR=(-107.71911688750001,38.8005248)
FOOTPRINTS=[
 {'gersId': 'c43de600-0247-4563-8740-19698d91e05e', 'version': 4, 'outline': [[-107.7192182, 38.800505], [-107.71922, 38.8004222], [-107.7190215, 38.8004197], [-107.7190196, 38.8005108], [-107.7190437, 38.8005111], [-107.7190406, 38.8006616], [-107.7191841, 38.8006634], [-107.7191874, 38.8005046], [-107.7192182, 38.800505]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000008ecc5ab07ee5ac06aa4a5f27666434044a852b307ee5ac006ff113c74664340bce7c07204ee5ac07d49192774664340b6cbc86a04ee5ac0220c4d237766434045f9ddcf04ee5ac0e14ad12577664340c25fddc204ee5ac0de944d147c6643406853bf1c07ee5ac0550d67237c6643407fac962a07ee5ac016a64aef7666434008ecc5ab07ee5ac06aa4a5f276664340",-107.71911688750001,38.8005248)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2+CU,D2+CV),(-W2+CU,D2+CV)); Bk=((-W2+CU,-D2+CV),(W2+CU,-D2+CV)); Lf=((W2+CU,-D2+CV),(W2+CU,D2+CV)); Rt=((-W2+CU,D2+CV),(-W2+CU,-D2+CV))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.5)
    s.roof_gable(CU-3.4,CU+3.4,CV-D2,CV+D2,7.4,10.6,axis='v',over=0.4)
    s.walls(CU-3.2,CU+3.2,CV+D2-1.0,CV+D2+4.6,0,12.2)
    s.box(CU-3.6,CU+3.6,CV+D2-1.4,CV+D2+5.0,12.2,12.7,mat='trim')
    # STAGE2 openings/features
    s.win(F,0.5,2.4,1.4,5.0,'arch')
    for t in (0.18,0.82):
        s.win(F,t,1.3,0.8,2.6,'arch'); s.win(F,t,1.4,3.6,6.8,'gothic')
    s.win(F,0.5,1.6,8.8,11.6,'arch')
    for seg in (Lf,Rt):
        for t in (0.22,0.5,0.78):
            s.win(seg,t,1.4,3.4,6.8,'gothic'); s.win(seg,t,1.1,0.8,2.4,'arch')
    s.win(Bk,0.5,1.6,3.4,6.8,'gothic')
    # STAGE3 materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,2.85,3.15,mat='trim',off=0.1)
    s.steps(F,0.5,w=3.8,top=1.4,n=6)
    for u in (CU-3.2,CU+3.2):
        s.box(u-0.45,u+0.45,CV+D2+4.2,CV+D2+5.0,12.7,14.0,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4m/total 11.2m ridge, tower 14m features; Overture 5.46m low.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

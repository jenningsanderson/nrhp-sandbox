#!/usr/bin/env python3
"""Bowles House (88002308), 3924 W. 72nd Ave., Westminster, Colorado.
Evidence: Section7+Photos: 1871-76 two-story Italianate red sand brick, symmetrical north facade centre entrance, steep front gable arched window, hip roof, widows walk + 2 chimneys each side, arched 1/1 sash, two-story front porch turned posts.
MATCH: score46.6 name Bowles House dist18.4 margin41.7; 10.5x10.0m square house.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -2.1deg, W=10.5m D=10.0m centred CU=0.0 CV=-0.0 (footprint extents); front facade N side.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="88002308"; NAME='Bowles House'; GERS="e3b37394-6271-41b8-a34a-a7198ae9964b"
ANG=-2.1; EAVE=6.4; TOTAL=9.6; W=10.5; D=10.0; CU=0.0; CV=-0.0
WALL=[0.58, 0.34, 0.28, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="brick"
ANCHOR=(-105.0387996,39.826912575)
FOOTPRINTS=[
 {'gersId': 'e3b37394-6271-41b8-a34a-a7198ae9964b', 'version': 2, 'outline': [[-105.0387364, 39.8269562], [-105.0388585, 39.8269596], [-105.0388628, 39.8268689], [-105.0387407, 39.8268656], [-105.0387364, 39.8269562]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008cca3ca87a425ac0ba1c65b3d9e94340fcaa5ca87c425ac07f8eeacfd9e94340fcc165ba7c425ac02dca11d7d6e943408ce145ba7a425ac0fd1763bbd6e943408cca3ca87a425ac0ba1c65b3d9e94340",-105.0387996,39.826912575)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2+CU,D2+CV),(-W2+CU,D2+CV)); Bk=((-W2+CU,-D2+CV),(W2+CU,-D2+CV)); Lf=((W2+CU,-D2+CV),(W2+CU,D2+CV)); Rt=((-W2+CU,D2+CV),(-W2+CU,-D2+CV))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,4.2,over=0.35)
    s.roof_gable(CU-2.6,CU+2.6,CV+D2-4.5,CV+D2+0.2,6.4,9.2,axis='v',over=0.25)
    # STAGE2 openings/features
    for t in (0.2,0.8):
        s.win(F,t,1.1,1.2,3.6,'arch'); s.win(F,t,1.1,4.2,6.0,'arch')
    s.win(F,0.5,1.4,0.5,3.4,'door'); s.win(F,0.5,1.2,4.0,6.2,'door')
    s.win(F,0.5,0.9,7.0,8.6,'arch')
    for seg in (Lf,Rt,Bk):
        for t in (0.3,0.7):
            s.win(seg,t,1.1,1.3,3.6,'arch'); s.win(seg,t,1.1,4.3,6.0,'arch')
    # STAGE3 materials/refinement
    s.box(CU-3.4,CU+3.4,CV+D2,CV+D2+2.0,3.55,3.75,mat='trim')
    s.box(CU-3.4,CU+3.4,CV+D2,CV+D2+2.0,0.35,0.55,mat='trim')
    for u in (CU-3.1,CU-1.05,CU+1.05,CU+3.1):
        s.column(u,CV+D2+1.8,0.55,3.55,0.11); s.column(u,CV+D2+1.8,3.75,6.3,0.11)
    s.rail(((CU-3.3,CV+D2+1.9),(CU+3.3,CV+D2+1.9)),3.75,4.65,n=14)
    for u in (CU-2.6,CU+2.6):
        s.chimney(u,CV,7.8,10.3,0.8)
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,6.05,6.4,mat='trim',off=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m/total 9.6m from two-story form + photo; Overture 4.95m low.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

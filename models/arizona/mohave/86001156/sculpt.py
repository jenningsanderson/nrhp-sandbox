#!/usr/bin/env python3
"""Little Red School (86001156), 219 N. Fourth St., Kingman.
Evidence: 1896 Little Red School, Queen Anne, 1.5 stories 60x50ft, brick on cut-stone foundation, truncated pyramidal composition-shingle roof boxed eaves, double-hung discrete and round-arched windows, central round-arched double door, central porch with 2nd-story pyramidal-roofed open bell tower, sill-height belt course, single gable dormers either side of bell tower; only surviving pre-1900 school building in Kingman (inventory pp.1-2, photo W). Text not digitized.
MATCH: score39.3 d0.7m area600.4 named Kingman Municipal Court; footprint 38.5x16.6 merged with later court addition, model historic 60x50ft block only, identity_held merged/too-big. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 18.3m at -96.6deg, v depth 15.2m, front facade at +v; openings only on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001156"; NAME='Little Red School'; GERS="f2b0fc7e-0cd5-4fd3-a0e3-e3cf03d326c9"
ANG=-96.59; EAVE=6.0; TOTAL=10.35; W=18.3; D=15.2; CU=0.0; CV=0.0
WALL=[0.52, 0.16, 0.10, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.23,0.25,0.27,1]; TEXTURE="brick"
ANCHOR=(-114.05335716,35.19037608)
FOOTPRINTS=[
 {'gersId': 'f2b0fc7e-0cd5-4fd3-a0e3-e3cf03d326c9', 'version': 2, 'outline': [[-114.0533632, 35.190327], [-114.0533613, 35.1903399], [-114.0533415, 35.190338], [-114.053343, 35.1903276], [-114.0531325, 35.1903075], [-114.0531116, 35.190454], [-114.0533221, 35.190474], [-114.0533231, 35.1904664], [-114.0535332, 35.1904864], [-114.0535515, 35.190358], [-114.0534475, 35.1903481], [-114.0534494, 35.1903352], [-114.0533632, 35.190327]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000d6b37b4d6a835cc0dd4598a25c984140d09783456a835cc0dccfce0e5d984140418177f269835cc0d097defe5c9841401d1ec2f869835cc05ac3a0a75c984140b476db8566835cc07e5704ff5b9841407242322e66835cc03ab2f2cb60984140dce918a169835cc0815eb87361984140c4a74aa569835cc0517ef7336198414004d083166d835cc0982abddb61984140b64945636d835cc01844a4a65d984140642310af6b835cc0892d98535d9841406a3f08b76b835cc089a361e75c984140d6b37b4d6a835cc0dd4598a25c984140",-114.05335716,35.19037608)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (pyramid roof, 2 floor(s))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.pyramid(CU,CV,W/2+0.45,D/2+0.45,EAVE,TOTAL)
    # Stage 2: openings/features on modelled walls (front bays [0.18, 0.35, 0.65, 0.82], door t=0.5, 3 side bays/floor)
    s.win(F,0.18,0.95,0.95,2.60,'arch')
    s.win(F,0.35,0.95,0.95,2.60,'arch')
    s.win(F,0.65,0.95,0.95,2.60,'arch')
    s.win(F,0.82,0.95,0.95,2.60,'arch')
    s.win(Lf,0.25,0.9,0.95,2.60,'arch')
    s.win(Lf,0.50,0.9,0.95,2.60,'arch')
    s.win(Lf,0.75,0.9,0.95,2.60,'arch')
    s.win(Rt,0.25,0.9,0.95,2.60,'arch')
    s.win(Rt,0.50,0.9,0.95,2.60,'arch')
    s.win(Rt,0.75,0.9,0.95,2.60,'arch')
    s.win(Bk,0.3,0.9,0.95,2.60,'arch'); s.win(Bk,0.7,0.9,0.95,2.60,'arch')
    s.win(F,0.18,0.95,3.95,5.60,'arch')
    s.win(F,0.35,0.95,3.95,5.60,'arch')
    s.win(F,0.65,0.95,3.95,5.60,'arch')
    s.win(F,0.82,0.95,3.95,5.60,'arch')
    s.win(Lf,0.25,0.9,3.95,5.60,'arch')
    s.win(Lf,0.50,0.9,3.95,5.60,'arch')
    s.win(Lf,0.75,0.9,3.95,5.60,'arch')
    s.win(Rt,0.25,0.9,3.95,5.60,'arch')
    s.win(Rt,0.50,0.9,3.95,5.60,'arch')
    s.win(Rt,0.75,0.9,3.95,5.60,'arch')
    s.win(Bk,0.3,0.9,3.95,5.60,'arch'); s.win(Bk,0.7,0.9,3.95,5.60,'arch')
    s.win(F,0.5,1.15,0.25,2.55,'door')
    s.win(Bk,0.5,1.05,0.25,2.45,'door')
    # Stage 3: porch/features/materials refinement
    s.box(-2.10,2.10,V1,V1+2.0,0,0.28,mat='trim')  # porch deck
    s.column(-1.85,V1+1.75,0.28,3.4,0.13)
    s.column(1.85,V1+1.75,0.28,3.4,0.13)
    s.box(-2.35,2.35,V1-0.2,V1+2.25,3.4,3.6799999999999997,mat='roof')  # porch roof
    s.box(CU-1.5,CU+1.5,V1,V1+2.0,3.6799999999999997,7.6,mat='wall')  # bell tower stage
    s.win(( (CU-1.5,V1+2.0),(CU+1.5,V1+2.0) ),0.5,1.5,5.6,7.3,'arch')  # open bell arch
    s.pyramid(CU,V1+1.0,1.9,1.4,7.6,9.2)  # pyramidal bell-tower roof
    s.steps(F,0.5,w=2.2,top=0.35,n=2)
    s.band(U0,U1,V0,V1,3.0,3.25,mat='trim',off=0.08)
    s.dormer(CU-5,V1-1.0,'N',6.3,w=1.2,h=1.3)
    s.dormer(CU+5,V1-1.0,'N',6.3,w=1.2,h=1.3)
    s.band(U0,U1,V0,V1,0.0,0.45,mat='trim',off=0.05)  # foundation band
    # Stage 5 fix (judge largest discrepancy): red brick, open central bell tower with arches on three sides, enlarged pyramidal roof/finial, belt course, arched double door
    for _u in (CU-1.75,CU+1.75): s.box(_u-0.22,_u+0.22,V1+0.55,V1+2.25,3.4,7.7,mat='trim')  # open bell-tower corner posts
    s.box(CU-1.95,CU+1.95,V1+0.45,V1+2.35,3.55,3.95,mat='trim')
    s.win(((CU-1.75,V1+2.28),(CU+1.75,V1+2.28)),0.5,2.1,4.15,7.45,'arch')  # open bell arch, front
    s.win(((CU-1.98,V1+0.55),(CU-1.98,V1+2.25)),0.5,1.15,4.15,7.45,'arch')
    s.win(((CU+1.98,V1+2.25),(CU+1.98,V1+0.55)),0.5,1.15,4.15,7.45,'arch')
    s.pyramid(CU,V1+1.4,2.35,1.45,7.7,9.7)  # pyramidal bell-tower roof, enlarged
    s.column(CU,V1+1.4,9.7,10.35,0.07,mat='trim')  # finial
    s.band(U0,U1,V0,V1,0.95,1.22,mat='trim',off=0.12)  # sill-height belt course
    s.win(F,0.5,2.0,0.25,3.35,'arch')  # central round-arched double door
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 9.2m from inventory stories/form and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Photos PDF (Arizona inventory form)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

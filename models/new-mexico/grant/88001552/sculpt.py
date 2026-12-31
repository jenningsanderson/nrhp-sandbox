#!/usr/bin/env python3
"""Bowden Hall (88001552), NE of Light Hall and SW of Heating Plant, WNMU, Silver City.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1928 painted brick Mission Revival dormitory, hipped roof exposed rafters, gables east/west ends, front-center Mission arch with round louvered opening, 6/6 double-hung concrete sills, basement grilled windows, entrance brick pilasters raised brickwork single door sidelites/transom, rectangular 100x40ft. Photo south facade viewed.
MATCH: Exact name, nearest 3.5m score 61.5. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 29m at 180deg, v depth 13m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88001552"; NAME='Bowden Hall'; GERS="13e2c6eb-62bb-484f-9dff-082f4283b25b"
ANG=180; EAVE=7.4; TOTAL=9.2; W=29; D=13; CU=0; CV=0
WALL=[0.9, 0.86, 0.78, 1]; ROOF=[0.38, 0.3, 0.26, 1]; ACCENT=[0.45, 0.32, 0.26, 1]; TEXTURE='brick'
ANCHOR=(-108.28248239, 32.77565864)
FOOTPRINTS=[
 {'gersId': '13e2c6eb-62bb-484f-9dff-082f4283b25b', 'version': 3, 'outline': [[-108.2824763, 32.7757214], [-108.2826242, 32.7757333], [-108.2826336, 32.7756508], [-108.2826383, 32.7756094], [-108.2824825, 32.7755968], [-108.282342, 32.7755855], [-108.2823404, 32.7755998], [-108.2823279, 32.7757094], [-108.2824763, 32.7757214]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000090000004999791714125bc057e7bdd64a634040b903d08316125bc086f5903a4b6340400c303dab16125bc0e18e81864863404036c6f3be16125bc02fbc372b476340404fcc7a3114125bc0ee7085c14663404062122ee411125bc03be0ba6246634040bb1578dd11125bc05fe4afda46634040e54f0aa911125bc0921914724a6340404999791714125bc057e7bdd64a634040',-108.28248239,32.77565864)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
W2=W/2; D2=D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,4.2,over=0.35)
    # Stage 2: openings/features
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(F,t,1.05,0.95,2.65,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Lf,t,0.95,0.95,2.65,'rect'); s.win(Rt,t,0.95,0.95,2.65,'rect'); s.win(Bk,t,0.95,0.95,2.65,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(F,t,1.05,4.65,6.35,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Lf,t,0.95,4.65,6.35,'rect'); s.win(Rt,t,0.95,4.65,6.35,'rect'); s.win(Bk,t,0.95,4.65,6.35,'rect')
    s.win(F,0.5,1.6,0.15,2.85,'door')
    # Stage 3: materials/refinement
    s.box(-1.8,1.8,D2-0.3,D2+0.35,EAVE,TOTAL+0.8,mat='wall')  # Mission arch gable
    s.win(F,0.5,0.9,EAVE+0.25,EAVE+1.15,'disc')  # round louver
    s.band(-W2,W2,-D2,D2,3.55,3.8,mat='trim',off=0.07)
    s.steps(F,0.5,w=2.6,top=0.7,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 9.2m from nomination form, photo proportion and footprint scale; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

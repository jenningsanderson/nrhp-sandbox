#!/usr/bin/env python3
"""Redding, William, House (88000483), Off NM 61, Mimbres.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Turn-of-century 5-room single-file stuccoed adobe, corrugated gabled + shed rear additions, concrete skirt, 6/6 double-hung singly/pairs, 2 single front doors, unstuccoed adobe garage room north, ornamental fence front (not modelled). Photo 33 viewed.
MATCH: Nearest 10.3m score 29.7 assumptive; 46m2 footprint is a fragment - the 282m2 candidate 17.8m away is the Mimbres School footprint (shared claim rejected). Model at photo scale, flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16m at 180deg, v depth 7m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88000483"; NAME='Redding, William, House'; GERS="bcfe41c1-d655-4683-929a-e32e1c679d65"
ANG=180; EAVE=3.2; TOTAL=4.15; W=14.5; D=7; CU=0; CV=0
WALL=[0.9, 0.86, 0.78, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.35, 0.28, 0.2, 1]; TEXTURE='stucco'
ANCHOR=(-107.9817902, 32.8546546)
FOOTPRINTS=[
 {'gersId': 'bcfe41c1-d655-4683-929a-e32e1c679d65', 'version': 4, 'outline': [[-107.9817894, 32.8546894], [-107.9818414, 32.8546534], [-107.9817914, 32.8546024], [-107.9817394, 32.8546384], [-107.9817894, 32.8546894]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000ce2335a3d5fe5ac0729e5676666d4040f7b64f7dd6fe5ac025355948656d40409f9f98abd5fe5ac0a38a879c636d4040750c7ed1d4fe5ac0f0f384ca646d4040ce2335a3d5fe5ac0729e5676666d4040',-107.9817902,32.8546546)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
W2=W/2; D2=D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.walls(-W2,W2,-D2-2.2,-D2,0,2.5)  # shed-roofed rear additions
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features
    for t in (0.12,0.19,0.81,0.88): s.win(F,t,1.1,0.95,2.6,'rect')  # paired 6/6 windows
    for t in (0.25, 0.75): s.win(Lf,t,0.95,1.00,2.50,'rect'); s.win(Rt,t,0.95,1.00,2.50,'rect'); s.win(Bk,t,0.95,1.00,2.50,'rect')
    s.win(F,0.5,1.6,0.15,2.85,'door')
    # Stage 3: materials/refinement
    s.box(-W2,W2,-D2-2.2,-D2,2.4,2.65,mat='roof')  # rear shed additions roof
    s.win(F,0.36,1.1,0.15,2.55,'door'); s.win(F,0.64,1.1,0.15,2.55,'door')  # two front doors
    # Stage 6: garage room in pale unstuccoed-adobe tone (was dark brown),
    # adobe course lines, eaved shed roof, lintelled double opening.
    s.walls(-12.3,-7.6,-3.2,3.5,0,2.7,mat='trim')  # unstuccoed adobe garage room
    for h in (0.65,1.3,1.95): s.box(-12.3,-7.6,3.5,3.58,h,h+0.09,mat='accent')  # adobe courses
    s.roof_shed_v(-12.3,-7.6,-3.2,3.5,3.12,2.78,over=0.32)
    s.box(-12.55,-7.35,3.55,3.85,2.62,2.82,mat='accent')  # garage eave/lintel beam
    s.win(((-12.3,3.5),(-7.6,3.5)),0.5,3.1,0.08,2.4,'door')  # garage double opening
    s.win(((-12.3,-3.2),(-12.3,3.5)),0.5,0.9,1.0,2.2,'rect')  # garage side window
    s.band(-W2,W2,-D2,D2,0,0.48,mat='trim',off=0.07)  # concrete skirt
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 4.8m from nomination form, photo proportion and footprint scale; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()

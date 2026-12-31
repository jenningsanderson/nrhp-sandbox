#!/usr/bin/env python3
"""Trujillo, Maria J. and Juan, House (88000516), E of NM 61 and S of Eby Ranch Rd., Dwyer.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Single-file stuccoed adobe with zaguan (open roofed passage, arches notable, enclosed 1942), concrete skirt, corrugated gabled roof over original flat earthen roof/parapet, 2/2 and 4/4 double-hung, 3 single doors, adobe summer kitchen separate (not modelled). Photos 65-66 viewed.
MATCH: Point-in-footprint score 90; 268m2 footprint fits long single-file house + summer kitchen area. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 22m at 180deg, v depth 8m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88000516"; NAME='Trujillo, Maria J. and Juan, House'; GERS="4a76d95f-9e1c-4e74-a7d3-8092ed6f2f54"
ANG=180; EAVE=3.4; TOTAL=4.35; W=19.5; D=8; CU=0; CV=0
WALL=[0.93, 0.9, 0.83, 1]; ROOF=[0.48, 0.46, 0.44, 1]; ACCENT=[0.36, 0.28, 0.2, 1]; TEXTURE='stucco'
ANCHOR=(-107.87019918, 32.6249676)
FOOTPRINTS=[
 {'gersId': '4a76d95f-9e1c-4e74-a7d3-8092ed6f2f54', 'version': 4, 'outline': [[-107.8701958, 32.6250611], [-107.8703099, 32.6250157], [-107.8702042, 32.6248274], [-107.8700902, 32.6248727], [-107.8701958, 32.6250611]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000007687b949b1f75ac03b408b0002504040a4784b28b3f75ac0477eb38300504040e1f5f46cb1f75ac086522058fa4f40407d64ce8eaff75ac0e45421d4fb4f40407687b949b1f75ac03b408b0002504040',-107.87019918,32.6249676)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
W2=W/2; D2=D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features
    for t in (0.62,0.9): s.win(F,t,0.95,1.15,2.5,'rect')  # near-blank photo facade: two small windows only
    for t in (0.25, 0.75): s.win(Lf,t,0.95,1.00,2.50,'rect'); s.win(Rt,t,0.95,1.00,2.50,'rect'); s.win(Bk,t,0.95,1.00,2.50,'rect')
    # Stage 3: materials/refinement
    # Stage 6: zaguan moved off-centre (west third), front quieted to the
    # near-blank photo facade, generic parapet band replaced by viga ends;
    # house shortened so the merged summer-kitchen area is not modelled.
    s.box(-5.6,-5.1,D2-0.1,D2+0.55,0,3.35,mat='wall'); s.box(-2.4,-1.9,D2-0.1,D2+0.55,0,3.35,mat='wall')  # zaguan piers, off-centre
    s.box(-5.6,-1.9,D2-0.1,D2+0.55,3.05,3.5,mat='wall')  # zaguan arch head (enclosed 1942)
    s.win(((-5.1,D2+0.55),(-2.4,D2+0.55)),0.5,2.4,0.05,3.1,'arch')  # zaguan passage arch
    s.band(-W2,W2,-D2,D2,0,0.45,mat='trim',off=0.07)  # concrete skirt
    for t in (0.1,0.76): s.win(F,t,1.05,0.15,2.55,'door')  # single doors flanking zaguan/east rooms
    for u in (-8.5,-6.8,0.5,3.0,5.5,8.0): s.box(u-0.1,u+0.1,D2-0.25,D2+0.6,3.18,3.38,mat='accent')  # viga ends under eave
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.4m from nomination form, photo proportion and footprint scale; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()

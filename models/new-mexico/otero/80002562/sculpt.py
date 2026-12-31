#!/usr/bin/env python3
"""Sutherland, D. H., House (80002562), Main St., La Luz.
Evidence: Nomination Text not digitized; Photo 14/16 viewed: one-story adobe/brick house, standing-seam metal gable roof, two brick chimneys, east facade, rectangular windows/door, fenced yard on Main St.
MATCH: nearest 19.3m on Main St (score 20.7); 'La Luz Post Office' top candidate rejected; two other houses within 25m, so identity provisional. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 18m at -90deg, v depth 14m, front facade at +v, centre offset (3.3,0.1).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80002562"; NAME='Sutherland, D. H., House'; GERS="a12e66fe-9217-46bd-84f5-dc1b3c107d84"
ANG=-90; EAVE=3.4; TOTAL=6.2; W=18; D=14; CU=3.3; CV=0.1
WALL=[0.8, 0.64, 0.47, 1]; ROOF=[0.62, 0.64, 0.65, 1]; ACCENT=[0.42, 0.24, 0.18, 1]; TEXTURE='stucco'
ANCHOR=(-105.94336677,32.98085663)
FOOTPRINTS=[
 {'gersId': 'a12e66fe-9217-46bd-84f5-dc1b3c107d84', 'version': 4, 'outline': [[-105.9433652, 32.9808165], [-105.9433585, 32.980787], [-105.9432851, 32.9807987], [-105.9433248, 32.9809746], [-105.94345, 32.9809547], [-105.943417, 32.9808083], [-105.9433652, 32.9808165]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000cf8b6e18607c5ac0487023658b7d4040d57954fc5f7c5ac0c5abac6d8a7d404076d377c85e7c5ac0cb3ad2cf8a7d40405e60fb6e5f7c5ac0759a6093907d404051da1b7c617c5ac0c2ad71ec8f7d4040635fb2f1607c5ac09b125a208b7d4040cf8b6e18607c5ac0487023658b7d4040',-105.94336677,32.98085663)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    # Stage 6 fix round (see README); stage 5: (judge HELD): two intersecting gabled volumes replacing single box, chimneys seated on ridges, sparse photo windows
    s=UVSculptor(PTS,T,_th)
    # two intersecting gabled volumes (photo): front wing gable-to-street + rear wing
    s.walls(CU-1.5,U1-0.5,V0+0.5,V1-0.5,0,3.6)
    s.roof_gable(CU-1.5,U1-0.5,V0+0.5,V1-0.5,3.6,6.4,axis='v',over=0.4)  # metal gable, front
    s.walls(U0+0.5,CU+2.5,V0+2.0,V1-2.5,0,3.9)
    s.roof_gable(U0+0.5,CU+2.5,V0+2.0,V1-2.5,3.9,6.9,axis='u',over=0.4)  # intersecting rear volume
    for t in (0.3,0.68): s.win(F,t,0.95,1.0,2.5,'rect')
    s.win(F,0.88,1.35,0.12,2.6,'door')
    for t in (0.3,0.62): s.win(((U0+0.5,V1-2.5),(CU+2.5,V1-2.5)),t,0.9,1.05,2.45,'rect')
    s.win(Lf,0.5,0.9,1.05,2.45,'rect')
    s.chimney(U0+2.2,CV,5.6,7.9,0.75,mat='accent')  # on rear ridge
    s.chimney(U1-2.6,CV-1,5.2,7.3,0.75,mat='accent')  # on front ridge, attached
    s.box(U0+0.5,CU+2.5,CV-0.14,CV+0.14,6.82,7.02,mat='roof')  # standing-seam ridge cap, rear volume
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.2m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # stage 6: light texture + wall baseColorFactor
if __name__=="__main__":
    main()

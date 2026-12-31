#!/usr/bin/env python3
"""St. Paul's Episcopal Church (71000111), Safford and 3rd Sts., Tombstone.
Evidence read/viewed: Gothic Revival adobe church, rectangular E-W plan, 18in plastered adobe walls, steep saddle/A roof, brick bell tower on north side next to entry (replacing adobe/frame), tall gothic windows, cross finial. Photo 1 viewed.
MATCH: Named exact, score 57.1, dist 7.9m, area 169.9m2, margin 37.6. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 18.9m at 156.9deg, v depth 9.0m, modelled block offset (-1.9,0.9) within footprint; openings sit on modelled walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="71000111"; NAME="St. Paul's Episcopal Church"; GERS="27948504-8c01-497e-a6fa-ce50f1224a9a"
ANG=156.9; EAVE=4.3; TOTAL=7.9; W=18.9; D=9.0; OX=-1.9; OY=0.9
WALL=[0.9, 0.85, 0.76, 1]; ROOF=[0.45, 0.4, 0.36, 1]; ACCENT=[0.55, 0.32, 0.26, 1]; TEXTURE="stucco"
ANCHOR=(-110.06760674,31.71498020)
FOOTPRINTS=[
 {'gersId': '27948504-8c01-497e-a6fa-ce50f1224a9a', 'version': 1, 'outline': [[-110.0676651, 31.7150369], [-110.0677028, 31.7149622], [-110.0675192, 31.7148952], [-110.0674815, 31.7149698], [-110.0676651, 31.7150369]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000028e5ff9f54845bc0e8ee84a80cb73f4040f61f3e55845bc04fe042c307b73f4089f60c3c52845bc04011305f03b73f4071e5ec9d51845bc0aea0c44208b73f4028e5ff9f54845bc0e8ee84a80cb73f40",-110.06760674,31.71498020)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+OX,D2+OY),(W2+OX,D2+OY)); Bk=((W2+OX,-D2+OY),(-W2+OX,-D2+OY))
Lf=((-W2+OX,-D2+OY),(-W2+OX,D2+OY)); Rt=((W2+OX,D2+OY),(W2+OX,-D2+OY))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2+OX,W2+OX,-D2+OY,D2+OY,0,EAVE)
    s.roof_gable(-W2+OX,W2+OX,-D2+OY,D2+OY,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(W2+OX-3.4,W2+OX-0.2,-D2+OY-0.6,-D2+OY+2.6,0,8.6)  # brick bell tower, north-west entry corner
    s.roof_gable(W2+OX-3.4,W2+OX-0.2,-D2+OY-0.6,-D2+OY+2.6,8.6,10.1,axis='v',over=0.3)
    # Stage 2: openings/features on modelled walls
    for t in (0.14,0.34,0.54,0.74):
        s.win(F,t,0.85,1.15,3.6,'gothic'); s.win(Bk,t,0.85,1.15,3.6,'gothic')
    s.win(Rt,0.5,1.0,1.15,3.6,'gothic')
    TF=((W2+OX-0.2,-D2+OY-0.6),(W2+OX-0.2,-D2+OY+2.6))
    s.win(TF,0.5,1.15,0.2,2.8,'gothic'); s.win(TF,0.5,0.7,5.6,7.6,'gothic')
    # Stage 3: materials/refinement (porches attached, documented features only)
    s.box(W2+OX-1.9,W2+OX-1.7,-D2+OY+0.9,-D2+OY+1.1,10.0,11.3,mat='accent')  # tower cross
    s.box(W2+OX-2.35,W2+OX-1.25,-D2+OY+0.9,-D2+OY+1.1,10.65,10.85,mat='accent')
    s.band(W2+OX-3.4,W2+OX-0.2,-D2+OY-0.6,-D2+OY+2.6,8.25,8.6,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 7.9m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

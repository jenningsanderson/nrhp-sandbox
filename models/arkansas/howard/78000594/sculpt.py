#!/usr/bin/env python3
"""Womack-Parker House (78000594), Off AR 4, Nashville.
Evidence: Womack-Parker House (1878 Victorianized): three-bay single-pile central-hall house facing south, gable centered in south facade, rectangular plan with rear (north) additions, five-bay Eastlake front entry porch (walnut jigsaw work), screened east porch with well bay, double glass-panel entry + 3-light transom, Greek Revival antae/ogee cornice, flush boards in porch, weatherboard elsewhere, 4/4 windows, gable returns, frieze/ogee cornice, end pilasters, four corbelled chimneys (3 original). Log structures/smokehouse/cellar on property not modelled. Section 7 read; B&W photos viewed.
MATCH: score 37.4, dist 2.6 m, area 154.2 m2, margin 8.3; 16.1x9.6 m rectangle fits house+porches; smaller neighbours are outbuildings/log structures. Identity confident for main house. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16.1m at -1.7deg, v depth 9.6m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78000594"; NAME="Womack-Parker House"; GERS="b418f145-0af9-496e-bdec-064c773c0976"
ANG=-1.7; EAVE=3.8; TOTAL=6.2; W=16.1; D=9.6
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.5, 0.48, 0.45, 1]; ACCENT=[0.35, 0.3, 0.25, 1]; TEXTURE="clapboard"
ANCHOR=(-93.84666913,33.95396197)
FOOTPRINTS=[{'gersId': 'b418f145-0af9-496e-bdec-064c773c0976', 'version': 4, 'outline': [[-93.8465805, 33.9540031], [-93.8467546, 33.9540075], [-93.8467578, 33.9539208], [-93.8465836, 33.9539165], [-93.8465805, 33.9540031]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009b3bfa5f2e7657c02d6409c61cfa404034af343a317657c0c251f2ea1cfa404082a8a047317657c0b17ca7131afa40401ed5fa6c2e7657c0b14e95ef19fa40409b3bfa5f2e7657c02d6409c61cfa4040",-93.84666913,33.95396197)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
Nseg=((-W2,D2),(W2,D2)); Sseg=((W2,-D2),(-W2,-D2)); Wseg=((-W2,-D2),(-W2,D2)); Eseg=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(-W2,W2,-D2+1.8,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2+1.8,D2,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2
    for t in (0.22,0.78): s.win(Sseg,t,1.0,1.1,3.0)
    s.win(((W2,-D2+1.8),(W2,D2)),0.5,1.0,1.1,3.0); s.win(((-W2,D2),(-W2,-D2+1.8)),0.5,1.0,1.1,3.0)
    for t in (0.25,0.5,0.75): s.win(Nseg,t,1.0,1.1,3.0)
    # Stage 3
    # five-bay south porch + central cross gable
    s.box(-W2+0.4,W2-0.4,-D2,-D2+1.8,0,0.35,mat='trim')
    s.roof_shed_v(-W2+0.4,W2-0.4,-D2,-D2+1.8,3.0,3.55)
    for u in (-W2+0.7,-W2/2,0,W2/2,W2-0.7): s.column(u,-D2+0.25,0.35,3.0,0.09)
    s.rail(((-W2+0.5,-D2+0.25),(W2-0.5,-D2+0.25)),0.35,1.05,n=17)
    s.walls(-2.2,2.2,-D2+1.8,-D2+3.4,EAVE-0.6,EAVE+0.5,sides='EW')
    s.roof_gable(-2.2,2.2,-D2+1.6,-D2+3.6,EAVE+0.5,TOTAL+0.2,axis='v',over=0.25)
    s.win(((-2.2,-D2+1.8),(2.2,-D2+1.8)),0.5,1.6,0.3,2.9,'door')
    for u,v in ((-W2+0.5,0),(W2-0.5,0),(-3,D2-0.7),(3.5,D2-0.7)): s.chimney(u,v,4.6,6.5,0.65)
    s.band(-W2,W2,-D2+1.8,D2,3.55,3.8,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 6.2m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Text PDF photo pages (Photos PDF placeholder)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

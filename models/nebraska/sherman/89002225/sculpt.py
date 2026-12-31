#!/usr/bin/env python3
"""Sherman County Courthouse (89002225), 630 O St., Loup City.
Evidence: 1920-21 Beaux Arts County Citadel courthouse, 60x74ft, two stories on raised basement, flat roof, rectangular, centered south entrance pavilion, secondary west/north entries; pilasters separate two bays either side of main entrance, east/west facades five bays; white terra-cotta trim: decorative courses, water table, pilasters, second-story continuous sills, coping/parapet panels, entry pavilion, round-arched first-floor window surrounds with foliated/Adamesque ornament; red/tan brick walls; Gettysburg Address inscription over entrance (lettering not modeled); globe lights on terra-cotta pedestals flanking entry steps. Photo 1 (S+E facades) viewed.
MATCH: score 115.0 point-in-footprint + exact name match, area 439.6m2; outline main block 23.3x18.1m plus centered south entry tab vs documented 22.6x18.3m. Margin 115.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.0deg; model rect u -11.7..11.6, v -3.9..14.2 metres in that frame.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="89002225"; NAME="Sherman County Courthouse"; GERS="fb66084a-1b19-41aa-bd44-98c2fd12636f"
ANG=0.0; EAVE=9.6; TOTAL=10.3
U0,U1,V0,V1=-11.7,11.6,-3.9,14.2
WALL=[0.6, 0.42, 0.32, 1]; ROOF=[0.4, 0.39, 0.37, 1]; ACCENT=[0.24, 0.26, 0.3, 1]; TEXTURE="brick"
ANCHOR=(-98.96657935,41.27525101)
FOOTPRINTS=[{'gersId': 'fb66084a-1b19-41aa-bd44-98c2fd12636f', 'version': 2, 'outline': [[-98.9667199, 41.2753803], [-98.9667226, 41.2752178], [-98.9666186, 41.2752168], [-98.966619, 41.2751951], [-98.9665344, 41.2751943], [-98.9665341, 41.2752135], [-98.9664445, 41.2752126], [-98.9664417, 41.2753777], [-98.9667199, 41.2753803]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000001db924bddebd58c0393b63a93fa3444076d377c8debd58c077233d563aa3444024ad4214ddbd58c0a7a7d94d3aa344404d2cf015ddbd58c07d42d19739a34440609d19b3dbbd58c0d7451b9139a34440017ed7b1dbbd58c077f52a323aa344408a39083adabd58c03c399e2a3aa3444067bf492edabd58c01bc693933fa344401db924bddebd58c0393b63a93fa34440",-98.96657935,41.27525101)
T,_th=uv_transform(ANG)
S=((U0,V0),(U1,V0)); N=((U1,V1),(U0,V1)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.3,U1+0.3,V0-0.3,V1+0.3,EAVE,TOTAL,mat='trim')
    s.walls(-3.5,3.7,-6.3,V0,0,8.6)
    s.box(-3.8,4.0,-6.6,V0+0.2,8.6,9.1,mat='trim')
    # Stage 2: openings/features
    for t in (0.1,0.27,0.73,0.9): s.win(S,t,1.25,2.6,5.6,'arch'); s.win(S,t,1.15,6.3,8.9)
    s.win(((-3.5,-6.3),(3.7,-6.3)),0.5,2.0,1.0,4.4,'door')
    s.win(((-3.5,-6.3),(3.7,-6.3)),0.5,1.7,5.6,8.3,'arch')
    for seg in (E,W):
     for i in range(5):
      t=0.12+i*0.19; s.win(seg,t,1.2,2.6,5.6,'arch'); s.win(seg,t,1.1,6.3,8.9)
    for i in range(5):
     t=0.12+i*0.19; s.win(N,t,1.2,2.6,5.6,'arch'); s.win(N,t,1.1,6.3,8.9)
    s.win(W,0.5,1.3,0.6,3.4,'door'); s.win(N,0.5,1.3,0.6,3.4,'door')
    # Stage 3: materials/refinement
    s.band(U0,U1,V0,V1,1.9,2.25,mat='trim',off=0.1)
    s.band(U0,U1,V0,V1,6.05,6.3,mat='trim',off=0.08)
    s.band(U0,U1,V0,V1,9.15,9.6,mat='trim',off=0.12)
    for u in (-11.4,-7.8,-3.9,3.9,7.8,11.3): s.box(u-0.32,u+0.32,V0-0.14,V0+0.1,2.2,9.2,mat='trim')
    s.box(-3.2,3.4,-6.45,-6.28,4.65,5.35,mat='trim')
    for u in (-2.7,2.9):
     s.column(u,-7.0,0,1.5,0.22); s.win(((-3.5,-6.3),(3.7,-6.3)),0.08 if u<0 else 0.92,0.45,1.5,2.0,'disc')
    s.steps(((-3.5,-6.3),(3.7,-6.3)),0.5,w=3.2,top=1.0,n=4)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.6m/total 10.3m parapet from raised basement+two stories/photo; Overture height 7.84m low.",photo_credit="NRHP nomination Text/Photos PDFs")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

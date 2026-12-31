#!/usr/bin/env python3
"""Verden Separate School (05001416), 315 E. Ada Sipuel Ave., Chickasha.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok3-5 (see README for text-only flags). c.1915 one-room wood-frame separate school moved to Ada Sipuel Ave, faces south, concrete foundation 18in above grade, steep 1/1-pitch front gable, corrugated metal over wood shingles, drop/novelty siding once painted red, exposed rafter tails, central south entry (photo shows boarded double doors on gable end), few side windows. Photos viewed.
MATCH: name-sim 0.88 'Verden Separate School House', score 55.9 dist 6.1m area 59.6, margin 39.8; 7.8x9.7m fits one-room school. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 7.8m, v north depth 9.7m, front generally south (-v) unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="05001416"; NAME="Verden Separate School"; GERS="38dd4c1a-bf48-43af-8d80-fa7c197388f3"
ANG=0; EAVE=3.2; TOTAL=5.6; W=7.8; D=9.7
WALL=[0.55, 0.42, 0.34, 1]; ROOF=[0.62, 0.6, 0.56, 1]; ACCENT=[0.35, 0.25, 0.2, 1]; TEXTURE="wood"
ANCHOR=(-97.92891064,35.04428374)
FOOTPRINTS=[
 {'gersId': '38dd4c1a-bf48-43af-8d80-fa7c197388f3', 'version': 1, 'outline': [[-97.9288868, 35.0443189], [-97.9289595, 35.0443109], [-97.9289464, 35.044231], [-97.9288737, 35.044239], [-97.9288868, 35.0443189]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e9eb9ee1727b58c01f0ce13dac854140bff38b12747b58c09c2dc5faab8541402aef99db737b58c0153c855ca985414054e7acaa727b58c0971aa19fa9854140e9eb9ee1727b58c01f0ce13dac854140",-97.92891064,35.04428374)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2,-D2),(-W2,-D2)); Bk=((-W2,D2),(W2,D2)); Lf=((-W2,D2),(-W2,-D2)); Rt=((W2,-D2),(W2,D2))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-W2,W2,-D2,D2,0.45,EAVE); s.box(-W2-0.1,W2+0.1,-D2-0.1,D2+0.1,0,0.45,mat='trim')
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.45)
    #STAGE2
    s.win(F,0.5,2.2,0.45,2.9,'door')
    for t in (.3,.7): s.win(Lf,t,0.9,1.2,2.6); s.win(Rt,t,0.9,1.2,2.6)
    s.win(Bk,0.5,0.9,1.4,2.6)
    #STAGE3
    s.brackets(F,EAVE-0.1,n=7); s.brackets(Bk,EAVE-0.1,n=7)
    s.steps(F,0.5,w=2.6,top=0.45,n=2)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 5.6m from nomination form, story count and photo proportion; Overture height noted in README where present.",photo_credit="NRHP nomination Photos PDF / Section 7 (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

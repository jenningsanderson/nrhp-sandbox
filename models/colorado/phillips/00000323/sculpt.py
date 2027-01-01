#!/usr/bin/env python3
"""Reimer--Smith Oil Station (00000323), 109 S. Campbell Ave, Holyoke.
Evidence (text+photos): 1-story woodframe oil station pressed-steel brick-pattern siding green/cream, plan 16x29ft office 16x14ft, hipped standing-seam roof extends over pump driveway on 2 square columns, paneled door flanked 18/1 windows, brick chimney. Photo1 viewed: canopy+pumps. REJECT Phillips County Museum candidate.
MATCH: candidate#0 score36.3 dist3.7m area61m2 name=None evidence=['dist 3.7m']; problem: none; canopy footprint. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 8.8m at 179.6deg, v depth 4.9m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='00000323'; NAME='Reimer--Smith Oil Station'; GERS='4d6b7ce9-f920-430f-8518-0b769c6259af'
ANG=179.6; EAVE=3.6; TOTAL=5.0; W=8.8; D=4.9
WALL=[0.85, 0.82, 0.72, 1]; ROOF=[0.25, 0.45, 0.35, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='pressed steel'
ANCHOR=(-102.30062736, 40.58501436)
FOOTPRINTS=[{"gersId":'4d6b7ce9-f920-430f-8518-0b769c6259af',"version":1,"outline":[[-102.300582, 40.5850372], [-102.300695, 40.5850377], [-102.3006954, 40.5849801], [-102.3005824, 40.5849796], [-102.300582, 40.5850372]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000000bf148bc3c9359c0c278bc7fe24a444087c43d963e9359c0aa36ee83e24a4440b043eb973e9359c0c927bfa0e04a44403470f6bd3c9359c0e0698d9ce04a44400bf148bc3c9359c0c278bc7fe24a4440',-102.30062736,40.58501436)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,1.4,over=0.45)
    # Stage 2: openings/features
    for t in [0.167, 0.5, 0.833]:
        if not (t==0.5 and 0==0): s.win(F,t,1.35,0.9,2.76,'rect')
        s.win(Bk,t,1.05,0.9,2.76,'rect')
    for t in [0.25, 0.75]: s.win(Lf,t,1.0,0.9,2.76,'rect'); s.win(Rt,t,1.0,0.9,2.76,'rect')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.chimney(2.5,0,EAVE-0.4,TOTAL+0.9,0.85)
    s.box(-2.8,2.8,D2,D2+2.4,3.0,3.22,mat='roof')  # canopy/awning
    s.column(-2.5,D2+2.1,0,3.0,0.13); s.column(2.5,D2+2.1,0,3.0,0.13)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

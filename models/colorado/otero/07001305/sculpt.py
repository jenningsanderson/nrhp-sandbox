#!/usr/bin/env python3
"""Sculpt Adobe Stables, Arkansas Valley Fairgrounds (07001305), 800 N 9th St., Rocky Ford.
Evidence (text-only (photos not digitized)): Name of Property__________________________________________ historic name Adobe Stables, Arkansas Valley Fairgrounds____[_______________ other names/site number Horse Sheds: SOT.478___________________________ 2. Date of Action Otero County/Colorado Adobe Stables, Arkansas Valley Fairgrounds Name of Property County/State 5. The Adobe Stables are located on the eastern edge of the fairgrounds. The Adobe Stables consist of four long, rectangular stable blocks that face each other across a large open space used for saddling and other race preparations (photo 4). Slightly pitched shed roofs, which slope towards the rear, cover the single-story, rectangular plan stable blocks (photo 6). City workers have capped the walls with concrete to stabilize them; wooden roof framing rests on the concrete.
MATCH: score 32.7 dist 7.3m area 378m2 margin 25.7; chosen GERS b8ac2a35-840d-49cb-9242-54ca37b36fd7 v4. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 75.9m at 89.9deg, v depth 5.0m, front facade at +v (street side inference where not documented).
Form: 1-story shed roof, adobe; four stable blocks, modelled block only. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='07001305'; NAME='Adobe Stables, Arkansas Valley Fairgrounds'; GERS='b8ac2a35-840d-49cb-9242-54ca37b36fd7'
ANG=89.9; EAVE=3.6; TOTAL=4.6; W=75.9; D=5.0
WALL=[0.62, 0.48, 0.34, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='adobe'
ANCHOR=(-103.71595475,38.059861)
FOOTPRINTS=[{"gersId":'b8ac2a35-840d-49cb-9242-54ca37b36fd7',"version":4,"outline":[[-103.715926, 38.060205], [-103.715982, 38.060205], [-103.715984, 38.059517], [-103.715927, 38.059517], [-103.715926, 38.060205]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000ca1649bbd1ed59c0210725ccb407434094a12aa6d2ed59c0210725ccb4074340651d8eaed2ed59c02c47c8409e074340b2d47abfd1ed59c02c47c8409e074340ca1649bbd1ed59c0210725ccb4074340',-103.71595475,38.059861)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_shed_v(-W2,W2,-D2,D2,EAVE,TOTAL,over=0.4)
    # Stage 2: openings/features
    s.win(F,0.056,1.05,0.9,2.8,'rect')
    s.win(Bk,0.056,1.0,0.9,2.8,'rect')
    s.win(F,0.167,1.05,0.9,2.8,'rect')
    s.win(Bk,0.167,1.0,0.9,2.8,'rect')
    s.win(F,0.278,1.05,0.9,2.8,'rect')
    s.win(Bk,0.278,1.0,0.9,2.8,'rect')
    s.win(F,0.389,1.05,0.9,2.8,'rect')
    s.win(Bk,0.389,1.0,0.9,2.8,'rect')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'rect')
    s.win(F,0.611,1.05,0.9,2.8,'rect')
    s.win(Bk,0.611,1.0,0.9,2.8,'rect')
    s.win(F,0.722,1.05,0.9,2.8,'rect')
    s.win(Bk,0.722,1.0,0.9,2.8,'rect')
    s.win(F,0.833,1.05,0.9,2.8,'rect')
    s.win(Bk,0.833,1.0,0.9,2.8,'rect')
    s.win(F,0.944,1.05,0.9,2.8,'rect')
    s.win(Bk,0.944,1.0,0.9,2.8,'rect')
    s.win(Lf,0.25,1.0,0.9,2.8,'rect'); s.win(Rt,0.25,1.0,0.9,2.8,'rect')
    s.win(Lf,0.75,1.0,0.9,2.8,'rect'); s.win(Rt,0.75,1.0,0.9,2.8,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 4.6m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

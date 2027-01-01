#!/usr/bin/env python3
"""Sculpt Kinner, John, House (74000578), 6694 Perry Park Rd., Sedalia.
Evidence (text+photos): The Kinner House, with its truncated hip gabled roof, and the rectangular, two-storey floor plan has a single-storey wing to the rear. The stone is set in rubble squared fashion and has a natural finish. Five bays are featured on the main facade, all are high and narrow, an influence of Kinner's Germany. The four windows are flat topped and sport shaped wooden lintels, recessed within a surrounding of twin, arched radiating voussoirs while the side surroundings are plain and wooden. Rock-faced stone lugsills complete the window sets; the windows themselves are single sashed and double hung. A single stone stop rises to the centrally located doorway which is constructed in a manner (as -xlo the brass hinges and knob) it is of single leaf construction with two decorative panels and a large transom with rounded top corners.
MATCH: score 28.4 dist 11.6m area 124m2 margin 28.4; chosen GERS 686d5889-5da4-4f5f-869d-4102a1d58d63 v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 10.6m at 92.7deg, v depth 11.7m, front facade at +v (street side inference where not documented).
Form: 1-story gable roof, stone; stone house cross gables. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='74000578'; NAME='Kinner, John, House'; GERS='686d5889-5da4-4f5f-869d-4102a1d58d63'
ANG=92.7; EAVE=3.6; TOTAL=7.2; W=10.6; D=11.7
WALL=[0.6, 0.52, 0.44, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stone'
ANCHOR=(-104.9575870125,39.2718335625)
FOOTPRINTS=[{"gersId":'686d5889-5da4-4f5f-869d-4102a1d58d63',"version":2,"outline":[[-104.9574995, 39.2718898], [-104.9576428, 39.2718846], [-104.9576424, 39.2718785], [-104.9576392, 39.2718302], [-104.9576362, 39.2717836], [-104.9575701, 39.271786], [-104.9575713, 39.2718065], [-104.9574946, 39.2718093], [-104.9574995, 39.2718898]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000ed9bfbab473d5ac0d88ef348cda24340fecf06054a3d5ac09da4541dcda24340d45059034a3d5ac026fe28eacca243408757edf5493d5ac05688fd54cba24340ce1d58e9493d5ac069cb14cec9a2434028c819d4483d5ac05dc136e2c9a24340a54522d9483d5ac08c2b2e8ecaa243402f466e97473d5ac0d41faba5caa24340ed9bfbab473d5ac0d88ef348cda24340',-104.9575870125,39.2718335625)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.45)
    # Stage 2: openings/features
    s.win(F,0.167,1.05,0.9,2.8,'arch')
    s.win(Bk,0.167,1.0,0.9,2.8,'arch')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'arch')
    s.win(F,0.833,1.05,0.9,2.8,'arch')
    s.win(Bk,0.833,1.0,0.9,2.8,'arch')
    s.win(Lf,0.167,1.0,0.9,2.8,'arch'); s.win(Rt,0.167,1.0,0.9,2.8,'arch')
    s.win(Lf,0.5,1.0,0.9,2.8,'arch'); s.win(Rt,0.5,1.0,0.9,2.8,'arch')
    s.win(Lf,0.833,1.0,0.9,2.8,'arch'); s.win(Rt,0.833,1.0,0.9,2.8,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.chimney(3.0,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 7.2m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

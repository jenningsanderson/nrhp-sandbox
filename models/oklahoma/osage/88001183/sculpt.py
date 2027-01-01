#!/usr/bin/env python3
"""Hominy School (88001183), 200 blk., S. Pettit St., Hominy.
Evidence read/viewed: Section 7 + photo: Hominy Stone School 1904, 50x40ft 20ft high dressed sandstone, faces north, keystone arch front door carved 'Hominy School 1904', two 1/1 north windows + panelled door fanlight, five east windows, two windows+two doors south, west windows mostly closed 1907, hip roof brown composition over wood shingles, replicated bell tower north end with original bell, flat roof center railing, two original chimneys, shingle vents/bands front.
MATCH: score 90 point-in-footprint area 206.5m2 extents 15.8x13.1m vs nomination 15.2x12.2m, margin 70.6; rejected 3131.8m2 school complex. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 15.8m at 89.5deg, v depth 13.1m, front facade at -v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="88001183"; NAME='Hominy School'; GERS="48018370-8689-4d07-9c0d-e08bb1b8d857"
ANG=89.5; EAVE=5.4; TOTAL=8.6; W=15.8; D=13.1
WALL=[0.62, 0.55, 0.45, 1]; ROOF=[0.38, 0.28, 0.2, 1]; ACCENT=[0.2, 0.2, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-96.39077730,36.41394246)
FOOTPRINTS=[
 {'gersId': '48018370-8689-4d07-9c0d-e08bb1b8d857', 'version': 2, 'outline': [[-96.3907182, 36.4139991], [-96.3908646, 36.414], [-96.3908659, 36.4138575], [-96.3907196, 36.4138566], [-96.3907182, 36.4139991]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000edbce886011958c0668929ecfd344240818af4ec031958c0a245b6f3fd344240c86768f2031958c027da5548f9344240fff9c78c011958c0ec1dc940f9344240edbce886011958c0668929ecfd344240",-96.39077730,36.41394246)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,inset=5.6,over=0.4)
    # Stage 2: openings/features (bay rhythm from evidence)
    F=((-W2,-D2),(W2,-D2)); Bk=((W2,D2),(-W2,D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
    for t in (0.25, 0.5, 0.75): s.win(F,t,1.05,0.95,3.05,'rect')
    for t in (0.167, 0.333, 0.5, 0.667, 0.833): s.win(Lf,t,0.95,0.95,3.05,'rect'); s.win(Rt,t,0.95,0.95,3.05,'rect')
    for t in (0.333, 0.667): s.win(Bk,t,0.95,0.95,3.05,'rect')
    s.win(F,0.5,1.7,0.2,3.0,'door')  # principal entry
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE-0.12,mat='trim',off=0.08)  # cornice/eave band
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,0,0.45,mat='trim')  # foundation plinth
    s.box(-1.2,1.2,-D2+0.4,-D2+2.8,7.4,9.6,mat='wall')  # bell tower
    s.pyramid(0,-D2+1.6,1.7,1.7,9.6,11.6)  # tower pyramidal cap
    s.rail(((-3.5,1.5),(3.5,1.5)),8.4,9.1,n=9)  # flat-roof railing (simplified)
    s.chimney(-4,2,7.2,9.0,0.75); s.chimney(4,2,7.2,9.0,0.75)
    s.win(F,0.5,1.6,0.3,3.6,'arch')  # keystone arch door + fanlight
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 8.6m from nomination stories/dimensions + photo proportion; Overture height 3.5650417804718018 noted, not used as total.",photo_credit="NRHP nomination Photos PDF / cited sources in docstring")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

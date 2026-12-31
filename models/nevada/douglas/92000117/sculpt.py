#!/usr/bin/env python3
"""Douglas County High School (1477 US 395, Gardnerville).
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache tranche2-1).
1915 DeLongchamps Neo-Classical 1-story masonry high school, brick flat roof low parapet concrete cap, galvanized dentiled cornice entablature, soldier courses, central projecting pavilion S terra-cotta Doric columns open concrete stair, 1/1 sash basement windows, paired central doors transom (Photo 1).
MATCH: score 113.7 point-in-footprint polygon-overlap 0.79 (now Carson Valley Museum). Chosen GERS c4653e2e-d883-4fa3-bdba-fd3bfa25a2b7 v1, 897.5 m2,
dist 0.0 m, score 113.7, sources ['OpenStreetMap'], evidence ['point-in-footprint', 'dist 0.0m', 'polygon-overlap 0.79 of footprint'].
Anchor = footprint ring vertex-mean (-119.7514603875, 38.9437784375), never NRHP point.
Frame u at -42 deg (footprint long axis), front -v. Heights eave 6.2 /
total 6.9 m from text/photos/Overture height None.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; sign lettering not modelled."""
import math, sys
from pathlib import Path
REF="92000117"; NAME="Douglas County High School"; GERS="c4653e2e-d883-4fa3-bdba-fd3bfa25a2b7"
ANG=-42; EAVE=6.2; TOTAL=6.9
WALL=[0.68, 0.4, 0.3, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.92, 0.88, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-119.7514603875, 38.9437784375)
FOOTPRINTS=[
 {'gersId': 'c4653e2e-d883-4fa3-bdba-fd3bfa25a2b7', 'version': 1, 'outline': [[-119.7515887, 38.9438822], [-119.7517436, 38.9437489], [-119.751479, 38.9435629], [-119.7513489, 38.9436748], [-119.751403, 38.9437129], [-119.7512332, 38.943859], [-119.7513708, 38.9439558], [-119.7515159, 38.943831], [-119.7515887, 38.9438822]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000c3a27d071af05dc06523c621d17843408c3e30911cf05dc0689192c3cc7843405f28603b18f05dc0069c4aabc6784340ad58b21916f05dc09807fa55ca78434071c79bfc16f05dc01b289595cb784340d86a6a3414f05dc08484285fd0784340d74a8d7516f05dc04cef2c8bd3784340233b25d618f05dc0baf94674cf784340c3a27d071af05dc06523c621d1784340",-119.7514603875,38.9437784375)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage5: long axis parallel to street (front -v long), pavilion centred S.
    s.box(-17.65,17.65,-14.15,14.15,0,0.90,mat='trim')  # raised basement
    s.walls(-17.40,17.40,-13.90,13.90,0.90,6.20)
    s.box(-17.40,17.40,-13.90,13.90,6.20,6.55,mat='roof')
    s.band(-17.40,17.40,-13.90,13.90,6.20,6.62,mat='trim',off=0.09)  # concrete parapet cap
    s.band(-17.40,17.40,-13.90,13.90,5.55,6.20,mat='trim',off=0.14)  # entablature
    s.brackets(((-17.40,-14.32),(17.40,-14.32)),5.55,n=24)  # dentiled galvanized cornice
    s.band(-17.40,17.40,-13.90,13.90,3.15,3.42,mat='accent',off=0.06)  # soldier course
    for t in [0.07,0.17,0.27,0.73,0.83,0.93]:
        s.win(((17.40,-13.90),(-17.40,-13.90)),t,1.3,1.65,4.85,'rect')  # 1/1 sash tall
        s.win(((17.40,-13.90),(-17.40,-13.90)),t,1.15,0.15,0.75,'rect')  # basement windows
    for t in [0.25,0.75]:
        s.win(((-17.40,-13.90),(-17.40,13.90)),t,1.25,1.65,4.85,'rect')
        s.win(((17.40,13.90),(17.40,-13.90)),t,1.25,1.65,4.85,'rect')
        s.win(((-17.40,13.90),(17.40,13.90)),t,1.25,1.65,4.85,'rect')
    # central projecting pavilion, terra-cotta Doric columns, open stair
    s.walls(-4.20,4.20,-15.60,-13.90,0.90,6.45)
    s.box(-4.55,4.55,-15.95,-13.90,6.45,6.85,mat='trim')  # pavilion parapet/cornice
    for u in [-3.7,-1.25,1.25,3.7]:
        s.column(u,-15.85,0.90,5.85,0.27,mat='accent'); s.box(u-0.42,u+0.42,-16.27,-15.43,5.85,6.20,mat='accent')
    s.box(-4.55,4.55,-16.10,-13.90,6.20,6.45,mat='trim')  # pavilion entablature
    s.win(((4.20,-15.60),(-4.20,-15.60)),0.5,2.5,0.90,4.15,'door')  # paired central doors
    s.win(((4.20,-15.60),(-4.20,-15.60)),0.5,2.5,4.15,4.95,'rect')  # transom
    for t in [0.16,0.84]: s.win(((4.20,-15.60),(-4.20,-15.60)),t,1.1,1.65,4.85,'rect')
    s.steps(((4.20,-15.60),(-4.20,-15.60)),0.5,w=5.0,top=0.90,n=5)  # open concrete stair
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2/total 6.9 m from Section 7/photos; Overture height None. Match: score 113.7 point-in-footprint polygon-overlap 0.79 (now Carson Valley Museum)",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

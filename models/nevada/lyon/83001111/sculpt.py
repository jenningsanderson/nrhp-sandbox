#!/usr/bin/env python3
"""I.O.O.F. Building, Mason Valley (83001111), Yerington, Nevada.
Evidence: 1913-14 DeLongchamps IOOF, 60x120 ft, poured concrete, east front + north facade brick American bond, flat asphalt roof, string courses, minimal parapet, former sheet-metal cornice E/N, original east storefronts, 2nd-floor 1/1 sliding sash with arched brick lintels, north multi-pane windows, 3rd floor banquet/kitchen. Photo 1: 3-story brick front, 5 arched 2nd-floor windows, dark storefront level, side wall receding.
Match: ASSUMPTIVE: no candidate >=34 or <=25 m (best 8.4/31.6 m). East strip cand1 623 m2 (13.2x49.2 m) chosen over west strip cand0 481 m2: it fronts Main St (east facade) and area is closest to 60x120 ft=669 m2; strips are merged commercial row, so model occupies north 18.3 m of strip (north facade/Van Ness corner) at footprint depth 13 m vs nomination 36.6 m depth - truncated, flagged. u=90deg north along front, front east (-v).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 90 deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (2026-12-30, HELD judge): full 18.3x36.6 m nomination plan (depth west across merged row, front kept on matched strip), 5 arched 2nd-floor windows, regular storefront bays, north multi-pane bays both floors, redder American-bond brick, string courses + E/N cornice."""
import math, sys
from pathlib import Path
REF="83001111"; NAME='I.O.O.F. Building, Mason Valley'; GERS="6a05f1dc-e02b-4351-bc69-e1cb32db5eee"
ANG=90; EAVE=10.6; TOTAL=11.4
WALL=[0.56,0.32,0.26,1]; ROOF=[0.3,0.29,0.28,1]; ACCENT=[0.15,0.17,0.2,1]; TEXTURE="brick"
ANCHOR=(-119.17042992500001,38.984449425)
FOOTPRINTS=[
 {'gersId': '6a05f1dc-e02b-4351-bc69-e1cb32db5eee', 'version': 4, 'outline': [[-119.1705063, 38.9842281], [-119.1703604, 38.9842267], [-119.1703536, 38.9846708], [-119.1704994, 38.9846721], [-119.1705063, 38.9842281]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c4904193e9ca5dc0f1a6b62ffb7d434025a24e2fe7ca5dc0cd2cf823fb7d43406030c912e7ca5dc0c0a959b1097e434035bf5076e9ca5dc04e6441bc097e4340c4904193e9ca5dc0f1a6b62ffb7d4340",-119.17042992500001,38.984449425)
T,_th=uv_transform(ANG)

def massing(s):
    # Full nomination plan 60x120 ft (18.3x36.6 m): east front kept on the
    # matched strip, depth extended west (+v) across the merged row.
    s.walls(6.0,24.4,-6.5,30.1,0,10.6)
    s.box(5.8,24.6,-6.7,30.3,10.6,11.4,mat='wall')
    s.box(6.4,24.0,-6.1,29.7,11.35,11.5,mat='roof')
def openings(s):
    for i in range(5):
     u=8.2+i*3.7
     s.win(((6.0,-6.5),(24.4,-6.5)),(u-6.0)/18.4,1.3,5.2,8.6,'arch')
     s.win(((6.0,-6.5),(24.4,-6.5)),(u-6.0)/18.4,2.5,0.5,3.9,'rect')
    # north (Van Ness) multi-pane bays along full depth, both floors
    for v in (-3,2,7,12,17,22,27):
     s.win(((24.4,-6.5),(24.4,30.1)),(v+6.5)/36.6,1.4,5.4,8.4)
     s.win(((24.4,-6.5),(24.4,30.1)),(v+6.5)/36.6,1.4,1.2,3.8)
    for v in (0,10,20):
     s.win(((6.0,30.1),(6.0,-6.5)),(30.1-v)/36.6,1.2,5.4,8.2)
    for u in (10,15,20):
     s.win(((24.4,30.1),(6.0,30.1)),(24.4-u)/18.4,1.2,5.4,8.2)
def refine(s):
    s.band(6.0,24.4,-6.5,30.1,4.35,4.7,mat='trim',off=0.09)
    s.band(6.0,24.4,-6.5,30.1,9.0,9.3,mat='trim',off=0.07)
    s.seg((5.9,-6.62),(24.5,-6.62),10.0,10.6,'trim',0.1)
    s.seg((24.52,-6.6),(24.52,30.2),10.0,10.6,'trim',0.1)
    s.band(6.0,24.4,-6.5,30.1,0,0.5,mat='trim',off=0.06)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.6/parapet 11.4 m: 3-story lodge/commercial block, Photo 1 proportions.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

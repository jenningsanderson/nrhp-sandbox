#!/usr/bin/env python3
"""1938 Lincoln County Courthouse (02000820), Pioche, Nevada.
Evidence: 1938, 2-story concrete Art Deco, 102x48 ft (31.1x14.6 m), flat parapet roof, 1-story end wings (first floor extends beyond second at both ends), white with gray horizontal band, raised integral letters above 2nd-floor front windows, metal casements, spandrels, horizontal grooves. Photo 1: symmetric front, central door, paired windows, date spandrel over door.
Match: cand0 score 90 point-in-footprint, 556 m2; outline stepped (38x17 m uv) vs 31.1x14.6 nomination rectangle - model uses nomination plan centred on footprint axes, front south (-v).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -4 deg.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (2026-12-30, HELD judge): full casement rhythm (front 4-panel sets, 2nd-floor 3-panel sets, rear/side sets), spandrels over 1st-floor windows, gray triple groove band, raised-letter band + 1938 date spandrel; nomination 31.1x14.6 m rectangle kept centred in wider stepped outline."""
import math, sys
from pathlib import Path
REF="02000820"; NAME='1938 Lincoln County Courthouse'; GERS="df30aded-74d9-47a8-b951-ad0c1012ecff"
ANG=-4; EAVE=7.6; TOTAL=8.4
WALL=[0.94,0.93,0.9,1]; ROOF=[0.25,0.27,0.3,1]; ACCENT=[0.42,0.45,0.48,1]; TEXTURE="stucco"
ANCHOR=(-114.45103781,37.93706765)
FOOTPRINTS=[
 {'gersId': 'df30aded-74d9-47a8-b951-ad0c1012ecff', 'version': 1, 'outline': [[-114.4510763, 37.9371058], [-114.4512394, 37.937115], [-114.4512471, 37.9370308], [-114.4511676, 37.9370263], [-114.4511715, 37.9369832], [-114.4508219, 37.9369634], [-114.4508098, 37.937097], [-114.4508862, 37.9371013], [-114.4508844, 37.9371215], [-114.4510739, 37.9371322], [-114.4510763, 37.9371058]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000000b20216fde9c5cc02af23515f3f74240ab6a381be19c5cc0a7cb6262f3f742408d3a843be19c5cc020ac10a0f0f74240f3c011eedf9c5cc0f6fe507af0f74240c9586dfedf9c5cc06273c410eff7424084341944da9c5cc04546ac6aeef74240d8ed5811da9c5cc0011764cbf2f74240efcdca51db9c5cc0014576eff2f74240b4113e4adb9c5cc07270e998f3f7424011251065de9c5cc0a783abf2f3f742400b20216fde9c5cc02af23515f3f74240",-114.45103781,37.93706765)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-15.5,15.5,-7.3,7.3,0,3.9); s.walls(-11,11,-7.3,7.3,3.9,7.6)
    s.box(-15.7,15.7,-7.5,7.5,3.9,4.05,mat='trim'); s.box(-11.2,11.2,-7.5,7.5,7.6,8.4,mat='wall')
    s.box(-15.7,-11,-7.5,7.5,3.9,4.35,mat='roof'); s.box(11,15.7,-7.5,7.5,3.9,4.35,mat='roof')
def openings(s):
    # Front: two 4-panel casement sets + wing windows; spandrel over each.
    for u in (-13.8,-12.4,-9.3,-8.1,-6.9,-5.7,5.7,6.9,8.1,9.3,12.4,13.8):
     s.win(((-15.5,-7.3),(15.5,-7.3)),(u+15.5)/31,1.0,1.1,3.0,mat='roof')
     s.box(u-0.55,u+0.55,-7.48,-7.32,3.05,3.5,mat='accent')
    # Second floor front: three 3-panel sets (centres -7,0,7)
    for c in (-7,0,7):
     for du in (-1.25,0,1.25): s.win(((-11,-7.3),(11,-7.3)),(c+du+11)/22,1.05,4.7,6.85,mat='roof')
    s.win(((-15.5,-7.3),(15.5,-7.3)),0.5,2.2,0.15,3.1,'rect',mat='roof')
    # Rear: six sets on projecting 2nd floor, wing windows below
    for u in (-9.5,-7.5,-4.5,-2.5,2.5,4.5,7.5,9.5):
     s.win(((11,7.3),(-11,7.3)),(11-u)/22,1.05,4.7,6.85,mat='roof')
    for u in (-13.5,-12,12,13.5):
     s.win(((15.5,7.3),(-15.5,7.3)),(15.5-u)/31,1.0,1.1,3.0,mat='roof')
    for v in (-4.5,-1.5,1.5,4.5):
     s.win(((15.5,-7.3),(15.5,7.3)),(v+7.3)/14.6,1.0,1.1,3.0,mat='roof')
     s.win(((-15.5,7.3),(-15.5,-7.3)),(7.3-v)/14.6,1.0,1.1,3.0,mat='roof')
def refine(s):
    for i in range(3): s.band(-15.5,15.5,-7.3,7.3,3.52+i*0.16,3.64+i*0.16,mat='accent',off=0.08)
    for i in range(3): s.band(-11,11,-7.3,7.3,6.95+i*0.2,7.07+i*0.2,mat='accent',off=0.06)
    s.box(-6.5,6.5,-7.52,-7.34,7.05,7.55,mat='trim')
    for i in range(13): s.box(-6.0+i*1.0,-5.55+i*1.0,-7.66,-7.52,7.18,7.44,mat='accent')
    s.box(-1.3,1.3,-7.52,-7.34,3.25,3.85,mat='accent')
    for i in range(4): s.box(-0.85+i*0.48,-0.55+i*0.48,-7.64,-7.52,3.42,3.68,mat='trim')
    s.steps(((-15.5,-7.3),(15.5,-7.3)),0.5,w=3.0,top=0.45,n=3)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6/parapet 8.4 m: 2-story concrete courthouse, Photo 1 proportions; no Overture height.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

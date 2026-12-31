#!/usr/bin/env python3
"""Grand Canyon Power House (87001411), Off West Rim Dr., Grand Canyon National Park.
Evidence (text+photos): Section 7 + photo viewed: Grand Canyon Power House, large reinforced-concrete, native stone veneer lower two-thirds, exposed-aggregate concrete upper third, decorative wood cornice + balcony wrapping 3+ sides on cantilevered stones, jigsawn railing, Swiss-Chalet gently sloped gable roofs rolled composition, smaller west wing no balcony, multi-story steel-sash windows concrete lintels/spandrels, quoins.
MATCH: Point-in-footprint score 90, area 1131.6 m2 rectangle 39.4x28.7 m. GERS c3159937-5a1b-493a-814b-b90cafb2ed94 v2 score 90.0 dist 0.0m area 1131.6m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 171.72deg (footprint longest edge),
u -19.7..19.7m, v -14.4..14.4m; openings on modelled walls, not bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="87001411"; NAME="Grand Canyon Power House"; GERS="c3159937-5a1b-493a-814b-b90cafb2ed94"
ANG=171.72; EAVE=8.6; TOTAL=11.0
WALL=[0.42, 0.36, 0.3, 1]; ROOF=[0.28, 0.26, 0.24, 1]; ACCENT=[0.3, 0.2, 0.13, 1]; TEXTURE="stone"
ANCHOR=(-112.14070920,36.05570832)
FOOTPRINTS=[
 {'gersId': 'c3159937-5a1b-493a-814b-b90cafb2ed94', 'version': 2, 'outline': [[-112.1404697, 36.0558113], [-112.1409027, 36.0558626], [-112.1409487, 36.0556053], [-112.1405157, 36.0555541], [-112.1404697, 36.0558113]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000de59f74fd085cc0a61f1ed324074240c21ac28c04095cc0e6087481260742407a3ab24d05095cc0fd7d10131e074240c5049035fe085cc0515491651c0742400de59f74fd085cc0a61f1ed324074240",-112.14070920,36.05570832)
T,_th=uv_transform(ANG)

def stage1():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: +u is west here; smaller west wing is a distinct, narrower,
    # lower volume (cornice, NO balcony per nomination), main block east of it.
    s.walls(-19.7,9.0,-14.4,14.4,0,5.7)         # main: stone veneer lower two-thirds
    s.walls(-19.7,9.0,-14.4,14.4,5.7,8.6,mat='trim')  # exposed-aggregate upper third
    s.roof_gable(-19.7,9.0,-14.4,14.4,8.6,11.0,axis='u',over=1.1)  # gentle chalet gable
    s.walls(9.0,19.7,-10.0,10.0,0,4.9)          # west wing stone lower
    s.walls(9.0,19.7,-10.0,10.0,4.9,7.4,mat='trim')   # west wing aggregate upper
    s.roof_gable(9.0,19.7,-10.0,10.0,7.4,9.4,axis='u',over=0.9)  # wing chalet gable, lower
    return s
def stage2(s):
    F=((-19.7,14.4),(9.0,14.4)); Bk=((9.0,-14.4),(-19.7,-14.4))
    for t in (0.10,0.24,0.38,0.52,0.66,0.80,0.93):
        s.win(F,t,1.9,1.2,5.2); s.win(Bk,t,1.9,1.2,5.2)   # multi-story steel sash
        s.win(F,t,1.5,6.2,8.0); s.win(Bk,t,1.5,6.2,8.0)   # upper windows in aggregate band
    WF=((9.0,10.0),(19.7,10.0)); WB=((19.7,-10.0),(9.0,-10.0))
    for t in (0.28,0.55,0.82):
        s.win(WF,t,1.7,1.2,4.4); s.win(WB,t,1.7,1.2,4.4)
        s.win(WF,t,1.3,5.4,6.9); s.win(WB,t,1.3,5.4,6.9)
    for seg in (((19.7,10.0),(19.7,-10.0)),((-19.7,-14.4),(-19.7,14.4))):
        for t in (0.25,0.5,0.75): s.win(seg,t,1.8,1.2,5.0)
    s.win(F,0.5,1.8,0.15,3.0,'door')
def stage3(s):
    # balcony wrapping front+ends at stone/concrete junction, cantilevered supports + rail
    # Balcony wraps main block front + east end only; west wing has none.
    s.box(-19.7,9.0,14.4,15.9,5.55,5.78,mat='accent')
    s.box(-21.0,-19.7,-14.4,14.4,5.55,5.78,mat='accent')
    s.rail(((-19.7,15.85),(9.0,15.85)),5.78,6.75,n=22)
    s.rail(((-20.95,-14.4),(-20.95,14.4)),5.78,6.75,n=20)
    for u in range(-18,9,6): s.box(u-0.5,u+0.5,14.4,15.7,4.7,5.55,mat='wall')  # cantilever stones
    s.band(-19.7,9.0,-14.4,14.4,8.25,8.6,mat='accent',off=0.14)  # main wood cornice
    s.band(9.0,19.7,-10.0,10.0,7.05,7.4,mat='accent',off=0.14)   # wing cornice (no balcony)
    s.brackets(((-19.7,14.4),(9.0,14.4)),8.25,n=16)
    for u,v in ((-19.7,14.4),(9.0,14.4),(-19.7,-14.4),(19.7,10.0),(19.7,-10.0)):
        s.box(u-0.55,u+0.55,v-0.55,v+0.55,0,5.0,mat='wall')       # quoins
    s.steps(((-19.7,14.4),(9.0,14.4)),0.5,w=3.2,top=0.6,n=3)

def build():
    s=stage1(); stage2(s); stage3(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6/total 11.0 m from multi-story form+photo; Overture 7.53 m below eave, rejected.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

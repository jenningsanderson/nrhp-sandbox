#!/usr/bin/env python3
"""Religious Society of Friends Meetinghouse (80000421), 141 Central Ave., Dover.
Evidence read/viewed: NPS nomination Section 7 (Text PDF) + Photos PDF viewed.
1768 two-story 5-bay gable-roofed clapboard post-and-beam meetinghouse, main block 50x37 ft, molded cornice continued across gable ends, 12/12 and 12/8 sash with three-part caps and bracketed sills, small non-original chimney center ridge, one-story vestibule (early 19th c.) flush-boarded gable, 3 pilasters, broad triangular pediment, separate men's/women's six-panel doors, narrow 6/1 side windows, cement steps. Footprint long axis is N-S with Central Ave west, so vestibule modelled on west long facade (nomination 'south' facade). Photo viewed: tall clapboard long side, 12-pane sash, stone foundation.
MATCH: Top candidate 95ca280a dist 9.5 m area 207.3 m2 plan 18.4x11.3 m vs main block 15.2x11.3 m (extra length = vestibule/footprint merge); nearest <=25 m, assumptive identity_held, west of Central Ave as described, 130 Central candidate rejected (office suites, 87 m).
Anchor = footprint ring vertex-mean (-70.8729484,43.1866249), never NRHP point.
Frame: u at 83.1 deg from east, dimensions explicit in build().
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="80000421"; NAME="Religious Society of Friends Meetinghouse"; GERS="95ca280a-699a-4944-9091-6302cd464603"
ANG=83.1; EAVE=6.4; TOTAL=9.7
WALL=[0.92, 0.91, 0.86, 1]; ROOF=[0.34, 0.33, 0.32, 1]; ACCENT=[0.3, 0.31, 0.29, 1]; TEXTURE="clapboard"
ANCHOR=(-70.8729484,43.1866249)
FOOTPRINTS=[{'gersId': '95ca280a-699a-4944-9091-6302cd464603', 'version': 4, 'outline': [[-70.8728653, 43.1867015], [-70.8730042, 43.1867137], [-70.8730316, 43.1865484], [-70.8728926, 43.1865362], [-70.8728653, 43.1867015]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000c546b06ddb751c09c4eb2d5e59745405211024ddfb751c08a9b093ce6974540f997eebfdfb751c0818f66d1e0974540e87aec78ddb751c093420f6be09745400c546b06ddb751c09c4eb2d5e5974540",-70.8729484,43.1866249)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.6,7.6,-5.65,5.65,0,EAVE)
    s.roof_gable(-7.6,7.6,-5.65,5.65,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(-2.6,2.6,5.65,9.0,0,3.9)
    s.roof_gable(-2.6,2.6,5.65,9.0,3.9,5.5,axis='v',over=0.3)
    W=((-7.6,9.0),(7.6,9.0)); E=((7.6,-5.65),(-7.6,-5.65)); N=((7.6,5.65),(7.6,-5.65)); S=((-7.6,-5.65),(-7.6,5.65))
    for u in (-6.0,-3.6,3.6,6.0):
        s.win(((-7.6,5.65),(7.6,5.65)),(u+7.6)/15.2,0.95,1.3,3.6); s.win(((-7.6,5.65),(7.6,5.65)),(u+7.6)/15.2,0.95,4.4,6.0)
    for u in (-6.0,-3.6,-1.2,1.2,3.6,6.0):
        s.win(E,(7.6-u)/15.2,0.95,1.3,3.6); s.win(E,(7.6-u)/15.2,0.95,4.4,6.0)
    for seg in (N,S):
        for t in (0.28,0.72):
            s.win(seg,t,0.9,1.3,3.6); s.win(seg,t,0.9,4.4,6.0)
    for u in (-1.25,1.25): s.win(((-2.6,9.0),(2.6,9.0)),(u+2.6)/5.2,1.05,0.45,2.85,'door')
    s.win(((-2.6,5.65),(-2.6,9.0)),0.5,0.7,1.3,2.9); s.win(((2.6,9.0),(2.6,5.65)),0.5,0.7,1.3,2.9)
    s.band(-7.6,7.6,-5.65,5.65,6.05,6.4,mat='trim',off=0.1)
    s.chimney(0,0,9.2,TOTAL+0.8,w=0.75)
    s.steps(((-2.6,9.0),(2.6,9.0)),0.5,w=3.4,top=0.45,n=3)
    s.band(-7.6,7.6,-5.65,5.65,0,0.55,mat='accent',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.7m from nomination form, stated dimensions and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

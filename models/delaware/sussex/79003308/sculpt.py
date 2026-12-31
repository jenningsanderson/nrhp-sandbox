#!/usr/bin/env python3
"""Harmony Church (Rt. 24, E of CR 313, Millsboro).
Evidence: Text Sec.7 (item 2): late-19th-c. Gothic church, 'wood frame building is covered with asbestos siding and rests on a rock-faced concrete block foundation. The gable front has a lancet window with Y-tracery. Entrance is through a two-story crenelated tower at the junction of the main block and a lower two-bay wing. The door and window above form a wide lancet opening. The windows along the east side are lancets... On the west side is what appears to be a more modern wing.' Photos PDF not digitized; photo embedded in Text PDF p.6 (view to west) viewed: white main block, dark steep gable, five lancets along the east elevation (main + lower wing), crenelated tower at SE junction.
MATCH: Top candidate chosen: point-in-footprint, score 104.4, dist 0.0 m, area 444.5 m2, Overture name 'Marmony United Methodist Church' (apparent typo for Harmony). Footprint is merged: historic main block x-2.5..8.7/y-7.4..9.9, east tower+lower wing strip x8.8..14.0/y-6.5..2.7, and a large modern west wing/hall x-20..-2.5/y-7..11 (text's 'more modern wing', since enlarged). All three masses modelled, modern wing plain and flagged; anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79003308"; NAME="Harmony Church"; GERS="38425cf2-e6df-481c-b4a7-317bdf2db495"
ANG=0; EAVE=4.6; TOTAL=9.4
WALL=[0.88, 0.87, 0.82, 1]; ROOF=[0.28, 0.27, 0.28, 1]; ACCENT=[0.4, 0.5, 0.58, 1]; TEXTURE="clapboard"
ANCHOR=(-75.21872778, 38.606057125)
FOOTPRINTS=[
 {'gersId': '38425cf2-e6df-481c-b4a7-317bdf2db495', 'version': 2, 'outline': [[-75.218594, 38.6060219], [-75.2185655, 38.6060225], [-75.2185673, 38.6060818], [-75.2186288, 38.6060807], [-75.2186308, 38.6061477], [-75.2187581, 38.6061454], [-75.2187562, 38.6060789], [-75.2187769, 38.6060785], [-75.2187763, 38.6060605], [-75.2187573, 38.6060609], [-75.2187567, 38.6060434], [-75.2188532, 38.6060415], [-75.2188572, 38.6061582], [-75.2189611, 38.606156], [-75.2189555, 38.6059917], [-75.2187569, 38.6059958], [-75.2187567, 38.6059897], [-75.2186268, 38.6059923], [-75.218627, 38.6059972], [-75.2185933, 38.6059979], [-75.218594, 38.6060219]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000150000008446b071fdcd52c074942820924d43402ba226fafccd52c0f1113125924d4340675eb301fdcd52c0b4d9a216944d4340ae7da603fecd52c04f9e680d944d43407ef9090cfecd52c0d705723f964d43400c4ff92100ce52c078cf262c964d43400633011a00ce52c0d8254ffe934d4340b2a7d37000ce52c08527f4fa934d4340f4684f6e00ce52c0de72f563934d4340b8509e1e00ce52c032715067934d4340fa111a1c00ce52c0737a83d4924d4340ff27dab001ce52c0684293c4924d4340a01fa1c101ce52c0e3998697964d434028e66a7503ce52c018231285964d4340e1f1ed5d03ce52c0df92d222914d43408fd1f01c00ce52c0b6413745914d4340fa111a1c00ce52c03f9b0b12914d4340dd0143fbfdcd52c05c10db27914d434072c119fcfdcd52c0d9bbf550914d4340fba7c06efdcd52c0ebf8d456914d43408446b071fdcd52c074942820924d4340",-75.21872778,38.606057125)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-2.7,8.9,-7.6,10.1,0,0.4,mat='roof'); s.box(8.6,14.2,-6.7,2.9,0,0.4,mat='roof'); s.box(-20.1,-2.3,-7.2,-1.5,0,0.4,mat='roof'); s.box(-20.3,-10.9,-1.9,11.2,0,0.4,mat='roof')  # stage-5: L-shaped merged footprint, not full rectangle  # rock-faced concrete block foundation, split per mass
    s.walls(-2.5,8.7,-7.4,9.9,0,4.6)  # historic main block
    s.roof_gable(-2.5,8.7,-7.4,9.9,4.6,8.2,axis="v",over=0.4)
    s.walls(8.8,12.6,-6.5,-2.7,0,8.6)  # stage-5: narrower 3.8m-square crenelated tower per Text p.6 photo (was 5.2x5.7)
    s.box(8.8,12.6,-6.5,-2.7,8.6,8.85,mat='roof')
    s.walls(8.8,14.0,-2.7,2.7,0,3.4)  # lower two-bay east wing
    s.roof_gable(8.8,14.0,-2.7,2.7,3.4,5.2,axis="v",over=0.35)
    # stage-5: modern hall as footprint-true L (south strip + NW block), lowered/plain so historic church reads first; was full 17.5x18 rectangle overfilling NE quadrant with malformed inset roof
    s.walls(-19.9,-2.5,-7.0,-1.7,0,3.4); s.roof_gable(-19.9,-2.5,-7.0,-1.7,3.4,5.0,axis="u",over=0.3)
    s.walls(-20.1,-11.1,-1.7,11.0,0,3.4); s.roof_gable(-20.1,-11.1,-1.7,11.0,3.4,5.0,axis="v",over=0.3)
def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="gothic": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((-2.5,-7.4),(8.7,-7.4),[0.5],1.8,1.4,5.8)  # gable-front Y-tracery lancet
    for cy in (3.8,6.2,8.6): s.win(((8.7,cy-0.55),(8.7,cy+0.55)),0.5,0.95,1.3,4.1,"gothic")  # east main lancets
    for cy in (-1.2,1.2): s.win(((14.0,cy-0.5),(14.0,cy+0.5)),0.5,0.9,1.1,3.1,"gothic")  # east wing lancets (photo total five)
    W((8.8,-6.5),(12.6,-6.5),[0.5],1.8,0.1,2.8,"door")  # wide lancet opening: door...
    W((8.8,-6.5),(12.6,-6.5),[0.5],1.5,3.2,6.0)  # ...and window above
    W((12.6,-6.5),(12.6,-2.7),[0.5],0.9,4.2,6.4)
    W((8.7,9.9),(-2.5,9.9),[0.35,0.65],1.0,1.3,4.1)  # rear lancets inferred
    for cx in (-17,-13,-9,-5): s.win(((cx-0.7,-7.0),(cx+0.7,-7.0)),0.5,1.1,0.9,2.5,"rect")  # modern hall, sparse
    W((-19.9,-7.0),(-19.9,-1.7),[0.5],1.6,0.1,2.6,"door")
def refine(s):
    s.band(8.8,12.6,-6.5,-2.7,8.35,8.85,mat='wall',off=0.12)  # solid crenelated parapet base
    for cx in (9.5,10.7,11.9):
        s.box(cx-0.45,cx+0.45,-6.72,-6.28,8.85,9.4,mat='wall'); s.box(cx-0.45,cx+0.45,-2.92,-2.48,8.85,9.4,mat='wall')
    for cy in (-5.7,-4.6,-3.5):
        s.box(8.58,9.02,cy-0.4,cy+0.4,8.85,9.4,mat='wall'); s.box(12.38,12.82,cy-0.4,cy+0.4,8.85,9.4,mat='wall')
    s.band(-2.5,8.7,-7.4,9.9,4.35,4.6,mat='trim',off=0.08)
    s.steps(((8.8,-6.5),(12.6,-6.5)),0.5,w=2.4,top=0.4,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 4.6/ridge 8.2 m, crenelated tower 9.4 m from Text p.6 photo proportions; Overture height 2.83 m rejected.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

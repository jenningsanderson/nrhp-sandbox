#!/usr/bin/env python3
"""Grasmere Schoolhouse #9 and Town Hall (90001350), 87 Center St., Goffstown.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1889 Queen Anne 2.5-story wood school/town hall, T-plan: main block ~55x40ft long elevation to Center St, central projecting pavilion+tower, clapboard/shingle/patterned boards, slate jerkin-head gable w/ copper cresting, doubled facade windows, ends 4x 6/6 per floor, pavilion 3 doors under triple-arcade gable portico on square fluted columns, 3 upper pavilion windows (center arched), pavilion hip roof, 3-stage tower: flared slate base w/ 3-part window, open belfry semicircular arch each face shingled, tall pyramidal slate roof copper finial/weathervane.
MATCH: confident: point-in-footprint, score 106.7, Overture name 'Grasmere Town Hall'. GERS f9f61632-9c75-4b92-aa5c-0db35addaf07 v2 score 106.7 dist 0.0m area 267.3m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 5deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="90001350"; NAME="Grasmere Schoolhouse #9 and Town Hall"; GERS="f9f61632-9c75-4b92-aa5c-0db35addaf07"
ANG=5; EAVE=7.8; TOTAL=17.2
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.32, 0.33, 0.36, 1]; ACCENT=[0.25, 0.3, 0.35, 1]; TEXTURE="clapboard"
ANCHOR=(-71.545531700,43.021777687)
FOOTPRINTS=[
 {'gersId': 'f9f61632-9c75-4b92-aa5c-0db35addaf07', 'version': 2, 'outline': [[-71.5454376, 43.021884], [-71.5456543, 43.0218678], [-71.5456381, 43.0217517], [-71.5455809, 43.0217559], [-71.5455749, 43.0217131], [-71.5454704, 43.0217209], [-71.5454762, 43.021762], [-71.5454212, 43.0217661], [-71.5454376, 43.021884]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000008f801b73e8e251c020274c18cd824540fe5a0300ece251c0f1ea6690cc824540e7bc10bcebe251c0f3107cc2c8824540a0b426cceae251c05e7fb7e5c88245402f41fcb2eae251c08832af7ec7824540e83baefce8e251c0e1911dc0c7824540c4ef0115e9e251c0d525e318c9824540e322522ee8e251c0abd4473bc98245408f801b73e8e251c020274c18cd824540",-71.545531700,43.021777687)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-9,8.8,-2.1,11,0,7.8)  # main block 17.8x13.1m (~55x40ft+)
    s.roof_gable(-9,8.8,-2.1,11,7.8,11.2,axis='u',over=0.45)
    s.walls(-4.2,4.4,-6.8,-2.1,0,7.8)  # central pavilion
    s.roof_hip(-4.2,4.4,-6.8,-2.1,7.8,9.8,2.2,over=0.4)
    s.walls(-1.9,1.9,-6.3,-2.6,9.2,11.6)  # tower stage 1, flared base approximated
    s.walls(-1.7,1.7,-6.1,-2.8,11.6,14.0)  # open belfry stage
    s.pyramid(0,-4.45,2.1,2.1,14.0,17.2)  # pyramidal slate tower roof

    F=((8.8,-2.1),(-9,-2.1)); PF=((4.4,-6.8),(-4.2,-6.8)); Wf=((-9,-2.1),(-9,11)); Ef=((8.8,11),(8.8,-2.1)); Bk=((-9,11),(8.8,11))
    for t in (0.08,0.16,0.84,0.92):
        s.win(F,t,0.95,1.1,3.4); s.win(F,t,0.95,4.4,6.8)
    for t in (0.2,0.5,0.8): s.win(PF,t,1.15,0.1,3.2,'door')
    s.win(PF,0.2,0.9,4.4,6.8); s.win(PF,0.8,0.9,4.4,6.8); s.win(PF,0.5,1.1,4.3,6.9,'arch')
    for seg in (Wf,Ef):
        for t in (0.18,0.4,0.62,0.84):
            s.win(seg,t,0.9,1.1,3.4); s.win(seg,t,0.9,4.4,6.8)
    for t in (0.2,0.45,0.7,0.88):
        s.win(Bk,t,0.9,1.1,3.4); s.win(Bk,t,0.9,4.4,6.8)
    TF=((1.9,-6.3),(-1.9,-6.3))
    for t in (0.25,0.5,0.75): s.win(TF,t,0.8,9.9,11.3)
    for seg in (((1.7,-6.1),(-1.7,-6.1)),((-1.7,-2.8),(1.7,-2.8)),((-1.7,-6.1),(-1.7,-2.8)),((1.7,-2.8),(1.7,-6.1))):
        s.win(seg,0.5,1.7,11.9,13.9,'arch')

    s.box(-3.6,3.6,-7.7,-6.8,3.35,3.55,mat='trim')  # portico slab
    s.roof_gable(-3.6,3.6,-7.7,-6.6,3.55,4.7,axis='v',over=0.15)
    for u in (-3.2,-1.1,1.1,3.2): s.column(u,-7.45,0,3.35,0.13)
    for t in (0.22,0.5,0.78): s.win(((3.6,-7.7),(-3.6,-7.7)),t,1.5,0.4,3.3,'arch')
    s.band(-9,8.8,-2.1,11,7.35,7.8,mat='trim',off=0.12)  # projecting cornice
    s.brackets((( -9,-2.5),(8.8,-2.5)),7.35,n=14)
    s.band(-9,8.8,-2.1,11,0,0.7,mat='accent',off=0.06)  # stone foundation
    s.box(-0.06,0.06,-4.51,-4.39,17.2,18.0,mat='trim')  # finial/weathervane post
    s.steps(PF,0.5,w=3.4,top=0.35,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8/total 17.2m tower: 2.5-story form + photo proportion; Overture height 6.8m is main-block scale only.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

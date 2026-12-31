#!/usr/bin/env python3
"""Wheel of Fortune (S of Leipsic off DE 9, Leipsic).
Evidence: NPS Text Sec.7 + Photos pp.1 (east front),3 (rear/side). 'five-bay, one-room-deep Georgian brick house with an east frontage. Laid in Flemish bond, the east facade is spanned by a box cornice..., a four-brick-wide belt course, and a water table... Protected by an extended portico, the center portal is surmounted by a transom... two-story rear wing, originally containing a kitchen and servants' quarters'. Photos show white-painted brick, dark shutters, gabled center portico, white chimneys, rear shed addition.
MATCH: Top candidate accepted: point-in-footprint, score 90.0, dist 0.0 m, 235.9 m2. Polygon is merged main+rear wing+shed/rear addition (larger than documented blocks); decomposed as main block on +v (east front), two-story rear wing at south (+u) end extending west (-v), shed and rear strip filling the outline. Internal divisions inferred - flagged.
Frame u at -51.6 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="73000498"; NAME="Wheel of Fortune"; GERS="4f461967-d308-4662-bf8d-e0b1fd38af01"
ANG=-51.6; EAVE=6.0; TOTAL=9.8
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.36, 0.35, 0.34, 1]; ACCENT=[0.1, 0.14, 0.11, 1]; TEXTURE="brick"
ANCHOR=(-75.51235293333333, 39.21493593333333)
FOOTPRINTS=[
 {'gersId': '4f461967-d308-4662-bf8d-e0b1fd38af01', 'version': 4, 'outline': [[-75.5125029, 39.2149744], [-75.5123576, 39.2148313], [-75.5122648, 39.2148879], [-75.512311, 39.2149334], [-75.5122911, 39.2149455], [-75.5123902, 39.2150431], [-75.5125029, 39.2149744]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000bba6f6d8cce052c016bdf847849b4340daf68777cae052c01ed48f977f9b434016b94cf2c8e052c02f675b72819b4340639813b4c9e052c0b7e809f0829b43400a229c60c9e052c010768a55839b43409ef24300cbe052c080dd4488869b4340bba6f6d8cce052c016bdf847849b4340",-75.51235293333333,39.21493593333333)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-11.4,2.5,-2.3,4.8,0,6.0)  # five-bay one-room-deep main block, east front at v=4.8
    s.roof_gable(-11.4,2.5,-2.3,4.8,6.0,8.8,axis="u",over=0.35)
    s.walls(2.5,8.9,-2.3,2.7,0,5.4,mat='trim')  # two-story rear wing at south end
    s.roof_gable(2.5,8.9,-2.3,2.7,5.4,7.6,axis="u",over=0.3)
    s.walls(2.5,8.9,-7.5,-2.3,0,2.4,mat='trim')  # rear shed addition (Photo p.3), stage5 lowered/subordinate
    s.roof_shed_v(2.5,8.9,-7.5,-2.3,2.4,3.1,over=0.25)
    s.walls(-11.4,2.5,-7.5,-2.3,0,2.5,mat='trim')  # rear strip within merged footprint, stage5 lowered so it no longer rivals main block
    s.roof_shed_v(-11.4,2.5,-7.5,-2.3,2.3,3.0,over=0.25)
    s.roof_gable(-7.6,-3.4,4.8,7.0,3.35,4.75,axis="v",over=0.15)  # stage5: extended centre portico, centred on portal u=-5.5, deeper/taller pediment

def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((2.5,4.8),(-11.4,4.8),[0.129,0.324,0.741,0.935],1.05,0.95,2.85)  # east front ground, shuttered
    W((2.5,4.8),(-11.4,4.8),[0.576],1.2,0.15,3.0,"door")  # center portal under portico
    W((2.5,4.8),(-11.4,4.8),[0.576],1.1,3.05,3.5)  # transom
    W((2.5,4.8),(-11.4,4.8),[0.129,0.324,0.576,0.741,0.935],1.0,3.9,5.6)  # east upper five bays
    W((-11.4,4.8),(-11.4,-2.3),[0.5],1.0,0.95,2.8)  # north gable end
    W((-11.4,4.8),(-11.4,-2.3),[0.5],1.0,3.9,5.6)
    W((-11.4,4.8),(-11.4,-2.3),[0.5],0.75,6.6,7.6)
    W((-11.4,-7.5),(2.5,-7.5),[0.2,0.45,0.8],1.15,0.9,2.6)  # rear addition windows (Photo p.3)
    W((-11.4,-7.5),(2.5,-7.5),[0.65],1.1,0.15,2.7,"door")
    W((8.9,-2.3),(8.9,2.7),[0.5],1.0,0.95,2.7)  # rear wing end
    W((8.9,-2.3),(8.9,2.7),[0.5],1.0,3.7,5.1)
    W((2.5,-7.5),(8.9,-7.5),[0.35,0.75],1.1,0.8,2.4)  # shed windows

def refine(s):
    s.band(-11.4,2.5,-2.3,4.8,3.32,3.54,mat='trim',off=0.08)  # four-brick belt course
    s.band(-11.4,2.5,-2.3,4.8,0.45,0.68,mat='trim',off=0.08)  # water table
    s.band(-11.4,2.5,-2.3,4.8,5.75,6.0,mat='trim',off=0.1)  # box cornice
    s.chimney(-9.9,1.25,6.0,9.8,w=1.0,mat='trim'); s.chimney(0.9,1.25,6.0,9.8,w=1.0,mat='trim')  # white chimneys
    s.box(-7.6,-3.4,6.78,7.02,3.12,3.38,mat='trim')  # portico entablature under pediment (stage5)
    for cu in (-7.3,-5.5,-3.7): s.column(cu,6.85,0.25,3.35,0.09)  # portico columns (photo: slender, across front)
    for u in (0.71,-2.0,-7.8,-10.5):  # dark ground-floor shutters, east front (photo; upper floor unshuttered)
        s.box(u-0.8,u-0.55,4.78,4.96,0.95,2.85,mat='accent'); s.box(u+0.55,u+0.8,4.78,4.96,0.95,2.85,mat='accent')
    s.steps(((2.5,4.8),(-11.4,4.8)),0.576,w=2.0,top=0.35,n=2)


def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 6.0 m, ridge 8.8 m, chimneys 9.8 m (2 stories, Photo p.1); rear wing eave 5.4/ridge 7.6. Overture height 3.76 m not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

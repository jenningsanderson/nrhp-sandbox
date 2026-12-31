#!/usr/bin/env python3
"""Ruth Mansion House (Main St., Leipsic).
Evidence: NPS Text Sec.7 + Photos pp.1 (oval-light door),3 (east front),5 (rear). 'five-bay, two-story-plus-attic Georgian house with an east frontage... Flemish bond... belt course partially obscured by a first-floor porch, covering the three center bays, and a centrally-located second-floor bay window... To the north, a lower two-bay frame wing... with its two-story porch. To the west a brick wing... Several frame additions extend the house to the west'. Photo p.3 screened porch, bay window, end chimneys, north frame wing with two-story porch.
MATCH: Top candidate accepted: Overture name 'Ruth Mansion', score 51.4, dist 8.6 m, 330.0 m2 complex polygon. Decomposed footprint-faithfully: brick main block (east front u=9.7), screened porch strip to u=12.6, north frame wing along +v/west, rear brick wing SW, south frame addition. Merged additions make exact internal divisions inferred - flagged.
Frame u at 5.0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="73000496"; NAME="Ruth Mansion House"; GERS="ea6c33e0-becf-492e-9f44-00aea9f84e24"
ANG=5.0; EAVE=6.2; TOTAL=10.4
WALL=[0.5, 0.29, 0.23, 1]; ROOF=[0.28, 0.27, 0.28, 1]; ACCENT=[0.12, 0.13, 0.13, 1]; TEXTURE="brick"
ANCHOR=(-75.51409346875, 39.24059323125)
FOOTPRINTS=[
 {'gersId': 'ea6c33e0-becf-492e-9f44-00aea9f84e24', 'version': 2, 'outline': [[-75.5140056, 39.2407038], [-75.5142094, 39.24069], [-75.5142048, 39.2406492], [-75.5141359, 39.2406539], [-75.5141287, 39.24059], [-75.5142193, 39.2405839], [-75.5142141, 39.2405377], [-75.5141661, 39.2405409], [-75.5141626, 39.24051], [-75.514099, 39.2405143], [-75.5141011, 39.2405327], [-75.5139745, 39.2405413], [-75.5139786, 39.2405775], [-75.5139449, 39.2405798], [-75.5139523, 39.2406449], [-75.5139986, 39.2406418], [-75.5140056, 39.2407038]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000110000007f7dbe77e5e052c0ef82d261cf9e4340ee128bcee8e052c0b43c0feece9e43408fdc3fbbe8e052c07fe7cd97cd9e4340c50c439ae7e052c0d2133bbfcd9e4340d71b107ce7e052c050df32a7cb9e4340351e11f8e8e052c0d9380774cb9e434018a941e2e8e052c03f7a79f0c99e43408f0dee18e8e052c0da6c510bca9e4340e3f43f0ae8e052c0342e1c08c99e434001fa7dffe6e052c0345c2e2cc99e43409cd54c08e7e052c02e0f88c6c99e4340971e4df5e4e052c02d6bac0eca9e434002767f06e5e052c0a453573ecb9e43408b5c2679e4e052c0038aa251cb9e43400e0d3098e4e052c07fb9bb73cd9e4340254c625ae5e052c07986ba59cd9e43407f7dbe77e5e052c0ef82d261cf9e4340",-75.51409346875,39.24059323125)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-3.1,9.7,-6.6,7.0,0,6.2)  # five-bay brick main block, east front at u=9.7
    s.roof_gable(-3.1,9.7,-6.6,7.0,6.2,9.6,axis="v",over=0.35)  # ridge N-S parallel to east front
    s.walls(9.7,12.6,-2.6,4.6,0,3.1,mat='trim')  # screened first-floor porch, three center bays
    s.roof_shed_u(9.7,12.6,-2.6,4.6,3.55,3.1,over=0.2)
    s.walls(0.0,8.6,7.0,11.5,0,5.0,mat='trim')  # lower TWO-BAY north frame wing (Sec.7), east end at two-story porch
    s.roof_gable(0.0,8.6,7.0,11.5,5.0,7.0,axis="u",over=0.3)
    s.walls(-9.0,0.0,7.0,11.5,0,3.2,mat='trim')  # remaining merged-footprint area: low 1-story frame addition west (rear photo), not part of two-bay wing
    s.roof_gable(-9.0,0.0,7.0,11.5,3.2,4.6,axis="u",over=0.25)
    s.walls(-10.9,-1.2,-5.2,-0.1,0,5.5)  # rear brick wing, cross axis to west
    s.roof_gable(-10.9,-1.2,-5.2,-0.1,5.5,7.8,axis="u",over=0.3)
    s.walls(-6.7,-1.2,-8.7,-5.2,0,3.0,mat='trim')  # south frame addition
    s.roof_shed_v(-6.7,-1.2,-8.7,-5.2,3.0,3.7,over=0.2)

def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((9.7,-6.6),(9.7,7.0),[0.125,0.875],1.05,0.95,2.85)  # east front ground outer bays (center bays behind porch)
    W((9.7,-6.6),(9.7,7.0),[0.5],1.2,0.15,3.0,"door")  # center door behind screened porch
    W((9.7,-6.6),(9.7,7.0),[0.125,0.324,0.699,0.875],1.05,3.9,5.7)  # east upper, center bay is bay window
    W((-3.1,-6.6),(9.7,-6.6),[0.3],1.0,0.95,2.8)  # south gable: single window west of chimney (Sec.7)
    W((-3.1,-6.6),(9.7,-6.6),[0.3],1.0,3.9,5.7)
    W((-3.1,-6.6),(9.7,-6.6),[0.35,0.65],0.8,6.7,7.8)  # two symmetrically-placed attic windows
    W((12.6,-2.6),(12.6,4.6),[0.2,0.5,0.8],1.7,0.45,2.9)  # screened porch openings
    W((8.6,11.5),(0.0,11.5),[0.25,0.75],1.0,0.9,2.6)  # two-bay north wing, north face
    W((8.6,11.5),(0.0,11.5),[0.25,0.75],1.0,3.4,4.8)
    W((0.0,11.5),(-9.0,11.5),[0.3,0.7],0.95,0.9,2.5)  # low west addition, ground only
    W((8.6,7.0),(8.6,11.5),[0.5],1.05,0.15,2.7,"door")  # north wing east door under two-story porch
    W((-10.9,-5.2),(-1.2,-5.2),[0.25,0.55,0.85],1.0,0.95,2.7)  # rear brick wing south
    W((-10.9,-5.2),(-1.2,-5.2),[0.25,0.55,0.85],1.0,3.7,5.2)
    W((-10.9,-0.1),(-10.9,-5.2),[0.5],0.9,3.7,5.2)

def refine(s):
    s.box(9.7,10.75,-0.95,1.35,3.45,5.95,mat='trim')  # central second-floor bay window
    s.win(((10.75,-0.95),(10.75,1.35)),0.5,1.15,3.9,5.65)
    s.win(((9.7,1.35),(10.75,1.35)),0.5,0.6,3.9,5.65); s.win(((10.75,-0.95),(9.7,-0.95)),0.5,0.6,3.9,5.65)
    s.band(-3.1,9.7,-6.6,7.0,3.42,3.62,mat='trim',off=0.08)  # belt course
    s.band(-3.1,9.7,-6.6,7.0,5.92,6.2,mat='trim',off=0.1)  # box cornice
    s.chimney(3.3,-6.15,6.0,10.4,w=1.1); s.chimney(3.3,6.55,6.0,10.4,w=1.1)  # main end chimneys
    s.chimney(-6.0,-2.65,5.5,8.7,w=0.95); s.chimney(0.8,9.25,5.0,8.0,w=0.85,mat='trim')
    s.roof_shed_u(8.6,10.05,7.0,11.5,5.25,4.9,over=0.15)  # north wing two-story porch roof
    s.box(8.6,10.05,7.0,11.5,2.62,2.78,mat='trim')  # porch upper deck
    for v in (7.35,9.25,11.15): s.column(9.85,v,0.25,4.9,0.08)
    for v in (-2.5,-0.25,2.0,4.5): s.column(12.68,v,0.1,3.1,0.07)  # screened-porch posts, east photo
    s.box(12.6,12.72,-2.6,4.6,2.95,3.12,mat='trim')  # porch screen head rail


def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 6.2 m, ridge 9.6 m, chimneys 10.4 m (2 stories+attic, Photo p.3); north wing eave 5.0/ridge 7.0, rear wing 5.5/7.8. Overture height 4.11 m not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

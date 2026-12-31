#!/usr/bin/env python3
"""McClary House (Main and McClary Sts., Leipsic).
Evidence: Text K-1598: NE corner Main/McClary, parcel fronting Main 39 ft wide 136 ft deep; "timber framed, two-story, single-pile dwelling" weatherboard, brick foundation, hall-parlor, interior gable-end chimney either end, common-rafter roof wood shingles under tin, asbestos siding, wings on rear elevation, central door flanked by windows, cornice partial return. Photo p.1: 3-bay facade with dark shutters behind full screened porch, tin roof, both end chimneys, side door on gable end, rear wings beyond.
MATCH: REASSIGNED: top candidate unnamed 102.8 m2 at dist 0.3 m, 31 m east in rear of parcel - rejected as rear-lot building, not the Main-St-fronting house. Chosen 2nd candidate exact name "McClary House", score 33.7, dist 31.3 m, area 95.2 m2, rectangle 13.6x7.0 m at Main St edge = facade width + single-pile depth + rear wings, matching 39-ft frontage parcel.
Frame u at 96 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001353"; NAME="McClary House"; GERS="c078ee95-6151-4161-84f7-815bdb906e54"
ANG=96; EAVE=5.6; TOTAL=9.0
WALL=[0.9, 0.88, 0.84, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.13, 0.13, 0.14, 1]; TEXTURE="shingle-wall"
ANCHOR=(-75.51377146, 39.23991724)
FOOTPRINTS=[
 {'gersId': 'c078ee95-6151-4161-84f7-815bdb906e54', 'version': 2, 'outline': [[-75.5138375, 39.2399376], [-75.5138296, 39.2398749], [-75.5136724, 39.2398867], [-75.5136803, 39.2399494], [-75.5138375, 39.2399376]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000567daeb6e2e052c0558a7846b69e4340dfed8b95e2e052c0cd508138b49e4340e7b63302e0e052c0689f7d9bb49e43405e465623e0e052c0f0d874a9b69e4340567daeb6e2e052c0558a7846b69e4340",-75.51377146,39.23991724)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-4.35,2.85,-8.35,3.65,0,0.4,mat='roof')  # brick foundation plinth (dark, tight to walls)
    s.walls(-4.2,2.7,-3.0,3.5,0,5.6)  # main single-pile block, facade west v=3.5, porch to v=5.5
    s.roof_gable(-4.2,2.7,-3.0,3.5,5.6,8.4,axis="u",over=0.3)
    s.walls(-3.6,1.6,-8.2,-3.0,0,2.7)  # low rear wings east (photo: well below main eave)
    s.roof_gable(-3.6,1.6,-8.2,-3.0,2.7,4.0,axis="u",over=0.3)

def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((-4.2,3.5),(2.7,3.5),[0.2,0.8],0.95,0.9,2.7); W((-4.2,3.5),(2.7,3.5),[0.2,0.5,0.8],0.9,3.8,5.3)
    W((-4.2,3.5),(2.7,3.5),[0.5],1.1,0.4,2.7,"door")
    W((-4.2,3.5),(-4.2,-3.0),[0.3],1.0,0.4,2.5,"door"); W((-4.2,3.5),(-4.2,-3.0),[0.55],0.7,4.2,5.3)  # gable-end side door + small window, Photo p.1
    W((2.7,-3.0),(2.7,3.5),[0.4,0.75],0.85,0.9,2.5); W((2.7,-3.0),(2.7,3.5),[0.55],0.8,3.8,5.3)
    W((-3.6,-8.2),(1.6,-8.2),[0.3,0.7],1.2,1.0,2.3); W((-3.6,-3.0),(-3.6,-8.2),[0.5],0.85,0.9,2.4)

def refine(s):
    s.band(-4.2,2.7,-3.0,3.5,5.35,5.6,mat='trim',off=0.07)  # cornice partial return
    s.chimney(-3.9,0.25,7.2,9.0,w=0.85,mat='wall'); s.chimney(2.4,0.25,7.2,9.0,w=0.85,mat='wall')  # interior gable-end chimneys
    # full screened porch west of facade (Photo p.1)
    s.box(-4.2,2.7,3.5,5.5,0,0.35,mat='trim'); s.roof_shed_v(-4.2,2.7,3.5,5.5,3.3,2.9,over=0.12)
    for u in (-4.0,-2.3,-0.6,1.1,2.5): s.column(u,5.35,0.35,2.9,0.08)
    # stage-5: full-height screen panels between porch posts (photo p.1), front + both returns; screen door panel 2nd from left
    for u in (-3.15,-1.45,0.25,1.8): s.win(((-4.2,5.45),(2.7,5.45)),(u+4.2)/6.9,1.5,0.4,2.85)
    s.win(((-4.2,5.45),(-4.2,3.5)),0.5,1.7,0.4,2.85); s.win(((2.7,3.5),(2.7,5.45)),0.5,1.7,0.4,2.85)
    for u in (-2.82,-0.75,1.32):
        for du in (-0.72,0.72): s.box(u+du-0.2,u+du+0.2,3.5,3.62,3.8,5.3,mat='accent')  # dark shutters upper facade

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6/ridge 8.4 m, chimneys 9.0 m from Photo p.1; Overture height 3.99 m is not total, unused.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

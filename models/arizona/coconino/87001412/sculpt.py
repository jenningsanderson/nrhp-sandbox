#!/usr/bin/env python3
"""Grand Canyon Park Operations Building (87001412), Off West Rim Dr., Grand Canyon National Park.
Evidence (text+photos): Section 7 + photo viewed: Park Operations Building 1929, 2-story stone+wood-frame rustic, coursed rubble masonry to sill + battered corner piers with peeled-log corner posts, horizontal siding 1st / vertical 2nd, 1938 north addition, central gable E-W intersecting south wing gable N-S (cross-gable, not collapsed), wood shingles, exaggerated eaves axe-cut brackets/outlookers, central entrance stone piers + paired casements, stone steps, central chimney.
MATCH: Rejected nearest 82.4 m2 at 7.6 m (small outbuilding, cannot be 2-story HQ with wings); chose 'Ranger Office' 405.9 m2 at 24.2 m, L footprint 25.6x19.0 m, name+size convergence, assumptive <=25 m. GERS 257e62b5-b9f9-4a02-9f78-6363306d1245 v2 score 15.8 dist 24.2m area 405.9m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 111.01deg (footprint longest edge),
u -12.7..12.9m, v -10.6..8.4m; openings on modelled walls, not bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="87001412"; NAME="Grand Canyon Park Operations Building"; GERS="257e62b5-b9f9-4a02-9f78-6363306d1245"
ANG=111.01; EAVE=6.4; TOTAL=9.2
WALL=[0.48, 0.38, 0.28, 1]; ROOF=[0.35, 0.28, 0.2, 1]; ACCENT=[0.38, 0.34, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-112.13804502,36.05516643)
FOOTPRINTS=[
 {'gersId': '257e62b5-b9f9-4a02-9f78-6363306d1245', 'version': 2, 'outline': [[-112.1378848, 36.055093], [-112.1379866, 36.0553088], [-112.1381839, 36.055248], [-112.138132, 36.0551381], [-112.1380664, 36.0551583], [-112.1380164, 36.0550524], [-112.1378848, 36.055093]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000064a7c41ad3085cc0889e94490d0742405292bfc5d4085cc02b97d75b140742405cd54801d8085cc0af95d05d12074240fda19927d7085cc0bd21e8c30e0742404b2b7414d6085cc02e4d5b6d0f074240f213bd42d5085cc07dc800f50b07424064a7c41ad3085cc0889e94490d074240",-112.13804502,36.05516643)
T,_th=uv_transform(ANG)

def stage1():
    s=UVSculptor(PTS,T,_th)
    s.walls(-0.1,12.9,-10.6,8.4,0,3.2)          # central: horizontal siding 1st
    s.walls(-0.1,12.9,-10.6,8.4,3.2,6.4,mat='trim')  # vertical siding 2nd (material change)
    s.roof_gable(-0.1,12.9,-10.6,8.4,6.4,9.2,axis='v',over=0.9)   # cross-gable leg 1
    s.walls(-12.7,-0.1,-10.6,2.1,0,2.9)         # wing horizontal siding
    s.walls(-12.7,-0.1,-10.6,2.1,2.9,5.4,mat='trim')  # wing vertical siding
    s.roof_gable(-12.7,-0.1,-10.6,2.1,5.4,8.0,axis='u',over=0.9)  # cross-gable leg 2
    return s
def stage2(s):
    F=((-0.1,8.4),(12.9,8.4))
    s.win(F,0.5,1.5,0.2,2.7,'door')             # central entrance
    for t in (0.25,0.35,0.65,0.75): s.win(F,t,0.85,1.1,2.6)  # paired casements flanking entry
    s.win(F,0.5,1.4,3.9,5.7); s.win(F,0.22,1.0,3.9,5.6); s.win(F,0.78,1.0,3.9,5.6)
    E=((12.9,8.4),(12.9,-10.6))
    for t in (0.25,0.55,0.85): s.win(E,t,1.1,1.1,2.6); s.win(E,t,1.0,3.9,5.6)
    W=((-12.7,2.1),(-12.7,-10.6))
    for t in (0.3,0.7): s.win(W,t,1.1,1.1,2.6)
    WF=((-12.7,2.1),(-0.1,2.1)); s.win(WF,0.4,1.1,1.1,2.6); s.win(WF,0.75,1.0,3.6,5.0)
    Bk=((12.9,-10.6),(-12.7,-10.6))
    for t in (0.2,0.45,0.7,0.9): s.win(Bk,t,1.1,1.1,2.6)
def stage3(s):
    s.band(-0.1,12.9,-10.6,8.4,0,1.15,mat='accent',off=0.10)  # rubble masonry to sill
    s.band(-12.7,-0.1,-10.6,2.1,0,1.15,mat='accent',off=0.10)
    # Stage-5 fix: MASSIVE battered (stepped, tapering) stone piers are the
    # signature front; triple peeled-log posts rise from each corner pier.
    for u,v in ((-0.1,8.4),(12.9,8.4),(-12.7,2.1),(-12.7,-10.6),(12.9,-10.6)):
        for i,(half,h0,h1) in enumerate(((1.05,0,1.2),(0.88,1.2,2.3),(0.72,2.3,3.4))):
            s.box(u-half,u+half,v-half,v+half,h0,h1,mat='accent')
        for du,dv in ((-0.32,0),(0.32,0),(0,0.32)):
            s.column(u+du,v+dv,3.4,6.2,0.15,mat='wall')  # triple peeled logs
    for u in (4.3,8.5):  # massive battered entrance piers framing Ranger Office front
        for half,h0,h1 in ((0.85,0,1.2),(0.72,1.2,2.3),(0.60,2.3,3.35)):
            s.box(u-half,u+half,8.4,8.4+2*half,h0,h1,mat='accent')
        s.column(u,9.55,3.35,5.6,0.16,mat='wall')
    s.box(4.3,8.5,9.35,9.75,5.35,5.65,mat='wall')  # log beam across entrance piers
    s.box(4.9,7.9,8.45,8.75,3.55,4.05,mat='trim')  # Ranger Office sign band (no lettering)
    s.steps(((-0.1,9.9),(12.9,9.9)),0.5,w=3.0,top=0.55,n=3)   # stone steps to front
    s.chimney(2.0,-4.0,7.4,9.8,1.0,mat='accent')               # central chimney
    s.brackets(((-0.1,8.4),(12.9,8.4)),6.3,n=10)              # axe-cut brackets

def build():
    s=stage1(); stage2(s); stage3(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Central eave 6.4/total 9.2 m two-story + photo; Overture 6.04 m near eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

#!/usr/bin/env python3
"""New Haven Junction Depot (78000226), New Haven, Addison County, VT.
Evidence: New Haven Junction Depot: 25x44ft rectangular brick railroad station, five bays, 1-2 stories, slate gable roof with broad overhang on chamfered triangular brackets (Sec.7).
Evidence: Panelled doors/windows, two interior end chimneys with corbelled cap on ridge, semaphore tower on west track side.
Evidence: One of two brick stations between Middlebury and Burlington.
Match: assumptive-confident (nearest 8.3m, 16.6x8.4m vs documented 44x25ft; score 31.7 just below threshold). Chosen a5d00fb3-82c6-4cf1-8a59-f495f7e71d85 score 31.7 dist 8.3m.
Footprint problem: none; footprint includes platform canopy zone
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 88.9 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="78000226"; NAME='New Haven Junction Depot'; GERS="a5d00fb3-82c6-4cf1-8a59-f495f7e71d85"
ANG=88.9; EAVE=5.4; TOTAL=8.4
WALL=[0.55, 0.3, 0.22]; ROOF=[0.36, 0.38, 0.4]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="brick"
ANCHOR=(-73.18308415, 44.123467399999996)
FOOTPRINTS=[
 {'gersId': 'a5d00fb3-82c6-4cf1-8a59-f495f7e71d85', 'version': 1, 'outline': [[-73.1830304, 44.1235419], [-73.1831344, 44.1235429], [-73.1831384, 44.1233929], [-73.1830334, 44.1233919], [-73.1830304, 44.1235419]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000208b23c5b64b52c0c5179238d00f464072b15879b84b52c09593f540d00f464013a91f8ab84b52c08007ab56cb0f4640d8c4b8d1b64b52c0b08b474ecb0f4640208b23c5b64b52c0c5179238d00f4640",-73.18308415,44.123467399999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-8.3,8.3,-4.2,4.2,0,5.4)
    s.roof_gable(-8.3,8.3,-4.2,4.2,5.4,8.4,axis='u')
    # stage-2 identity/openings
    W(((-8.3,-4.2),(8.3,-4.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.2,3.6,'rect')
    W(((8.3,4.2),(-8.3,4.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.2,3.6,'rect')
    W(((-8.3,4.2),(-8.3,-4.2)),[0.25, 0.75],1.05,1.2,3.6,'rect')
    W(((8.3,-4.2),(8.3,4.2)),[0.25, 0.75],1.05,1.2,3.6,'rect')
    W(((-8.3,-4.2),(8.3,-4.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.0,5.2,'rect')
    W(((8.3,4.2),(-8.3,4.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.0,5.2,'rect')
    W(((-8.3,4.2),(-8.3,-4.2)),[0.25, 0.75],1.05,4.0,5.2,'rect')
    W(((8.3,-4.2),(8.3,4.2)),[0.25, 0.75],1.05,4.0,5.2,'rect')
    s.win(((-8.3,-4.2),(8.3,-4.2)),0.5,1.35,0.2,2.9,'door')
    s.roof_shed_v(-8.6,8.6,-6.3,-4.0,3.65,4.35)  # stage-5: broad sloped platform canopy
    s.roof_shed_v(-8.6,8.6,4.0,6.0,4.35,3.8)
    s.brackets(((-8.3,-4.35),(8.3,-4.35)),3.9,n=12); s.brackets(((8.3,4.35),(-8.3,4.35)),3.9,n=12)
    # stage-5: semaphore as lattice mast + blade + lamp, not a plain box
    for du in (-0.22,0.22):
        for dv in (-0.22,0.22): s.box(8.1+du-0.06,8.1+du+0.06,dv-0.06,dv+0.06,0,7.6,mat='accent')
    for z in (1.2,2.8,4.4,6.0): s.box(7.8,8.4,-0.3,0.3,z,z+0.12,mat='accent')
    s.box(8.1,9.7,-0.09,0.09,6.9,7.35,mat='trim'); s.cyl(8.1,0,0.2,6.25,6.65,mat='trim',seg=10)
    # stage-3 materials/refinement
    for u in (-7.6,7.6): s.chimney(u,0,7.6,9.4,w=0.8,mat='accent')
    s.band(-8.3,8.3,-4.2,4.2,0,0.55,mat='accent',off=0.07)
    def POLY(seg,t,w,pts,mat='accent'): s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,pts,mat,0.10)

    # stage-5 fix: brick arched openings + panelled doors on the five-bay fronts
    for seg in [((-8.3,-4.2),(8.3,-4.2)),((8.3,4.2),(-8.3,4.2))]:
        for t in (0.1,0.3,0.7,0.9): s.win(seg,t,1.15,1.15,3.65,'arch')
        for t in (0.1,0.3,0.5,0.7,0.9):
            POLY(seg,t,1.35,[(-.5,3.7),(.5,3.7),(.5,3.92),(-.5,3.92)],'trim')
    for t in (0.3,0.7):
        s.win(((-8.3,-4.2),(8.3,-4.2)),t,1.25,0.15,3.1,'door')
        POLY(((-8.3,-4.2),(8.3,-4.2)),t,0.9,[(-.5,1.7),(.5,1.7),(.5,2.75),(-.5,2.75)],'trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.4m/ridge 8.4m; Overture height 7.8m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

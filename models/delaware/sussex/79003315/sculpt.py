#!/usr/bin/env python3
"""Harmon, Isaac, Farmhouse (CR 312A, Millsboro).
Evidence: Text Sec.7 (Isaac Harmon Farmhouse, S-751): 1840s 'four-bay, single-pile residence... exterior walls are covered with clapboard and all the windows on the main facade possess shutters, panelled on the first floor and louvered on the second. The original windows are 6/6 double-hung sashes. The roof, covered with corrugated metal, is pierced by interior end brick chimneys. The roof features a box cornice that is decorated with medallions and supported by brackets. The facade porch spans three bays and is supported by turned columns.' East side of CR 312A. Photos PDF not digitized; photo embedded in Text PDF p.5 (view to northeast) viewed: white two-story four-bay facade, dark shutters, three-bay porch, end chimneys, small shed east (not modelled).
MATCH: Top candidate chosen: score 38.3, dist 1.7 m, area 98.4 m2, residential/house, Overture height 5.24 m consistent with two-story eave; next candidates are small sheds (score <=8.2). Footprint in frame u ESE -8deg: main single-pile block u-8.4..6.3 x v-5.1..0.0 plus rear ell u-1.2..3.3 x v0..5.3.
Frame u at -8 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79003315"; NAME="Harmon, Isaac, Farmhouse"; GERS="1fddbdf4-821e-4dbf-a77f-b3358fcbede6"
ANG=-8; EAVE=5.7; TOTAL=9.2
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.62, 0.64, 0.66, 1]; ACCENT=[0.16, 0.2, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-75.1982705375, 38.598878925)
FOOTPRINTS=[
 {'gersId': '1fddbdf4-821e-4dbf-a77f-b3358fcbede6', 'version': 2, 'outline': [[-75.1983741, 38.5988435], [-75.1982078, 38.5988246], [-75.1981994, 38.5988697], [-75.1982334, 38.5988735], [-75.1982243, 38.5989221], [-75.1982755, 38.598928], [-75.1982843, 38.5988804], [-75.1983655, 38.5988896], [-75.1983741, 38.5988435]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000e6f74729b2cc52c00af65fe7a64c4340fab3c46fafcc52c02885d448a64c43408e45894cafcc52c05d0828c3a74c4340657e24dbafcc52c0757808e3a74c43407171f9b4afcc52c0032db87aa94c43404606b98bb0cc52c0505436aca94c4340dbf3a1b0b0cc52c0921bea1ca84c4340e6c93505b2cc52c00ff5166aa84c4340e6f74729b2cc52c00af65fe7a64c4340",-75.1982705375,38.598878925)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-8.6,6.5,-5.3,0.2,0,0.35,mat='trim'); s.box(-1.4,3.5,-0.2,5.5,0,0.35,mat='trim')
    s.walls(-8.4,6.3,-5.1,0.0,0,5.7)  # four-bay single-pile main block
    s.roof_gable(-8.4,6.3,-5.1,0.0,5.7,8.3,axis="u",over=0.4)  # corrugated metal roof
    s.walls(-1.2,3.3,0.0,5.3,0,5.0)  # rear ell (footprint; inferred)
    s.roof_gable(-1.2,3.3,0.0,5.3,5.0,7.2,axis="v",over=0.35)
    s.roof_shed_v(-7.6,2.6,-7.3,-5.0,2.75,3.45,over=0.2)  # three-bay facade porch roof
def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    for cu in (-6.2,-2.7,0.8,4.4):  # four bays, shuttered 6/6 both floors
        for h0,h1 in ((0.9,2.7),(3.6,5.3)):
            s.win(((cu-0.55,-5.1),(cu+0.55,-5.1)),0.5,0.95,h0,h1)
            s.box(cu-1.0,cu-0.62,-5.22,-5.08,h0,h1,mat='accent'); s.box(cu+0.62,cu+1.0,-5.22,-5.08,h0,h1,mat='accent')
    W((-8.4,0.0),(-8.4,-5.1),[0.5],0.95,3.6,5.3); W((6.3,-5.1),(6.3,0.0),[0.5],0.95,3.6,5.3)
    W((6.3,-5.1),(6.3,0.0),[0.5],0.95,0.9,2.7)
    for cu in (0.2,2.0): s.win(((cu+0.5,5.3),(cu-0.5,5.3)),0.5,0.9,1.0,2.7)
    W((3.3,0.0),(3.3,5.3),[0.5],0.9,3.4,5.0); W((-1.2,5.3),(-1.2,0.0),[0.5],0.9,1.0,2.7)
def refine(s):
    s.band(-8.4,6.3,-5.1,0.0,5.42,5.72,mat='trim',off=0.12)  # box cornice (medallions not modelled)
    s.brackets(((-8.4,-5.1),(6.3,-5.1)),5.42,n=14)  # cornice brackets
    for cu in (-7.4,-4.2,-1.0,2.4): s.column(cu,-7.05,0.35,2.8,0.09)  # turned porch columns
    s.box(-7.6,2.6,-7.3,-5.0,0,0.35,mat='trim')  # porch deck
    s.chimney(-7.5,-2.55,6.0,9.2,w=0.85,mat='accent'); s.chimney(5.4,-2.55,6.0,9.2,w=0.85,mat='accent')  # interior-end brick chimneys (dark accent)
    s.steps(((-8.4,-5.1),(6.3,-5.1)),0.42,w=1.8,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.7/ridge 8.3 m, chimneys 9.2 m from photo proportions + Overture height 5.24 m near eave.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

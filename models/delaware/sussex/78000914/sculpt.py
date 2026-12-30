#!/usr/bin/env python3
"""Melson House (N of Atlanta on SR 30, Atlanta).
Evidence: NPS Text Section 7 + Photos pp.1-10 viewed (SW/south gable pp.1,3, west front p.5, east rear p.7, frame wing p.9). 18th-c. farmhouse facing west to Rd.30: main two-story brick section three bays wide, frame porch over most of first-floor front, belt course + water table all sides, Flemish bond once whitewashed, exterior end chimneys both ends, 2-over-2 Victorian sash in original reveals, flat arches over first-floor windows; to the north two one-story wings on axis (brick, then frame with beaded clapboard), brick wing extended east early, dormers front and rear on both wings. Outbuildings east not included.
MATCH: top candidate 3d4559d9 (score 37.6, dist 2.4 m, 139 m2) chosen over 67045695 (35.9, 4.1 m, 164 m2) east of it, read as the excluded eastern outbuilding range; chosen footprint at frame angle 70 deg reads exactly as main block + narrower offset wings. Identity assumptive (no name/address evidence, ML footprint). Anchor unverified.
Frame u at 70 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78000914"; NAME="Melson House"; GERS="3d4559d9-c60f-4836-979b-00511ab4d27b"
ANG=70; EAVE=5.6; TOTAL=8.8
WALL=[0.76, 0.68, 0.6, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.22, 0.24, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-75.68173626666666, 38.72391001111111)
FOOTPRINTS=[
 {'gersId': '3d4559d9-c60f-4836-979b-00511ab4d27b', 'version': 4, 'outline': [[-75.6817543, 38.7238836], [-75.6817703, 38.7238493], [-75.6817029, 38.7238301], [-75.6816281, 38.7239899], [-75.681705, 38.7240119], [-75.6817478, 38.7239203], [-75.6817739, 38.7239277], [-75.6817898, 38.7238937], [-75.6817543, 38.7238836]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000129ac9dca1eb52c02d0ec237a85c43409578e51fa2eb52c0c25d0718a75c4340a8453305a1eb52c022aef776a65c4340376277cb9feb52c0319177b3ab5c43404221020ea1eb52c01935046cac5c4340ad4786c1a1eb52c08cb49e6ba95c43400cf1fe2ea2eb52c09115b2a9a95c4340c56faf71a2eb52c0e5a37b8ca85c4340129ac9dca1eb52c02d0ec237a85c4340",-75.68173626666666,38.72391001111111)
T,_th=uv_transform(ANG)

def massing(s):
    # frame u = house axis to NNE (wings), v = WNW front. Footprint: main u-7.3..0.7 v-5.7..3.8; wings u0.7..11.5 v-5.8..1.3
    s.box(-7.5,11.7,-6.0,4.0,0,0.3,mat='trim')
    s.walls(-7.3,0.7,-5.7,2.2,0,5.6)  # main two-story brick block (front wall v=2.2, porch to 3.8)
    s.roof_gable(-7.3,0.7,-5.7,2.2,5.6,8.0,axis="u",over=0.35)
    s.walls(0.7,6.0,-5.8,1.3,0,2.9)  # brick wing
    s.roof_gable(0.7,6.0,-5.8,1.3,2.9,4.6,axis="u",over=0.3)
    s.walls(6.0,11.5,-5.8,1.3,0,2.9,mat='trim')  # frame wing, beaded clapboard (pale trim mat)
    s.roof_gable(6.0,11.5,-5.8,1.3,2.9,4.6,axis="u",over=0.3)
    s.roof_shed_v(-7.0,0.4,2.2,3.9,3.5,2.75,over=0.12)  # Victorian front porch roof
    s.box(-7.0,0.4,2.2,3.9,0.25,0.45,mat='trim')  # porch deck
def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((-7.3,2.2),(0.7,2.2),[0.18,0.5,0.82],0.95,3.7,5.15)  # three-bay front, upper 2/2 sash
    W((-7.3,2.2),(0.7,2.2),[0.18,0.82],0.95,1.0,2.55); W((-7.3,2.2),(0.7,2.2),[0.5],1.05,0.45,2.55,"door")
    W((0.7,-5.7),(-7.3,-5.7),[0.18,0.5,0.82],0.95,3.7,5.15)  # rear upper
    W((0.7,-5.7),(-7.3,-5.7),[0.3,0.72],0.95,1.0,2.55); W((0.7,-5.7),(-7.3,-5.7),[0.52],1.0,0.3,2.4,"door")  # rear (p.7)
    # gable ends blank except small attic lights (pp.1,3 south end)
    W((-7.3,-5.7),(-7.3,2.2),[0.5],0.6,6.2,7.1); W((0.7,2.2),(0.7,-5.7),[0.5],0.6,6.2,7.1)
    W((0.7,1.3),(6.0,1.3),[0.28,0.72],0.85,0.95,2.35); W((6.0,1.3),(11.5,1.3),[0.25,0.75],0.85,0.95,2.35)
    W((6.0,1.3),(11.5,1.3),[0.5],0.95,0.3,2.35,"door")  # frame wing front door (p.9)
    W((6.0,-5.8),(0.7,-5.8),[0.3,0.7],0.85,0.95,2.35); W((11.5,-5.8),(6.0,-5.8),[0.3,0.7],0.85,0.95,2.35)
    W((11.5,1.3),(11.5,-5.8),[0.5],0.8,0.95,2.2)
    for u in (2.2,4.6,7.6,10.0):  # dormers front and rear, both wings
        s.dormer(u,1.05,"N",2.95,w=0.95,h=1.05,depth=1.5)
        s.dormer(u,-5.55,"S",2.95,w=0.95,h=1.05,depth=1.5)
def refine(s):
    # exterior end chimneys, both ends of main block, stepped shoulders
    for u in (-7.55,0.95):
        s.box(u-0.45,u+0.45,-2.35,-1.15,0,5.9,mat='wall'); s.box(u-0.38,u+0.38,-2.2,-1.3,5.9,8.8,mat='wall')
        s.box(u-0.5,u+0.5,-2.3,-1.2,8.55,8.8,mat='trim')
    s.band(-7.3,0.7,-5.7,2.2,2.95,3.18,mat='trim',off=0.09)  # belt course all sides
    s.band(-7.3,0.7,-5.7,2.2,0.55,0.8,mat='trim',off=0.1)  # water table
    s.band(-7.3,0.7,-5.7,2.2,5.35,5.6,mat='trim',off=0.07)  # eave cornice
    for u in (-6.8,-4.6,-2.4,-0.2): s.column(u,3.72,0.45,2.8,0.08)  # porch posts
    s.rail(((-6.8,3.72),(-0.2,3.72)),0.45,1.25,n=13)  # porch screen/rail line
    for u in (-5.86,-3.3,-0.74): s.box(u-0.62,u+0.62,2.2,2.34,2.55,2.72,mat='trim')  # flat arches, front

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 5.6/ridge 8.0 m, end chimneys 8.8 m from Photos pp.1,3,5 proportions (two-story brick block); wings eave 2.9/ridge 4.6 m. Overture height 3.10 m is a wing-scale value, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

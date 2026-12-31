#!/usr/bin/env python3
"""Kenton Post Office (Main St., Kenton).
Evidence: Text K-1644: built 1881 frame store/dwelling, 'narrow 3-bay, center-hall, 2-story', Italianate, roof brackets, 2-over-2 windows, corner boards, projecting bay window on facade original, full-facade pent eave replacing 1-bay porch, 2-story plainer rear wing, brick foundations, very slight roof pitch, standing-seam tin roofs. Photo view from northeast: 3-bay facade with bay window, pent eave, bracketed cornice, lower rear wing extending back.
MATCH: TOP candidate chosen: exact name 'Kenton Post Office', score 60.1, dist 29.9 m, area 60.7 m2. Identity high (name+west side of Main St south of Commerce).
Footprint problem: named footprint is only 8.9x6.8 m and appears to compress main block+rear wing (photo depth is longer); split inferred, wing depth compressed. Anchor = primary footprint ring vertex-mean, unverified, never the NRHP point.
Frame u at 38 deg from east, v 90 deg CCW. No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="83001376"; NAME='Kenton Post Office'; GERS="3c085201-1cdc-4f1e-80ba-cb6f5f3df60e"
ANG=38; EAVE=6.2; TOTAL=7.4
WALL=[0.82, 0.78, 0.68, 1]; ROOF=[0.45, 0.47, 0.5, 1]; ACCENT=[0.18, 0.22, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-75.66490329999999, 39.22710284)
FOOTPRINTS=[
 {'gersId': '3c085201-1cdc-4f1e-80ba-cb6f5f3df60e', 'version': 1, 'outline': [[-75.6648905, 39.2271419], [-75.6649715, 39.2270928], [-75.6649225, 39.2270443], [-75.6648415, 39.2270933], [-75.6648905, 39.2271419]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000f33ae2908dea52c091065cfc129d434069519fe48eea52c01b947a60119d4340f9f719178eea52c0229fa1c90f9d434082e15cc38cea52c00352ac64119d4340f33ae2908dea52c091065cfc129d4340',-75.66490329999999,39.22710284)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-5.4,3.7,-4.2,2.8,0,0.35,mat='trim')  # brick foundation plinth
    s.walls(-1.5,3.6,-4.1,2.7,0,6.2)  # main 2-story block, facade at +u (NE)
    s.roof_gable(-1.5,3.6,-4.1,2.7,6.2,7.4,axis="v",over=0.35)  # gable, ridge parallel to facade, gable ends on side elevations (photo), standing-seam tin
    s.walls(-5.3,-1.5,-3.8,2.4,0,5.6)  # plainer 2-story rear wing (compressed in footprint)
    s.roof_gable(-5.3,-1.5,-3.8,2.4,5.6,6.7,axis="u",over=0.3)
def openings(s):
    # facade (+u): bay window SE (v<0), centre door, shop window NW; 2/2 windows above
    s.box(3.6,4.15,-3.4,-1.7,0.35,3.0,mat='wall')
    s.win(((4.15,-3.4),(4.15,-1.7)),0.5,1.2,0.8,2.7)
    s.win(((3.6,2.7),(3.6,-4.1)),0.5,1.05,0.15,2.6,"door")
    s.win(((3.6,2.7),(3.6,-4.1)),0.16,1.25,0.7,2.7)
    for t in (0.16,0.5,0.84): s.win(((3.6,2.7),(3.6,-4.1)),t,0.95,3.9,5.7)
    # photographed side (v=-4.1): main side largely blank above, one ground window;
    # small attic window centred in the gable triangle; rear wing 2 windows/floor
    s.win(((1.6,-4.1),(2.5,-4.1)),0.5,0.8,1.0,2.6)
    s.win(((0.6,-4.1),(1.5,-4.1)),0.5,0.55,6.55,7.15)  # gable-end attic window (photo)
    s.win(((0.6,2.7),(1.5,2.7)),0.5,0.55,6.55,7.15)  # matching attic window, far gable
    for u in (0.2,2.2): s.win(((u,2.7),(u+0.9,2.7)),0.5,0.8,1.0,2.7); s.win(((u,2.7),(u+0.9,2.7)),0.5,0.8,3.9,5.7)
    for v in (2.4,-3.8):
        for u in (-4.6,-2.8): s.win(((u,v),(u+0.9,v)),0.5,0.75,1.0,2.6); s.win(((u,v),(u+0.9,v)),0.5,0.75,3.7,5.3)
    s.win(((-5.3,2.4),(-5.3,-3.8)),0.5,0.95,0.15,2.5,"door"); s.win(((-5.3,2.4),(-5.3,-3.8)),0.5,0.9,3.7,5.3)
def refine(s):
    s.roof_shed_u(3.45,4.35,-4.25,2.85,3.55,3.05,over=0.05)  # full-facade pent eave
    s.band(-1.5,3.6,-4.1,2.7,5.85,6.2,mat='trim',off=0.12)  # bracketed cornice/frieze
    s.brackets(((3.6,2.7),(3.6,-4.1)),5.8,n=9)
    for v in (-4.1,2.7): s.box(3.45,3.72,v-0.14,v+0.14,0,6.2,mat='trim')  # corner boards
    # no chimney: none in photo/text (removed stage 5)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2/gable ridge 7.4 m from 2-story photo proportions and 'very slight pitch'; no Overture height.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

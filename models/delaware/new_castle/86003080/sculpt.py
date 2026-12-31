#!/usr/bin/env python3
"""Stinson, J., Farm (750 Corner Ketch Rd., Newark).
Evidence: Text Sec.7 + Photos 1 (dwelling, not modelled),2 (barn from east) viewed. Farm has barn+house+implement shed; matched building is the barn: 'circa 1810 stone and frame bank barn... frame upper level, sided with board and batten, over stone lower level uncoursed fieldstone... bridge house with projecting gable on northeast elevation... shed-roofed addition on both sides of bridge house... tripartite, three bays long by two deep... large double doors on bridge house... stable wall faces southwest.' Photo 2: weathered vertical boards, light metal gable roof, stone base.
MATCH: Top candidate chosen: score 107.9, dist 0.0 m, area 394.3 m2, point-in-footprint, Overture name 'J. Stinson Barn'. House candidate (292.0 m2, 23.7 m, 'J. Stinson House') is the other contributing building, not modelled (complex rule). Identity confident for barn.
Frame u at 37.1 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Uncertainties: Bridge-house/shed split on NE side inferred from footprint bulge + text; stable openings inferred; house/shed excluded."""
import math, sys
from pathlib import Path
REF="86003080"; NAME="Stinson, J., Farm"; GERS="0cffb920-646d-4f43-8ae5-a46da94f17e9"
ANG=37.1; EAVE=7.0; TOTAL=10.2
WALL=[0.45, 0.36, 0.28, 1]; ROOF=[0.62, 0.63, 0.62, 1]; ACCENT=[0.16, 0.14, 0.12, 1]; TEXTURE="board"
ANCHOR=(-75.73104073333333, 39.74419626666667)
FOOTPRINTS=[
 {'gersId': '0cffb920-646d-4f43-8ae5-a46da94f17e9', 'version': 1, 'outline': [[-75.731061, 39.7442223], [-75.7311834, 39.7441444], [-75.7310932, 39.7440512], [-75.7308464, 39.7441955], [-75.7309779, 39.7443151], [-75.7310825, 39.7442491], [-75.731061, 39.7442223]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000639813b4c9ee52c019ba23ad42df4340339875b5cbee52c033c0aa1f40df4340fe14223bcaee52c05846d9113ddf43408f99fa2fc6ee52c0492a53cc41df434052a68757c8ee52c0a1359ab745df4340630b410ecaee52c0e949f48d43df4340639813b4c9ee52c019ba23ad42df4340",-75.73104073333333,39.74419626666667)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-13.3,13.2,-10.1,2.8,0,2.8,mat='trim')  # stone stable level
    s.walls(-13.3,13.2,-10.1,2.8,2.8,7.0)  # board-and-batten upper
    s.roof_gable(-13.3,13.2,-10.1,2.8,7.0,10.2,axis="u",over=0.4)
    # Stage 5: bridge house centred in the NE footprint bulge (u 0.7..12.2),
    # projecting past its flanking shed additions on BOTH sides (text), so the
    # projecting gable + double doors read instead of hiding behind the roof.
    s.walls(0.7,3.6,2.8,7.2,0,4.6)  # west shed addition flanking bridge house
    s.roof_shed_v(0.7,3.6,2.8,7.2,6.4,4.6,over=0.3)
    s.walls(8.4,12.2,2.8,7.2,0,4.6)  # east shed addition flanking bridge house
    s.roof_shed_v(8.4,12.2,2.8,7.2,6.4,4.6,over=0.3)
    s.walls(3.6,8.4,2.8,7.8,0,7.0)  # bridge house, proud of both sheds
    s.roof_gable(3.6,8.4,2.8,7.8,7.0,9.0,axis="v",over=0.3)
def openings(s):
    s.win(((4.0,7.8),(8.0,7.8)),0.5,3.6,2.9,6.4,"door")  # large bridge double doors
    s.win(((5.5,7.8),(6.5,7.8)),0.5,0.9,7.15,8.15)  # bridge gable loft window
    for u in (-10,-4.5,4.5,10):  # stable SW doors/windows
        s.win(((u+0.55,-10.1),(u-0.55,-10.1)),0.5,1.0,0.15,2.3,"door")
    for u in (-7,0,7):
        s.win(((u+0.4,-10.1),(u-0.4,-10.1)),0.5,0.75,3.6,5.4)
    for v in (-7,-3.6):  # gable-end loft/stable openings
        s.win(((-13.3,v+0.5),(-13.3,v-0.5)),0.5,0.95,0.15,2.3,"door")
        s.win(((13.2,v-0.5),(13.2,v+0.5)),0.5,0.95,3.8,5.8)
    s.win(((13.2,-4.4),(13.2,-2.8)),0.5,1.4,7.4,9.2)  # loft window, Photo 2
    s.win(((-13.3,-2.8),(-13.3,-4.4)),0.5,1.4,7.4,9.2)
    for u in (2.15,10.3):  # one regular window centred in each flanking shed
        s.win(((u+0.45,7.2),(u-0.45,7.2)),0.5,0.85,1.2,3.2)
def refine(s):
    s.band(-13.3,13.2,-10.1,2.8,2.62,2.95,mat='accent',off=0.09)  # sill plate line
    for u in range(-12,13,2):  # board-and-batten battens SW
        s.box(u-0.07,u+0.07,-10.22,-10.05,2.8,7.0,mat='accent')
    s.box(3.4,8.6,7.8,9.3,0,2.8,mat='trim')  # bridge ramp abutment, under the doors
    for u in (3.75,8.25):  # battens framing the bridge-house front
        s.box(u-0.07,u+0.07,7.75,7.92,2.8,7.0,mat='accent')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Barn upper eave 7.0/ridge 10.2 m over 2.8 m stone stable level from Photo 2 proportions; no Overture height.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

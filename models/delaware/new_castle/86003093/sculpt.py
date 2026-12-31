#!/usr/bin/env python3
"""McCormack, J., Farm (Newport Gap Turnpike N of Mill Creek Rd., Newark).
Evidence: Text Sec.7 + Photos 16 (dwelling from south, not modelled),17 (barn from east) viewed. Farm: stone house, c.1830 frame-and-stone barn, two contributing outbuildings, seven non-contributing; modelled building is the barn: 'bi-level, stone barn with a frame front wall and a straw shed. There is a shed-roofed addition on the southeast elevation. The stone walls consist of semi-coursed fieldstone with a pebbled stucco finish. Additions are sided with board and batten.' Upper plan three bays by three, centre driveway entered via double doors on rollers; 'three brick arched doorways in the southeast gable end with original board and batten doors'. Photo 17: long vertical-board frame front wall, projecting straw-shed shed roof along front, stone lower level recessed, dark gable roof, SE gable end.
MATCH: Top candidate chosen: score 67.2, dist 2.8 m, polygon-overlap 1.00, 143.9 m2, 14.3x10.0 m plan with long axis NW-SE matching barn ridge/SE gable in text+Photo 17, NW of the house candidates toward Newport Gap Turnpike. No Overture name on any candidate; identity moderate-confident for barn (house/outbuilding candidates rejected by axis/size/position). House and outbuildings not modelled.
Frame u at 56 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above. Uncertainties: No named candidate: barn identity rests on NW-SE axis, size and position vs house candidates; straw-shed strip width and NW/SW openings inferred; house/outbuildings excluded."""
import math, sys
from pathlib import Path
REF="86003093"; NAME="McCormack, J., Farm"; GERS="a178b063-cb57-47e3-b0ff-57e8a1ca3966"
ANG=56; EAVE=7.0; TOTAL=9.8
WALL=[0.55, 0.48, 0.4, 1]; ROOF=[0.35, 0.34, 0.33, 1]; ACCENT=[0.50, 0.46, 0.40, 1]; TEXTURE="board"
ANCHOR=(-75.6565967, 39.755018)
FOOTPRINTS=[
 {'gersId': 'a178b063-cb57-47e3-b0ff-57e8a1ca3966', 'version': 4, 'outline': [[-75.6566263, 39.7550765], [-75.6566913, 39.7550017], [-75.6565523, 39.7549303], [-75.6564873, 39.755005], [-75.6566263, 39.7550765]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000620c512a06ea52c034bdc458a6e043405644f23a07ea52c053f64ce5a3e043404527f0f304ea52c036a15a8ea1e0434051ef4ee303ea52c082a8fb00a4e04340620c512a06ea52c034bdc458a6e04340",-75.6565967,39.755018)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-6.0,2.0,-8.6,5.7,0,2.8,mat='accent')  # pebbled-stucco stone lower level, main barn
    s.walls(-6.0,2.0,-8.6,5.7,2.8,7.0)  # frame upper walls
    s.roof_gable(-6.0,2.0,-8.6,5.7,7.0,9.8,axis="v",over=0.4)  # ridge NW-SE
    # Stage-5: straw shed as projecting lean-to over recessed stone lower
    # level (Photo 17); centre bay open so doors sit in frame front wall.
    s.box(1.82,2.02,-6.5,3.5,2.8,6.2,mat='wall')  # frame front wall panel (recessed)
    s.seg((4.0,-8.6),(4.0,-3.4),2.8,5.2)  # straw-shed board front, SE of centre bay
    s.seg((4.0,0.6),(4.0,5.7),2.8,5.2)  # straw-shed board front, NW of centre bay
    s.seg((2.0,-8.6),(4.0,-8.6),2.8,5.2); s.seg((4.0,5.7),(2.0,5.7),2.8,5.2)  # shed end walls, upper only
    for _v0,_v1 in ((-8.6,-8.15),(-3.65,-3.2),(0.4,0.85),(5.25,5.7)):  # stone piers under shed front
        s.box(3.65,4.0,_v0,_v1,0,2.8,mat='accent')
    s.roof_shed_u(2.0,4.0,-8.6,5.7,6.0,5.2,over=0.2)  # projecting shed roof, Photo 17
def openings(s):
    s.win(((2.02,-3.1),(2.02,0.3)),0.5,3.2,2.8,5.6,"door",mat="roof")  # centre double doors in recessed frame front wall
    for u in (-4.6,-2.0,0.6):  # three brick-arched SE gable doorways, within main gable
        s.win(((u-0.6,-8.6),(u+0.6,-8.6)),0.5,1.05,0.15,2.6,"arch")
    s.win(((-2.5,-8.6),(-1.5,-8.6)),0.5,1.0,4.6,6.4)  # SE loft window
    s.win(((-1.5,5.7),(-2.5,5.7)),0.5,1.0,4.6,6.4)  # NW loft window, inferred
    for u in (-4.2,0.2): s.win(((u-0.55,5.7),(u+0.55,5.7)),0.5,1.0,0.15,2.5,"door")
    for v in (-6.0,2.8):  # SW stable doors
        s.win(((-6.0,v+0.55),(-6.0,v-0.55)),0.5,1.0,0.15,2.4,"door")
    for v in (-6.2,3.4): s.win(((4.0,v-0.45),(4.0,v+0.45)),0.5,0.8,3.4,4.9,mat="roof")  # shed-front windows, upper band
def refine(s):
    s.band(-6.0,2.0,-8.6,5.7,2.62,2.9,mat='accent',off=0.09)  # sill over stone
    for v in (-8,-6,-4,2,4):  # vertical boards, NE straw-shed front (not centre bay)
        s.box(3.96,4.1,v-0.07,v+0.07,2.8,5.2,mat='roof')
    for u in (-4.6,-2.0,0.6):  # brick arch emphasis over SE doors
        s.box(u-0.72,u+0.72,-8.74,-8.58,2.55,2.85,mat='roof')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0/ridge 9.8 m from Photo 17 proportions; Overture height 5.07 m below eave, not used as total.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

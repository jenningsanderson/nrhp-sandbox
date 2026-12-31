#!/usr/bin/env python3
"""Air Service, Inc. Hangar at Bellanca Airfield (DE 273 and Center Point Blvd, New Castle).
Evidence: NPS Text Sec.7 pp.1-2 + Photos viewed (south tympanum/ghost sign, west addition/vestibule). c.1936, 'approximately 60' x 180' hangar, concrete block with brick detailing at door openings/piers, modified closed arch roof on three wooden fan trusses'; west 1-storey frame addition longer than arched section, hipped roof, gable entry vestibule; east 1-storey shed addition southern half; asbestos shingle over weatherboard. South facade nine sliding metal doors (multi-pane lights above, boarded), two pedestrian doors, centre roll-up, ghost sign on tympanum (lettering not modelled), single-bay shed addition. North: six sets of three grouped multi-pane windows + singles, virtual wall of light, roof slopes down to rear.
MATCH: top candidate kept (106.9, point-in-footprint, 0 m, 1091.8 m2, name 'Air Service, Inc. Hangar'); outline = main arch block u-20.5..20.8/v-6..13.5 + west/east additions, total length 54.3 m ~180'. Frame u east, v north.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="05000601"; NAME="Air Service, Inc. Hangar at Bellanca Airfield"; GERS="0c01f93c-cb4c-427e-bb6b-326313b62ad2"
ANG=-2.8; EAVE=4.6; TOTAL=9.8
WALL=[0.8, 0.78, 0.72, 1]; ROOF=[0.45, 0.44, 0.42, 1]; ACCENT=[0.22, 0.25, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-75.58673945714285, 39.664271907142854)
FOOTPRINTS=[
 {'gersId': '0c01f93c-cb4c-427e-bb6b-326313b62ad2', 'version': 2, 'outline': [[-75.5869844, 39.6644342], [-75.5870534, 39.6644368], [-75.5870681, 39.6642052], [-75.587003, 39.6642027], [-75.5870014, 39.6642278], [-75.5869824, 39.6642271], [-75.5864995, 39.6642089], [-75.5865017, 39.6641743], [-75.5864886, 39.6641738], [-75.5864323, 39.6641717], [-75.5864255, 39.6642778], [-75.5864662, 39.6642794], [-75.5864596, 39.6643836], [-75.5869863, 39.6644034], [-75.5869844, 39.6644342]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f000000c850042791e552c006ac0b2e0cd543405c806c4892e552c02321db430cd543409781148692e552c0a4ea0dad04d54340d9e9077591e552c01b35159804d5434033ed516e91e552c0090ca36a05d54340f7d4a01e91e552c0f7cec36405d54340b4e7323589e552c0279b17cc04d5434019236d3e89e552c0feabd8a903d54340841e7b0789e552c016eea6a503d543405b74571b88e552c0e036099403d543409702d2fe87e552c0bb3a110e07d54340674d87a988e552c008347d1b07d54340379bd88d88e552c0d7ff94850ad54340ce6cfc2e91e552c0f42cad2b0bd54340c850042791e552c006ac0b2e0cd54340",-75.58673945714285,39.664271907142854)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-20.5,20.8,-6.0,13.5,0,4.6)                 # main hangar walls to springing
    # modified closed-arch roof: segmented profile south(v-6) crown to north(v13.5)
    prof=[(-6.0,4.6),(-3.5,7.4),(-0.5,9.0),(2.5,9.8),(5.5,9.7),(8.5,8.9),(11.0,7.2),(13.5,5.2)]
    for (v0,h0),(v1,h1) in zip(prof,prof[1:]):
        s.B.roof_quad("roof",(s.T(-20.8,v0),h0),(s.T(21.1,v0),h0),(s.T(21.1,v1),h1),(s.T(-20.8,v1),h1))
        for u in (-20.5,20.8):  # arched end tympana
            s.B.g.triangle("wall",P(s.T(u,v0),4.6),P(s.T(u,v1),4.6),P(s.T(u,v0),h0))
            s.B.g.triangle("wall",P(s.T(u,v1),4.6),P(s.T(u,v1),h1),P(s.T(u,v0),h0))
    s.walls(-27.6,-20.5,-8.8,17.0,0,3.4)                # west frame addition
    s.roof_hip(-27.6,-20.5,-8.8,17.0,3.4,5.0,inset=2.4,over=0.3)
    s.walls(20.8,26.7,-9.8,2.0,0,3.2)                   # east shed addition (south half)
    s.roof_shed_u(20.8,26.7,-9.8,2.0,4.3,3.3,over=0.25)
    s.walls(-27.6,-24.6,-5.5,-2.0,0,3.1)                # gable entry vestibule, west
    s.roof_gable(-27.6,-24.6,-5.5,-2.0,3.1,4.3,axis="u",over=0.2)

def openings(s):
    for k in range(9):  # nine sliding hangar doors, south facade
        s.win(((-20.5,-6.0),(20.8,-6.0)),(k+0.5)/9,3.7,0.15,4.25)
    s.win(((-20.5,-6.0),(20.8,-6.0)),0.5,3.0,0.15,3.6,"door")  # centre roll-up
    for k in range(6):  # north glass wall: six grouped sets
        s.win(((-20.5,13.5),(20.8,13.5)),(k+0.5)/6,4.6,1.0,4.5)
    for t in (0.04,0.96):
        s.win(((-20.5,13.5),(20.8,13.5)),t,1.4,1.2,4.3)
    for k in range(6):  # west addition irregular fenestration
        t=(k+0.5)/6
        s.win(((-27.6,-8.8),(-27.6,17.0)),t,1.1,1.1,2.8)
    s.win(((-27.6,-5.5),(-27.6,-2.0)),0.5,1.2,0.15,2.7,"door")
    for k in range(3):
        s.win(((26.7,-9.8),(26.7,2.0)),(k+0.5)/3,1.2,1.1,2.8)
        s.win(((20.8,-9.8),(26.7,-9.8)),(k+0.5)/3,1.2,1.1,2.8)

def refine(s):
    for u in (-20.5,-6.8,6.8,20.8):  # corbelled brick piers at truss lines, E/W
        s.box(u-0.32,u+0.32,-6.25,-5.75,0,4.6,mat="roof")
    s.band(-20.5,20.8,-6.0,13.5,4.35,4.65,mat="trim",off=0.1)  # boxed cornice line
    s.band(-27.6,-20.5,-8.8,17.0,0,0.55,mat="roof",off=0.07)   # block foundation

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Hangar doors ~4.2 m, modified closed-arch roof crown 9.8 m sloping to north glass wall (Sec.7 + Photos); additions 1 storey ~3.4 m. Overture height 3.59 m is addition-scale, not arch crown.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

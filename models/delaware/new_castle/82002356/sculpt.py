#!/usr/bin/env python3
"""Linden Hill (US 13, St. Georges).
Evidence: five-bay, two-and-one-half story brick house center hall, long kitchen wing at right angles; facade Flemish Bond, molded brick cornice, two interior end chimneys on gabled roof, third chimney center kitchen wing; three wooden dormers segmented arches/paneled pilasters; ground facade central doorway flanked by two windows, second floor five windows above; shutters (ground paneled); no windows north side, south two windows one each floor near right corner; three-bay one-story central porch turned columns, ogee arches (Text p.13). Photos p.1 east facade 3 dormers/metal roof/porch, p.3 south gable + kitchen wing west. NumCBldg 3: barn/shed/garage candidates rejected by name/class, main house only.
MATCH: top candidate score 115.0 dist 0.0m area 305.6m2 name 'Linden Hill' evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Linden Hill'"]; anchor unverified.
Frame u at 5 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="82002356"; NAME='Linden Hill'; GERS="a3f74b7b-34fc-4b94-b7d9-eb45859e1ffa"
ANG=5; EAVE=6.3; TOTAL=10.0
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.55, 0.58, 0.6, 1]; ACCENT=[0.14, 0.15, 0.17, 1]; TEXTURE="brick"
ANCHOR=(-75.65528597272727, 39.56343702727273)
FOOTPRINTS=[
 {'gersId': 'a3f74b7b-34fc-4b94-b7d9-eb45859e1ffa', 'version': 2, 'outline': [[-75.6551735, 39.5635228], [-75.6552754, 39.5635145], [-75.6552722, 39.5634882], [-75.6553076, 39.5634855], [-75.6552995, 39.5634277], [-75.6554578, 39.5634152], [-75.6554438, 39.5633249], [-75.6552936, 39.5633352], [-75.6552968, 39.5633801], [-75.655152, 39.5633904], [-75.6551735, 39.5635228]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b0000002dedd45ceee952c07246de8321c84340e4373b08f0e952c030293e3e21c84340973ecffaefe952c049579f6120c843407fb4498ff0e952c09622f94a20c843407365506df0e952c08b941c661ec843401eba4505f3e952c0df0841fd1dc843406c578dcaf2e952c0e042c3071bc84340cc519154f0e952c0c2572a5e1bc843401a4bfd61f0e952c0ce5bd0d61cc843402d7aa702eee952c0b070372d1dc843402dedd45ceee952c07246de8321c84340",-75.65528597272727,39.56343702727273)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-1.5,11.0,-6.1,8.6,0,0.3,mat='trim'); s.box(-14.9,-1.5,-11.2,-1.0,0,0.3,mat='trim')
    s.walls(-1.5,11.0,-6.1,8.6,0,6.3)  # main block, facade east u=11, ridge N-S (v)
    s.roof_gable(-1.5,11.0,-6.1,8.6,6.3,9.6,axis="v",over=0.35)
    s.walls(-14.9,-1.5,-11.2,-1.0,0,4.4)  # long kitchen wing at right angles, west/south
    s.roof_gable(-14.9,-1.5,-11.2,-1.0,4.4,7.0,axis="u",over=0.3)
    s.box(11.0,12.9,-1.2,3.8,0,0.4,mat='trim')  # central porch deck east (outside footprint)
    s.roof_hip(11.0,12.9,-1.2,3.8,3.3,4.0,0.9,over=0.18)

def openings(s):
    # east facade: 5 bays along v, centre door v=1.3
    for v in (-4.3,-1.5,4.1,6.9): s.win(((11.0,v-0.5),(11.0,v+0.5)),0.5,0.95,1.0,3.0)
    s.win(((11.0,0.7),(11.0,1.9)),0.5,1.15,0.4,2.9,"door"); s.win(((11.0,0.85),(11.0,1.75)),0.5,0.85,2.95,3.45,"arch")
    for v in (-4.3,-1.5,1.3,4.1,6.9): s.win(((11.0,v-0.5),(11.0,v+0.5)),0.5,0.9,4.1,5.9)
    # south gable: two windows near east corner + attic arch (Photo p.3); north gable: none (text)
    s.win(((8.6,-6.1),(9.6,-6.1)),0.5,0.9,1.0,3.0); s.win(((8.6,-6.1),(9.6,-6.1)),0.5,0.9,4.1,5.9)
    s.win(((4.3,-6.1),(5.2,-6.1)),0.5,0.8,7.0,8.6,"arch")
    # kitchen wing south + west
    for u in (-12.8,-10.2,-7.6,-5.0,-2.8): s.win(((u-0.45,-11.2),(u+0.45,-11.2)),0.5,0.85,1.0,2.7)
    for u in (-11.5,-8.9,-6.3,-3.7): s.win(((u-0.45,-11.2),(u+0.45,-11.2)),0.5,0.85,3.2,4.25)
    s.win(((-14.9,-7.0),(-14.9,-6.0)),0.5,0.9,1.0,2.7); s.win(((-13.2,-1.0),(-12.2,-1.0)),0.5,0.95,0.35,2.6,"door")

def refine(s):
    for v in (-2.9,1.3,5.5): s.dormer(9.9,v,"E",6.45,w=1.25,h=1.5,depth=1.7)  # three facade dormers
    for v in (-1.2,1.3,3.8): s.column(12.7,v,0.4,3.3,0.12)  # turned porch columns
    s.chimney(4.75,-5.2,8.2,10.0,0.95,mat='accent'); s.chimney(4.75,7.7,8.2,10.0,0.95,mat='accent'); s.chimney(-8.2,-6.1,6.0,7.7,0.8,mat='accent')
    s.band(-1.5,11.0,-6.1,8.6,6.0,6.3,mat='trim',off=0.08)  # molded brick cornice line
    for v in (-4.3,-1.5,1.3,4.1,6.9):  # dark upper shutters
        s.box(11.02,11.16,v-0.85,v-0.55,4.1,5.9,mat='accent'); s.box(11.02,11.16,v+0.55,v+0.85,4.1,5.9,mat='accent')
    for v in (-4.3,-1.5,4.1,6.9):  # pale paneled ground shutters
        s.box(11.02,11.16,v-0.88,v-0.55,1.0,3.0,mat='trim'); s.box(11.02,11.16,v+0.55,v+0.88,1.0,3.0,mat='trim')
    s.steps(((12.9,0.7),(12.9,1.9)),0.5,w=1.9,top=0.4,n=3)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 6.3/ridge 9.6, kitchen wing eave 4.4/ridge 7.0 from Photos pp.1,3; Overture height 4.38 m below eave, not used. Total 10.0 = chimney.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

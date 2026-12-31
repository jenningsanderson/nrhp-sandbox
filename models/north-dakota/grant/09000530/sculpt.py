#!/usr/bin/env python3
"""Evangelisch Lutheraner Dreieinigkeit Gemeinde (Trinity Lutheran, 1902-05,
tower 1909, apse 1942), 63rd St SW, New Leipzig vicinity.
Evidence read: Section 7 (Photos PDF NOT digitized - placeholder; photo
captions in Text PDF): Gothic Revival wood frame, main section approx
23x42ft, concrete foundation, gable roof asphalt shingles, horizontal lap /
white vinyl siding (1997), three Gothic arch windows east + west; bell tower
+ steeple over new south entrance approx 10x13ft, two-light Gothic fixed pane
over four-pane wood doors, three concrete steps, rectangular window each side
of entrance, skirt roof wood shingles with small gable for light, tower
rectangular with single round light south, bells above main gable peak in
louvered openings, finials removed, eight-sided wood-shingle steeple, wooden
cross at pinnacle + small cross north gable peak; 1942 five-sided apse rear,
roof connects 3ft below ridge same pitch, Gothic windows NW/NE walls, small
hip-roofed side rooms extending 2ft beyond nave width, brick chimney east
room junction. Fence/gate/sign/cemetery not modelled.
MATCH FLAG (held): NRHP point 211m north of the only candidate, named
'Trinity Church' in Overture, 185.6m2, outline 9.3m wide x 21.6m with south
tower projection - identity by name + isolation + form; point rejected as
erroneous, footprint reassigned. Anchor = ring vertex-mean.
Frame u east, v north; entrance south (-v), apse north (+v).
No procedural generator; explicit dimensions from evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate,
stage-5 fix round addressing the independent judge's largest discrepancy
(no stage-4; re-judge pending). This script builds the final stage-5 model."""
import math, sys
from pathlib import Path
REF="09000530"; NAME='Evangelisch Lutheraner Dreieinigkeit Gemeinde'; GERS="d35c9cc8-49cf-4e4d-aa55-00f605945dad"
ANG=0; EAVE=4.6; TOTAL=14.8
WALL=[0.94, 0.94, 0.92, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.22, 0.24, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-101.9666714625,46.5011977125)
FOOTPRINTS=[
 {"gersId": "d35c9cc8-49cf-4e4d-aa55-00f605945dad", "version": 1, "outline": [[-101.9667339, 46.5011634], [-101.9666958, 46.5011634], [-101.9666956, 46.501134], [-101.9666431, 46.5011341], [-101.9666432, 46.5011635], [-101.9666125, 46.5011636], [-101.9666131, 46.50133], [-101.9667345, 46.5013297], [-101.9667339, 46.5011634]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000cf1bddf7de7d59c0e1794e1f264047408e8b0f58de7d59c0e1794e1f26404740f9cb3857de7d59c0f374ae2825404740dc59057bdd7d59c08834852925404740a6b9707bdd7d59c07539252026404740e8d9acfadc7d59c00af9fb2026404740a71831fddc7d59c07940d9942b4047408e5a61fade7d59c0ba0155922b404740cf1bddf7de7d59c0e1794e1f26404740",-101.9666714625,46.5011977125)
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)

def massing(s):
    s.walls(-3.5,3.5,-3.8,10.5,0,4.6)                  # nave 23ft wide
    s.roof_gable(-3.5,3.5,-3.8,10.5,4.6,7.6,axis="v",over=0.35)
    s.walls(-1.9,1.9,-7.0,-3.8,0,5.4)                  # south entrance/tower base 10x13ft
    s.roof_shed_v(-1.9,1.9,-7.0,-3.8,5.0,6.4,over=0.3)  # skirt roof narrowing to tower
    s.walls(-1.35,1.35,-6.2,-4.4,5.4,8.8)              # rectangular tower shaft
    s.walls(-1.3,1.3,-6.15,-4.45,8.8,10.7)             # belfry, louvered openings
    s.cone(0,-5.3,1.55,10.7,14.3,mat="accent",seg=8)   # narrow raised eight-sided steeple, wood shingles
    s.prism([(-3.5,10.5),(3.5,10.5),(2.6,13.2),(0,14.3),(-2.6,13.2)],0,4.3,mat="wall")  # five-sided apse
    s.roof_hip(-3.5,3.5,10.5,14.0,4.3,6.6,inset=1.8,over=0.22)  # five-sided apse hip breaks, clipped eaves
    s.walls(3.5,4.7,8.8,11.6,0,3.4); s.walls(-4.7,-3.5,8.8,11.6,0,3.4)  # side rooms shifted north, clear of 3rd window v=7.1
    s.roof_hip(3.5,4.7,8.8,11.6,3.4,4.6,inset=0.7,over=0.2)
    s.roof_hip(-4.7,-3.5,8.8,11.6,3.4,4.6,inset=0.7,over=0.2)
def identity(s):
    for v in (-0.5,3.3,7.1):                           # three Gothic windows each side
        s.win(((3.5,10.5),(3.5,-3.8)),(10.5-v)/14.3,1.05,1.5,4.1,"gothic")
        s.win(((-3.5,-3.8),(-3.5,10.5)),(v+3.8)/14.3,1.05,1.5,4.1,"gothic")
    s.win(((-1.9,-7.0),(1.9,-7.0)),0.5,1.7,0.25,2.9,"door")     # four-pane double doors
    s.win(((-1.9,-7.0),(1.9,-7.0)),0.5,1.25,3.2,4.9,"gothic")   # two-light Gothic pane above
    s.win(((1.9,-3.8),(1.9,-7.0)),0.5,0.85,1.5,3.1)             # entrance side windows
    s.win(((-1.9,-7.0),(-1.9,-3.8)),0.5,0.85,1.5,3.1)
    s.win(((-1.35,-6.2),(1.35,-6.2)),0.5,0.75,6.9,7.65,"disc")  # round light, tower south
    for seg in [((-1.3,-6.15),(1.3,-6.15)),((1.3,-4.45),(1.3,-6.15)),
                ((1.3,-4.45),(-1.3,-4.45)),((-1.3,-6.15),(-1.3,-4.45))]:
        s.win(seg,0.5,1.25,9.15,10.45,mat="roof")      # louvered (dark slatted) belfry openings
    for z in (9.45,9.8,10.15):                         # louver slats, south face
        s.box(-0.62,0.62,-6.24,-6.14,z,z+0.09,mat="trim")
    s.win(((2.6,13.2),(3.5,10.5)),0.5,0.9,1.5,3.9,"gothic")     # apse NE/NW Gothic windows
    s.win(((-3.5,10.5),(-2.6,13.2)),0.5,0.9,1.5,3.9,"gothic")
    s.win(((4.7,11.6),(4.7,8.8)),0.5,0.9,1.6,3.0)               # east room three-light window
    s.win(((-4.7,8.8),(-4.7,11.6)),0.5,0.95,0.15,2.5,"door")    # west room plank door
def finish(s):
    s.box(-0.07,0.07,-5.37,-5.23,14.25,14.85,mat="trim")         # steeple cross
    s.box(-0.42,0.42,-5.37,-5.23,14.55,14.69,mat="trim")
    s.box(-0.06,0.06,10.35,10.5,7.6,8.25,mat="trim")             # north gable cross
    s.box(-0.34,0.34,10.35,10.5,7.95,8.07,mat="trim")
    s.box(-0.95,0.95,-7.12,-6.3,5.05,5.22,mat="trim"); s.roof_gable(-0.7,0.7,-7.1,-6.25,5.22,5.95,axis="v",over=0.1)  # tidy small gable over entry light
    s.chimney(4.05,11.3,3.9,5.5,0.42,mat="accent")               # small brick chimney, east junction
    s.steps(((-1.9,-7.0),(1.9,-7.0)),0.5,w=2.2,top=0.55,n=3)
    s.rail(((-1.35,-7.75),(-1.35,-7.0)),0.55,1.35,n=3)
    s.rail(((1.35,-7.0),(1.35,-7.75)),0.55,1.35,n=3)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Nave eave 4.6m/ridge 7.6m, bell tower + eight-sided steeple + cross to 14.8m from Section 7 dims (nave 23x42ft, entrance 10x13ft) + photo captions; Photos PDF not digitized, text-only evidence. No Overture height.',photo_credit='NRHP nomination Text PDF photo captions (Photos PDF not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

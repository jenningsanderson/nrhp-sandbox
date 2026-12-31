#!/usr/bin/env python3
"""Stewart, James, House (CR 401, Glasgow).
Evidence: Text Sec.7 + Photos 1,3,5,7 viewed. 'three distinct two-story, gable-roofed, brick sections joined at the endwalls, plus a one-story, brick, lean-to... separate rooflines of graduated height, tallest at west... six-over-six sash... hip-roofed porch with four chamfered posts... standing seam metal, painted red... three shed-roofed porches across the rear... exposed endwall two louvered windows in the gable, on either side of an interior brick chimney.' Photo 7: rear shed porches + glass sunroom/lean-to SE; smokehouse/shop are separate outbuildings, not modelled.
MATCH: Top candidate chosen: score 107.1, dist 0.0 m, area 223.3 m2, point-in-footprint, Overture name 'James Stewart House'. Smokehouse candidate (24.5 m2, 2.1 m) rejected by name/size. SE footprint block read as lean-to/sunroom merged with rear porches. Identity confident.
Frame u at 2.6 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Uncertainties: Section split points inferred from bay counts; lean-to vs sunroom split in SE block inferred; east wing facade bay count follows text (1 bay) over photo ambiguity."""
import math, sys
from pathlib import Path
REF="86001314"; NAME="Stewart, James, House"; GERS="f6c1933c-2a2e-4af0-b5aa-15c373195092"
ANG=2.6; EAVE=6.9; TOTAL=10.6
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.48, 0.24, 0.19, 1]; ACCENT=[0.14, 0.16, 0.15, 1]; TEXTURE="brick"
ANCHOR=(-75.7153158, 39.6007052)
FOOTPRINTS=[
 {'gersId': 'f6c1933c-2a2e-4af0-b5aa-15c373195092', 'version': 2, 'outline': [[-75.7153085, 39.6006561], [-75.7152326, 39.6006597], [-75.7152361, 39.6007036], [-75.7152361, 39.6007199], [-75.7152602, 39.6007202], [-75.7152629, 39.6007695], [-75.715501, 39.6007622], [-75.7154909, 39.6006747], [-75.7153139, 39.6006809], [-75.7153085, 39.6006561]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000a00000041834d9dc7ed52c04bd2904ce2cc43401d82f45ec6ed52c039c3c36ae2cc4340ca9aa26dc6ed52c0744b06dbe3cc4340ca9aa26dc6ed52c03847c263e4cc434059c8b7d2c6ed52c0f6854666e4cc4340b2e20adec6ed52c09677d503e6cc434057d0b4c4caed52c025d698c6e5cc43407b05589acaed52c06e0498e8e2cc4340f3b7f3b3c7ed52c07a6a9a1ce3cc434041834d9dc7ed52c04bd2904ce2cc4340",-75.7153158,39.6007052)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-15.6,-8.6,-2.7,7.0,0,6.9); s.roof_gable(-15.6,-8.6,-2.7,7.0,6.9,9.8,axis="u",over=0.35)  # tall west wing
    s.walls(-8.6,-1.6,-2.7,7.0,0,6.4); s.roof_gable(-8.6,-1.6,-2.7,7.0,6.4,9.1,axis="u",over=0.35)  # center
    s.walls(-1.6,4.9,-2.7,7.0,0,5.9); s.roof_gable(-1.6,4.9,-2.7,7.0,5.9,8.4,axis="u",over=0.35)  # east kitchen wing
    s.walls(0.0,6.9,-5.5,1.3,0,3.0)  # SE lean-to / sunroom block
    s.roof_shed_v(0.0,6.9,-5.5,1.3,2.7,3.5,over=0.25)
def openings(s):
    for u in (-14.2,-12.1,-10.0):  # west wing north, 3 bays
        s.win(((u-0.5,7.0),(u+0.5,7.0)),0.5,0.95,1.0,3.2); s.win(((u-0.5,7.0),(u+0.5,7.0)),0.5,0.95,4.2,6.1)
    s.win(((-7.6,7.0),(-6.4,7.0)),0.5,1.1,0.15,2.9,"door")  # relocated center entrance
    for u in (-4.6,-2.8):
        s.win(((u-0.5,7.0),(u+0.5,7.0)),0.5,0.95,1.0,3.2)
    for u in (-7.0,-4.6,-2.8):
        s.win(((u-0.5,7.0),(u+0.5,7.0)),0.5,0.95,4.0,5.8)
    s.win(((1.2,7.0),(2.2,7.0)),0.5,0.95,1.0,3.0); s.win(((1.2,7.0),(2.2,7.0)),0.5,0.95,3.9,5.4)  # east 1-bay facade
    s.win(((3.6,7.0),(4.4,7.0)),0.5,0.8,1.0,2.8)
    for u in (-13.5,-10.5,-6.5,-3.5,0.5,3.2):  # rear south
        s.win(((u+0.5,-2.7),(u-0.5,-2.7)),0.5,0.95,1.0,3.1); s.win(((u+0.5,-2.7),(u-0.5,-2.7)),0.5,0.95,4.0,5.7)
    s.win(((-5.6,-2.7),(-4.4,-2.7)),0.5,1.1,0.15,2.8,"door")
    for v in (0.2,3.4):  # west gable louvered windows flanking chimney
        s.win(((-15.6,v+0.4),(-15.6,v-0.4)),0.5,0.7,7.3,8.6)
    for u in (1.2,3.0,4.8,6.2):  # sunroom glazing south
        s.win(((u+0.6,-5.5),(u-0.6,-5.5)),0.5,1.1,0.7,2.6)
    s.win(((6.9,-3.6),(6.9,-1.4)),0.5,1.4,0.7,2.6)
def refine(s):
    for u0,u1,h in ((-15.6,-8.6,6.9),(-8.6,-1.6,6.4),(-1.6,4.9,5.9)):
        s.band(u0,u1,-2.7,7.0,h-0.32,h,mat='trim',off=0.08)  # molded box cornice
    s.band(-15.6,-8.6,-2.7,7.0,3.55,3.75,mat='trim',off=0.05)  # west stringcourse
    # hip-roofed front porch, four chamfered posts
    s.box(-8.8,-2.2,7.0,9.4,0,0.3,mat='trim')
    for u in (-8.4,-6.4,-4.4,-2.6): s.column(u,9.1,0.3,3.3,0.11)
    s.roof_hip(-8.8,-2.2,7.0,9.4,3.3,4.15,inset=1.0,over=0.25)
    # rear shed-roofed porches
    for u in range(-15,5,3): s.column(u,-4.9,0,2.75,0.09)
    s.roof_shed_v(-15.4,4.7,-5.1,-2.6,2.75,3.45,over=0.2)
    for u in (-15.1,-8.6,-1.6,4.4): s.chimney(u,2.15,7.6,10.6 if u==-15.1 else 10.0,w=1.0)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"West eave 6.9/ridge 9.8 m, center 6.4/9.1, east 5.9/8.4 (graduated rooflines, Photo 1), chimneys to 10.6; Overture height 4.86 m is below eaves, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

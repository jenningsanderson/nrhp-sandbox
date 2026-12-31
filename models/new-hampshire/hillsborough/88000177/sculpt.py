#!/usr/bin/env python3
"""Hubbard, Thomas Russell, House (88000177), 220 Myrtle St., Manchester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1867 Thomas Russell Hubbard House, Italian Villa, 2.5-story beaded-clapboard frame on split-fieldstone foundation, L-plan disguised by intersecting roofs, porches/bays/balconies/canopies, flat-roofed L core, dominant 4-story hip-roofed tower at axis intersection marking entrance (flat portico on paired square columns, bracketed/denticulated entablature; tower 2nd pedimented window, 3rd bulls-eye, 4th three arched windows/elevation, rope moulding, console brackets, deep cornice); east wing 3-sided bay + balustraded balcony + canopy + arched attic window, 2-story bay on east; west wing canopy, arched window, end bay/balcony. Photo 1 south front viewed.
MATCH: Chosen e59f2492 218.2m2 dist17.0m score23.0, class house 3 floors, L/complex outline 17.6x17.1m matching tower+wings; rejected 3460c453 37m2 garage and smaller fragments. Assumptive nearest <=25m, identity_held.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 7.6deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88000177"; NAME="Hubbard, Thomas Russell, House"; GERS="e59f2492-08b9-4a23-8a90-41ec4d1b643f"
ANG=7.6; EAVE=8.6; TOTAL=15.0
WALL=[0.9, 0.87, 0.78, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.45, 0.4, 0.34, 1]; TEXTURE="clapboard"
ANCHOR=(-71.45458285625,42.99837431875)
FOOTPRINTS=[
 {'gersId': 'e59f2492-08b9-4a23-8a90-41ec4d1b643f', 'version': 2, 'outline': [[-71.4545116, 42.9984246], [-71.4545187, 42.9984634], [-71.4546191, 42.9984536], [-71.4546136, 42.9984234], [-71.4546915, 42.9984158], [-71.4546849, 42.9983797], [-71.4546992, 42.9983783], [-71.4546882, 42.998318], [-71.4546065, 42.998326], [-71.4546036, 42.9983104], [-71.4545642, 42.9983142], [-71.4545632, 42.9983085], [-71.4544916, 42.9983155], [-71.4545006, 42.9983646], [-71.4544827, 42.9983861], [-71.4544865, 42.998407], [-71.4545116, 42.9984246]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000c569d2b716dd51c0cd429660cc7f4540e8fa99d516dd51c061a010a6cd7f4540c4a8b57a18dd51c06749db53cd7f45404714a46318dd51c0d3478556cc7f45403a9160aa19dd51c0a367c416cc7f45400bdfb18e19dd51c0c23ef0e7ca7f45401c61acca19dd51c09ec431dcca7f45402338899c19dd51c00a815ce2c87f45402383dc4518dd51c08d5f7825c97f454035a9b23918dd51c0dba09ba2c87f4540ac3b719417dd51c0f3107cc2c87f4540c47d3f9017dd51c0cf68ab92c87f4540a193ef6316dd51c081cb63cdc87f4540cb40af8916dd51c0f83d4569ca7f454042469b3e16dd51c0f723a01dcb7f45404e7e8b4e16dd51c07a8cf2cccb7f4540c569d2b716dd51c0cd429660cc7f4540",-71.45458285625,42.99837431875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # u east, front south -v; tower at u -2.6..0.6
    s.walls(-8.2,6.5,1.7,9.1,0,8.6)  # main north block
    s.box(-8.45,6.75,1.45,9.35,8.6,8.9,mat='roof')  # stage 5: flat-roofed L core, no truncated hip
    s.walls(0.6,6.5,-7.4,1.7,0,7.6)  # east wing
    s.roof_gable(0.6,6.5,-7.4,1.7,7.6,9.9,axis='v',over=0.45)
    s.walls(-9.3,-2.6,-5.0,1.7,0,7.2)  # west wing
    s.roof_gable(-9.3,-2.6,-5.0,1.7,7.2,9.3,axis='v',over=0.45)
    # stage 5: tower is a square 3.2x3.2 m shaft at the axis intersection,
    # not an 8.5 m-deep slab; behind it a lower flat-roofed core links wings
    s.walls(-2.6,0.6,-3.6,1.7,0,7.8)
    s.box(-2.75,0.75,-3.75,1.85,7.8,8.05,mat='roof')
    s.walls(-2.6,0.6,-6.8,-3.6,0,13.2)  # 4-story square tower
    s.roof_hip(-2.6,0.6,-6.8,-3.6,13.2,15.0,1.2,over=0.55)
    # stage 5: three-sided (angled) east bay instead of a flat wall
    s.prism([(6.5,-0.4),(7.9,0.15),(8.35,1.35),(7.9,2.55),(6.5,3.1)],0,6.4,mat='wall',cap='roof')

    F=((-2.6,-6.8),(0.6,-6.8))
    s.win(F,0.5,1.5,0.35,3.3,'door'); s.win(F,0.5,1.0,4.6,6.9)
    s.win(F,0.5,0.75,8.2,9.0,'disc')
    for t in (0.22,0.5,0.78): s.win(F,t,0.62,10.6,12.7,'arch')
    E=((0.6,-7.4),(6.5,-7.4))
    for t in (0.25,0.5,0.75): s.win(E,t,1.05,0.9,3.5)
    s.win(E,0.5,1.25,4.6,6.9); s.win(E,0.5,0.8,8.0,9.2,'arch')
    W=((-9.3,-5.0),(-2.6,-5.0))
    s.win(W,0.5,1.1,0.9,3.4); s.win(W,0.5,1.1,4.6,6.8,'arch')
    for seg in (((7.9,0.15),(8.35,1.35)),((8.35,1.35),(7.9,2.55))):  # angled bay faces
        s.win(seg,0.5,0.8,1.0,3.5); s.win(seg,0.5,0.8,4.6,6.1)
    for seg in (((0.6,-6.8),(0.6,-3.6)),((-2.6,-3.6),(-2.6,-6.8))):  # tower sides
        s.win(seg,0.5,0.75,8.2,9.0,'disc')
        for t in (0.22,0.5,0.78): s.win(seg,t,0.55,10.6,12.7,'arch')
    for seg in (((-9.3,1.7),(-9.3,-5.0)),((6.5,-7.4),(6.5,1.7))):
        for t in (0.3,0.7): s.win(seg,t,1.0,1.0,3.4); s.win(seg,t,1.0,4.7,6.8)
    for t in (0.18,0.38,0.58,0.78):
        s.win(((6.5,9.1),(-8.2,9.1)),t,1.05,1.1,3.5); s.win(((6.5,9.1),(-8.2,9.1)),t,1.05,4.8,7.2)

    s.box(-2.9,0.9,-7.45,-6.8,3.55,3.9,mat='trim')  # entrance portico
    for u in (-2.55,-2.25,0.25,0.55): s.column(u,-7.3,0.35,3.55,0.11)
    s.brackets(((-2.9,-7.5),(0.9,-7.5)),3.85,n=8)
    s.band(-2.6,0.6,-6.8,-3.6,12.55,13.2,mat='trim',off=0.16)  # deep tower cornice, square shaft
    s.brackets(((-2.6,-7.0),(0.6,-7.0)),13.1,n=7)
    s.box(1.2,5.9,-7.55,-7.35,4.05,4.3,mat='trim'); s.rail(((1.2,-7.5),(5.9,-7.5)),4.3,5.15,n=12)  # east balcony
    s.box(2.3,4.8,-7.7,-7.35,7.15,7.45,mat='trim')  # east canopy
    s.box(-9.2,-2.7,-5.55,-5.0,3.85,4.12,mat='trim')  # west canopy
    s.band(-8.2,6.5,1.7,9.1,0,0.9,mat='accent',off=0.08)  # split-fieldstone foundation
    s.band(0.6,6.5,-7.4,1.7,0,0.9,mat='accent',off=0.05)
    s.band(-9.3,-2.6,-5.0,1.7,0,0.9,mat='accent',off=0.05)
    s.band(-2.6,0.6,-6.8,-3.6,0,0.9,mat='accent',off=0.05)
    s.cone(-1.0,-5.2,0.14,15.0,15.9)  # tower finial, centred on square shaft
    s.steps(F,0.5,w=2.2,top=0.35,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m main/total 15.0m tower hip (finial 15.9m), 4-story tower vs 2.5-story house from photo.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

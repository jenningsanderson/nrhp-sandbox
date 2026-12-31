#!/usr/bin/env python3
"""Hotel Franklin (07000520), 217 West Jefferson, Mangum.
Evidence: 1929 five-story red brick Renaissance Revival hotel, 51x112 ft, limestone trim, narrow south primary facade with three bays floors 2-5, centered ground entry, coffee-shop entry in one-story west section, scalloped limestone cornice, stone belts, 1/1 windows, east elevation ten windows per upper floor, elevator penthouse on west roof with neon Hotel Franklin sign, smokestacks. Photos viewed (south/east and west/north).
MATCH: Chosen candidate 0 score 35.0 dist 5.0m area 643.1m2 (main block + one-story west section), margin 11.7 over 1808m2 neighbour rejected as oversize. Anchor = footprint ring vertex-mean, never NRHP point.
Frame angle 0 deg; explicit dimensions/features from evidence; no procedural generator."""
import math, sys
from pathlib import Path
REF="07000520"; NAME='Hotel Franklin'; GERS="603efc0b-9439-4e26-b39b-d2cf88551069"
ANG=0; EAVE=17.0; TOTAL=18.2
WALL=[0.55, 0.33, 0.28, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.8, 0.75, 0.66, 1]; TEXTURE="brick"
ANCHOR=(-99.50701435,34.87392405)
FOOTPRINTS=[{'gersId': '603efc0b-9439-4e26-b39b-d2cf88551069', 'version': 2, 'outline': [[-99.5069087, 34.8740778], [-99.507114, 34.8740805], [-99.50712, 34.8737703], [-99.5069147, 34.8737676], [-99.5069087, 34.8740778]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b423303171e058c06f9406c8e16f41400056478e74e058c021c9acdee16f414071c971a774e058c0a95b87b4d76f414025975a4a71e058c0f726e19dd76f4140b423303171e058c06f9406c8e16f4140",-99.50701435,34.87392405)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5,9.5,-17,17,0,EAVE); s.box(-5.2,9.7,-17.2,17.2,EAVE,17.7,mat='trim')
    s.walls(-9.5,-5,-17,10,0,4.2); s.box(-9.7,-4.8,-17.2,10.2,4.2,4.6,mat='roof')
#STAGE2
    Sf=((9.5,-17),(-5,-17)); Ef=((9.5,-17),(9.5,17)); Nf=((-5,17),(9.5,17)); Wf=((-5,17),(-5,-17))
    for h0,h1 in [(4.8,6.8),(8.0,10.0),(11.2,13.2),(14.2,16.2)]:
        for t in (0.22,0.5,0.78): s.win(Sf,t,1.2,h0,h1); s.win(Nf,t,1.2,h0,h1)
        for i in range(10): s.win(Ef,0.07+i*0.095,1.1,h0,h1)
        for t in (0.2,0.4,0.65,0.85): s.win(Wf,t,1.0,h0,h1)
    s.win(Sf,0.5,2.0,0.2,3.6,'door')
    for t in (0.15,0.35,0.65,0.85): s.win(Ef,t,1.8,0.4,3.6)
#STAGE3
    s.band(-5,9.5,-17,17,16.55,17.0,mat='trim',off=0.12)
    s.band(-5,9.5,-17,17,13.55,13.85,mat='trim',off=0.08)
    s.box(-5,0.5,-3,3,17.0,20.2,mat='wall')  # elevator penthouse
    s.box(-4.6,0.1,-0.25,0.25,20.2,21.4,mat='accent')  # roof sign slab, lettering not modelled
    s.chimney(-1,5,17.0,20.6,0.9); s.chimney(4,13,17.0,19.4,0.8)
    s.box(-1.6,1.6,-17.7,-17.0,3.7,4.3,mat='trim')  # entry canopy/entablature

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 17.0m/total 18.2m from stories in nomination + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

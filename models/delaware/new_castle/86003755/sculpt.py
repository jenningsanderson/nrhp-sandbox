#!/usr/bin/env python3
"""F. W. Woolworth Company Building (839 N. Market St., Wilmington).
Evidence: 1939-40 Art Deco/Moderne three-story (third added 1959) steel-frame masonry store, square plan: black granite base, large display windows, two recessed Market St doorways, canvas awning, wide orange terracotta name band, second floor recessed peach tile with stylized lotus relief over metal casements and cream tile pylons, flat roof with central and flanking setback parapets, rear three-story tan brick wing, bricked Ninth St entrance with black granite surrounds and fluted metal lintel, 2/2 third-floor windows (Text Sec.7; Photo 21 corner view). Lettering not modelled.
MATCH: Top candidate chosen: exact name 'F.W. Woolworth Building', score 46.9, 10.4m, 983.6m2 matching 117.5x91ft parcel; identity confident. Anchor unverified.
Frame u at -28 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86003755"; NAME="F. W. Woolworth Company Building"; GERS="04070e25-f3ff-4cc3-99fe-520189bbe941"
ANG=-28; EAVE=11.5; TOTAL=13.0
WALL=[0.82, 0.62, 0.5, 1]; ROOF=[0.2, 0.2, 0.23, 1]; ACCENT=[0.85, 0.42, 0.18, 1]; TEXTURE="stucco"  # stage-5 accent=orange terracotta band only; dark roof mat=glass/black granite
ANCHOR=(-75.548812325, 39.7446288)
FOOTPRINTS=[
 {'gersId': '04070e25-f3ff-4cc3-99fe-520189bbe941', 'version': 1, 'outline': [[-75.5489228, 39.7448142], [-75.5490701, 39.7445912], [-75.5487011, 39.7444462], [-75.5485553, 39.7446636], [-75.5489228, 39.7448142]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000d781188d21e352c0574c5b1256df434088adeaf623e352c0d871b2c34edf4340dff137eb1de352c0d45059034adf43400a63b0871be352c0c542082351df4340d781188d21e352c0574c5b1256df4340",-75.548812325,39.7446288)
T,_th=uv_transform(ANG)
def massing(s):
 s.walls(-18,17.9,-14,13.7,0,8.5); s.walls(-18,17.9,-14,10.2,8.5,11.5,mat='trim')  # 1959 third story, lighter brick, set back from Market (stage-5)
 s.box(-18.2,18.1,-14.2,10.4,11.5,11.85,mat='roof'); s.box(-18.2,18.1,10.2,13.9,8.5,8.8,mat='roof')
 for u0,u1,h in ((-18,-11,12.2),(-11,-4,12.9),(-4,4,13.4),(4,11,12.9),(11,17.9,12.2)): s.box(u0,u1,12.9,13.85,8.5,h,mat='wall')  # stepped parapet
 s.box(-18.4,-17.6,-14,13.7,8.5,12.0,mat='wall')

def openings(s):
 for u in (-15,-11.5,-8,-4.5,4.5,8,11.5,15): s.win(((-18,13.7),(17.9,13.7)),(u+18)/35.9,2.6,0.5,3.9,mat='roof')
 for u in (-1.8,1.8): s.win(((-18,13.7),(17.9,13.7)),(u+18)/35.9,1.8,0.1,3.6,mat='roof')  # metal-frame glass doors
 for u in (-15.5,-11.5,-7.5,-3.5,0.5,4.5,8.5,12.5,16): s.win(((-18,13.7),(17.9,13.7)),(u+18)/35.9,1.5,5.4,8.1,mat='roof')
 for u in (-15,-11,-7,-3,1,5,9,13,16.5): s.win(((-18,10.2),(17.9,10.2)),(u+18)/35.9,1.3,9.2,11.0,mat='roof')
 for v in (-10,-5,0,5,10): s.win(((-18,13.7),(-18,-14)),(13.7-v)/27.7,1.4,5.4,8.1,mat='roof'); s.win(((-18,13.7),(-18,-14)),(13.7-v)/27.7,1.3,9.2,11.0,mat='roof')
 s.win(((-18,13.7),(-18,-14)),0.18,1.8,0.1,3.6,mat='roof')
 for v in (-10,-4,2,8): s.win(((17.9,-14),(17.9,13.7)),(v+14)/27.7,1.4,5.4,8.1,mat='roof'); s.win(((17.9,-14),(17.9,13.7)),(v+14)/27.7,1.3,9.2,11.0,mat='roof')
 for u in (-14,-8,-2,4,10,15): s.win(((17.9,-14),(-18,-14)),(17.9-u)/35.9,1.4,5.4,8.1,mat='roof'); s.win(((17.9,-14),(-18,-14)),(17.9-u)/35.9,1.3,9.2,11.0,mat='roof')

def refine(s):
 s.box(-18,17.9,13.55,13.95,4.25,5.15,mat='accent')  # terracotta name band (lettering omitted)
 s.box(-18,17.9,13.6,13.9,0,0.55,mat='roof')  # black granite base (stage-5, not orange accent)
 s.roof_shed_v(-17.5,17.5,13.7,15.0,4.15,3.75,mat='trim')  # canvas awning
 for u in (-17.2,-13.5,-9.5,-5.5,-1.5,2.5,6.5,10.5,14.5,17.4): s.box(u-0.35,u+0.35,13.55,13.95,5.15,8.5,mat='trim')  # cream pylons
 s.band(-18,17.9,-14,10.2,11.15,11.5,mat='trim',off=0.08)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave/parapet 11.5-13.0m from three-story Photo 21 proportions; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()

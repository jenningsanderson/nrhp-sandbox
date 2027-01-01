#!/usr/bin/env python3
"""Lake Benton Opera House and Kimball Building (Boundary Increase) (82002979), Benton St., Lake Benton.
Evidence: Boundary increase adding Kimball Building to 1896 Opera House: together two-story red brick rectangle, common cornice, checkerboard frieze. Opera west: 3-part entry, 4 brick piers stone capitals, arched windows, balcony doors+3-part window, wood balcony iron rail. Kimball east: dry-goods store, 2 irregular sections divided by brick pilaster, flush entrance, oversized storefront windows covered stucco (white-painted lower in photos), upper windows. Photos front viewed.
MATCH: score 118.5 point-in-footprint + name, dist 0.0m, area 487m2, margin 88.2; DUPLICATE GERS 3696eef0 shared with 77000753. This boundary-increase ref covers BOTH buildings in the footprint, modelled full width with opera/Kimball division at documented 48ft opera width inferred; identity_held for division line only.
Frame: u width 22.7m at -0.5deg, v depth 21.3m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82002979"; NAME="Lake Benton Opera House and Kimball Building (Boundary Increase)"; GERS="3696eef0-6520-4a35-a66f-ba4dad76e937"
ANG=-0.5; EAVE=8.2; TOTAL=8.8; W=22.7; D=21.3
WALL=[0.56, 0.31, 0.25, 1]; ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.84, 0.76, 0.58, 1]; TEXTURE="brick"
ANCHOR=(-96.28630797, 44.26075532)
FOOTPRINTS=[
 {'gersId': '3696eef0-6520-4a35-a66f-ba4dad76e937', 'version': 2, 'outline': [[-96.2861644, 44.2606579], [-96.2861672, 44.2608508], [-96.2864516, 44.2608528], [-96.2864487, 44.2606598], [-96.2861644, 44.2606579]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e3d17c84501258c0d6f8f13c5d214640064c3b90501258c056911b8f63214640c3781739551258c0f788e29f63214640d49eed2c551258c0e230e24c5d214640e3d17c84501258c0d6f8f13c5d214640",-96.28630797,44.26075532)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing - opera west sub-polygon of shared footprint (48ft wide)
    s.walls(-11.35,3.25,-10.65,7.65,0,EAVE)
    s.box(-11.35,3.25,-10.65,7.65,EAVE,TOTAL,mat='wall')
    s.box(-11.0,2.9,-10.3,7.3,TOTAL-0.04,TOTAL+0.02,mat='roof')
    F=((-11.35,-10.65),(3.25,-10.65)); Bk=((3.25,7.65),(-11.35,7.65)); Lf=((-11.35,7.65),(-11.35,-10.65))
    # Stage 2: openings - symmetrical 3-part entry, arched mid-story windows
    for t in (0.38,0.5,0.62): s.win(F,t,1.5,0.2,3.1,'door')
    s.win(F,0.14,1.0,1.6,4.4,'arch'); s.win(F,0.86,1.0,1.6,4.4,'arch')
    s.win(F,0.38,1.1,4.6,6.9,'door'); s.win(F,0.62,1.1,4.6,6.9,'door'); s.win(F,0.5,2.0,4.8,6.9)
    for t in (0.3,0.55,0.8): s.win(Bk,t,0.9,2.0,3.8); s.win(Lf,t,0.9,4.5,6.2)
        # Kimball east section (same footprint, boundary increase)
    s.walls(3.25,11.35,-10.65,7.65,0,EAVE)
    s.box(3.25,11.35,-10.65,7.65,EAVE,TOTAL,mat='wall')
    s.box(3.6,11.0,-10.3,7.3,TOTAL-0.04,TOTAL+0.02,mat='roof')
    K=((3.25,-10.65),(11.35,-10.65))
    s.win(K,0.18,1.2,0.2,3.0,'door'); s.win(K,0.45,2.2,0.7,3.1); s.win(K,0.82,2.0,0.7,3.1)
    s.win(K,0.2,1.0,4.8,7.0); s.win(K,0.55,1.6,4.8,7.0); s.win(K,0.85,1.4,4.8,7.0)
    s.box(7.1,7.55,-10.85,-10.6,0,EAVE,mat='wall')  # dividing pilaster
    s.box(3.25,11.35,-10.78,-10.62,3.25,3.55,mat='trim')  # stucco storefront head band
    # Stage 3: 4 square brick piers stone capitals, balcony, checker frieze band
    for u in (-7.6,-5.4,-2.6,-0.4): s.box(u-0.32,u+0.32,-11.05,-10.6,0,4.3,mat='wall')
    for u in (-7.6,-5.4,-2.6,-0.4): s.box(u-0.42,u+0.42,-11.12,-10.55,4.3,4.6,mat='trim')
    s.box(-8.2,0.2,-11.35,-10.6,4.35,4.55,mat='trim')  # wood balcony deck
    s.rail(((-8.2,-11.3),(0.2,-11.3)),4.55,5.4,n=14)
    s.band(-11.35,3.25,-10.65,7.65,7.35,7.95,mat='trim',off=0.07)  # checker frieze (pattern not modelled)
    s.band(-11.35,3.25,-10.65,7.65,7.95,8.2,mat='wall',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 8.8m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
